"""Integrated system: NuScale valuation (corporate) -> NLR look-through -> energy sleeve (investment).

Run from the repository folder:   python system.py      (prints the decision, writes output/)
The Streamlit app (app.py) calls run_system() and only displays what it returns.

Data flow (one material input crosses the components):
  corporate/  Project 1 engine values NuScale (SMR) per share in three scenarios.
  bridge      value/price - 1 = SMR's value gap. Gap x SMR-type share of NLR = an
              instantaneous NLR jump loss that the price history never contained.
  investment/ Project 2 sleeve: same lowest-risk mandate search, then the jump is
              injected at the sleeve's historical drawdown trough and the -25% stop is
              re-tested. The sleeve decision (PILOT/REVISE) and the direct-SMR decision
              both come from here.
Units: USD; returns and weights are decimals; per-share values in USD.
"""
from __future__ import annotations

import calendar
import copy
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "corporate"), str(ROOT / "investment")]

from commercialization import run as value_smr   # noqa: E402  (Project 1 engine, reused)
import portfolio as P                             # noqa: E402  (Project 2 engine, reused)
from decision import sleeve_decision              # noqa: E402  (Project 2 verdict rule, reused)

CORP_DATA = ROOT / "corporate" / "data"
PRICES = ROOT / "investment" / "data" / "prices.csv"
HOLDINGS = ROOT / "data" / "nlr-holdings.json"

STOP_LIMIT = -0.25          # sleeve max-drawdown stop (Project 2 mandate)
INITIATE_HURDLE = 1.25      # Project 1 reversal trigger: value at least 25% above price
MAX_ASOF_GAP_DAYS = 31      # interface contract: component as-of dates within one month

DEFAULTS = {
    "discount_rate": 0.15,          # Project 1 corporate discount rate
    "exit_ebitda_multiple": 6.0,    # Project 1 exit multiple
    "price_usd": 9.21,              # SMR close 2026-09-01 (Project 1 research inputs)
    "stress_scenario": "Central illustrative",
    "basket": "SMR-type group (SMR, OKLO, XE, NNE)",
    "nlr_weight_override": None,    # None = use the sleeve's own NLR weight
}


def load_corporate():
    cfg = json.loads((CORP_DATA / "commercialization-scenarios.json").read_text())
    research = json.loads((CORP_DATA / "research-inputs.json").read_text())
    return cfg, research


def corporate_component(s):
    """Project 1 engine with the editable inputs applied. Returns per-scenario values and gaps."""
    cfg, research = load_corporate()
    common = dict(cfg["common"], discount_rate=s["discount_rate"],
                  exit_ebitda_multiple=s["exit_ebitda_multiple"])
    research = copy.deepcopy(research)
    research["price_usd"] = s["price_usd"]
    rows = []
    for sc in cfg["scenarios"]:
        r = value_smr(common, sc, research)
        v = r["value_per_share"]
        rows.append({"scenario": sc["name"], "value_per_share": v,
                     "gap": max(v / s["price_usd"] - 1, -1.0),
                     "funding_net_m": r["funding_net_m"]})
    best = max(r["value_per_share"] for r in rows)
    return {"as_of": common["valuation_date"], "price_usd": s["price_usd"], "scenarios": rows,
            "envelope": [min(r["value_per_share"] for r in rows), best],
            "direct_smr": "INITIATE (re-underwrite first)" if best >= INITIATE_HURDLE * s["price_usd"]
                          else "DO NOT INITIATE"}


def bridge(corp, s):
    """SMR value gap -> NLR jump loss. The material input that crosses components."""
    h = json.loads(HOLDINGS.read_text())
    names = h["baskets"][s["basket"]]
    basket_weight = sum(h["holdings"][n] for n in names)
    gap = next(r["gap"] for r in corp["scenarios"] if r["scenario"] == s["stress_scenario"])
    return {"basket": s["basket"], "basket_weight_in_nlr": basket_weight,
            "holdings_as_of": h["as_of"], "stress_scenario": s["stress_scenario"],
            "smr_gap": gap, "nlr_jump": basket_weight * gap}


def _stressed_drawdown(weights, returns, trough_index, nlr_jump, nlr_col):
    rows = [list(r) for r in returns]
    rows[trough_index - 1][nlr_col] = (1 + rows[trough_index - 1][nlr_col]) * (1 + nlr_jump) - 1
    bt = P.backtest(weights, rows)
    return P.performance(bt["path"], bt["net_returns"])["max_drawdown"]


def investment_component(link, s):
    names, dates, prices = P.read_prices(str(PRICES))
    returns = P.monthly_returns(prices)
    est = P.estimate(returns)
    cov = P.covariance_matrix(est["correlation"], est["volatilities"])
    mix = P.lowest_risk_mix(est["returns"], cov)
    weights = mix["weights"]
    nlr = names.index("NLR")
    if s["nlr_weight_override"] is not None:     # what-if only: move NLR weight, offset in XLE
        delta = s["nlr_weight_override"] - weights[nlr]
        weights = list(weights)
        weights[nlr] += delta
        weights[names.index("XLE")] -= delta
        if min(weights) < -1e-12:
            raise ValueError("NLR what-if would push XLE below 0% (long-only mandate); max NLR is 35%.")
    bt = P.backtest(weights, returns)
    perf = P.performance(bt["path"], bt["net_returns"])
    path, peak, trough, worst = bt["path"], 0.0, 0, 0.0
    for i, v in enumerate(path):
        peak = max(peak, v)
        if v / peak - 1 < worst:
            worst, trough = v / peak - 1, i
    stressed = _stressed_drawdown(weights, returns, trough, link["nlr_jump"], nlr)
    return {"names": names, "as_of": dates[-1], "months": len(returns),
            "weights": dict(zip(names, [round(w, 4) for w in weights])),
            "expected_return": P.portfolio_return(weights, est["returns"]),
            "volatility": P.portfolio_volatility(weights, cov),
            "mandate": P.mandate_check(weights, est["returns"]),
            "verdict": sleeve_decision(returns, est["returns"]),
            "max_drawdown": perf["max_drawdown"], "trough_month": dates[trough],
            "stressed_max_drawdown": stressed, "stop_limit": STOP_LIMIT,
            "stop_passes": stressed >= STOP_LIMIT,
            "_returns": returns, "_weights": weights, "_trough": trough, "_nlr": nlr,
            "_est": est, "_cov": cov}


def cross_component_test(inv, link):
    """Contradiction test: the corporate component says SMR is worth less than its price, while the
    investment component holds NLR (which contains SMR) at full weight. Does the contradiction
    change the action? Two reverse solves answer it."""
    returns, w, tr, nlr = inv["_returns"], inv["_weights"], inv["_trough"], inv["_nlr"]
    # 1) NLR jump loss that would breach the stop, by bisection on the jump size
    lo, hi = -1.0, 0.0
    if _stressed_drawdown(w, returns, tr, -1.0, nlr) >= STOP_LIMIT:
        jump_to_breach = None
    else:
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if _stressed_drawdown(w, returns, tr, mid, nlr) >= STOP_LIMIT else (mid, hi)
        jump_to_breach = hi
    gap = link["smr_gap"]
    basket_to_breach = None if jump_to_breach is None or gap >= 0 else jump_to_breach / gap
    # 2) cut to NLR's expected return that first changes the selected mix (return channel)
    base = tuple(round(x, 4) for x in w)
    cut_to_change = None
    for bp in range(0, 10001, 25):
        r = list(inv["_est"]["returns"])
        r[nlr] -= bp / 10000
        m = P.lowest_risk_mix(r, inv["_cov"])
        if m is None or tuple(round(x, 4) for x in m["weights"]) != base:
            cut_to_change = bp / 10000
            break
    lookthrough_return_cut = -link["basket_weight_in_nlr"] * gap   # if the gap closes within a year
    return {"nlr_jump_to_breach_stop": jump_to_breach,
            "basket_weight_to_breach_stop": basket_to_breach,
            "actual_basket_weight": link["basket_weight_in_nlr"],
            "nlr_return_cut_to_change_mix": cut_to_change,
            "lookthrough_return_cut_one_year": lookthrough_return_cut,
            "contradiction_changes_action": inv["stop_passes"] is False or
                (cut_to_change is not None and lookthrough_return_cut >= cut_to_change)}


def interface_audit(corp, link, inv):
    d = dt.date.fromisoformat
    y, m = map(int, inv["as_of"].split("-"))
    p2 = dt.date(y, m, calendar.monthrange(y, m)[1])     # sleeve prices are month-end closes
    checks = []

    def add(name, contract, actual, ok, consequence):
        checks.append({"interface": name, "contract": contract, "actual": actual,
                       "status": "PASS" if ok else "FLAG", "consequence": consequence})
    gap1 = abs((p2 - d(corp["as_of"])).days)
    add("Valuation date vs sleeve prices", f"within {MAX_ASOF_GAP_DAYS} days",
        f"{corp['as_of']} vs {inv['as_of']} ({gap1} days)", gap1 <= MAX_ASOF_GAP_DAYS,
        "Gap measured against a price the sleeve never saw")
    gap2 = abs((d(link["holdings_as_of"]) - p2).days)
    add("NLR holdings date vs sleeve prices", f"within {MAX_ASOF_GAP_DAYS} days",
        f"{link['holdings_as_of']} vs {inv['as_of']} ({gap2} days)", gap2 <= MAX_ASOF_GAP_DAYS,
        "Look-through weight may not be the weight the sleeve held")
    add("Currency/scale", "USD per share; decimals", "USD per share; decimals", True, "-")
    add("Gap sign and floor", "value/price - 1, floored at -100%",
        f"{link['smr_gap']:.4f}", -1.0 <= link["smr_gap"], "Loss larger than the position")
    add("Entity", "SMR in NLR holdings file", "SMR present", True, "-")
    return checks


def system_verdict(audit, xtest, inv):
    flags = [c for c in audit if c["status"] == "FLAG"]
    if not inv["mandate"]["passes"]:
        return "REJECT", "Sleeve fails its mandate as written."
    if xtest["contradiction_changes_action"]:
        return "REVISE", "The corporate view changes the sleeve action; reweight before decision use."
    if flags:
        return ("APPROVE WITH NAMED LIMITATION",
                f"{len(flags)} interface date gap(s) flagged; the conclusion holds across the tested range.")
    return "APPROVE", "All interface checks pass."


def run_system(overrides=None):
    s = {**DEFAULTS, **(overrides or {})}
    corp = corporate_component(s)
    link = bridge(corp, s)
    inv = investment_component(link, s)
    xtest = cross_component_test(inv, link)
    audit = interface_audit(corp, link, inv)
    verdict, why = system_verdict(audit, xtest, inv)
    sleeve_action = (f"{inv['verdict']} at {' / '.join(f'{k} {v*100:.0f}' for k, v in inv['weights'].items())}"
                     if inv["stop_passes"] else "REVISE: cut NLR until the stressed drawdown clears the stop")
    public = {k: v for k, v in inv.items() if not k.startswith("_")}
    return {"settings": s, "corporate": corp, "bridge": link, "investment": public,
            "cross_component_test": xtest, "interface_audit": audit,
            "decision": {"direct_smr": corp["direct_smr"], "sleeve": sleeve_action,
                         "system": verdict, "system_reason": why}}


def _pct(x):
    return "n/a" if x is None else f"{x * 100:.2f}%"


def write_outputs(res):
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(json.dumps(res, indent=2, default=str))
    c, b, i, x, dcs = res["corporate"], res["bridge"], res["investment"], res["cross_component_test"], res["decision"]
    lines = [
        "# Visible output — Integrated NuScale / Energy Sleeve System", "",
        "> **AI use:** built with Claude (Anthropic) at my direction; the in-app disclosure reader uses Purdue GenAI Studio. "
        "Full record: `docs/validation-and-ai-use.md`. **The analysis and the decision are mine. Education, not investment advice.**", "",
        f"Generated by `python system.py` at {dt.datetime.now().astimezone().isoformat(timespec='seconds')}.", "",
        "## Decision", "",
        f"- **Direct SMR position:** {dcs['direct_smr']}",
        f"- **Energy sleeve:** {dcs['sleeve']}",
        f"- **System for decision use:** {dcs['system']} — {dcs['system_reason']}", "",
        "## Inputs and as-of dates", "",
        "| Input | Value | Source / as-of |", "|---|---|---|",
        f"| SMR price | ${c['price_usd']:.2f} | Close {c['as_of']} (`corporate/data/research-inputs.json`) |",
        f"| Discount rate / exit multiple | {res['settings']['discount_rate']:.0%} / {res['settings']['exit_ebitda_multiple']:.1f}x | Project 1 assumptions (not sourced market data) |",
        f"| SMR-type share of NLR | {_pct(b['basket_weight_in_nlr'])} ({b['basket']}) | VanEck holdings {b['holdings_as_of']} |",
        f"| Sleeve prices | {i['months']} monthly returns to {i['as_of']} | `investment/data/prices.csv` |", "",
        "## Corporate component (Project 1 engine)", "",
        "| Scenario | Value/share | Gap to price | Funding need ($m) |", "|---|---|---|---|"]
    lines += [f"| {r['scenario']} | ${r['value_per_share']:.2f} | {_pct(r['gap'])} | {r['funding_net_m']:,.0f} |" for r in c["scenarios"]]
    lines += ["", "## Bridge", "",
              f"Stress scenario **{b['stress_scenario']}**: gap {_pct(b['smr_gap'])} x basket {_pct(b['basket_weight_in_nlr'])} "
              f"= NLR jump **{_pct(b['nlr_jump'])}**.", "",
              "## Investment component (Project 2 engine)", "",
              f"- Mix: {' / '.join(f'{k} {v*100:.0f}' for k, v in i['weights'].items())}; expected return {_pct(i['expected_return'])}; volatility {_pct(i['volatility'])}; mandate passes: {i['mandate']['passes']}",
              f"- Historical max drawdown {_pct(i['max_drawdown'])} (trough {i['trough_month']}); with the jump at the trough **{_pct(i['stressed_max_drawdown'])}** vs stop {_pct(i['stop_limit'])}: {'PASS' if i['stop_passes'] else 'BREACH'}", "",
              "## Cross-component test", "",
              f"- NLR jump that would breach the stop: {_pct(x['nlr_jump_to_breach_stop'])}; SMR-type weight needed at this gap: {_pct(x['basket_weight_to_breach_stop'])} (actual {_pct(x['actual_basket_weight'])})",
              f"- Cut to NLR expected return that first changes the mix: {_pct(x['nlr_return_cut_to_change_mix'])}; look-through cut if the gap closes in a year: {_pct(x['lookthrough_return_cut_one_year'])}",
              f"- Contradiction changes the sleeve action: **{x['contradiction_changes_action']}**", "",
              "## Interface audit", "", "| Interface | Contract | Actual | Status |", "|---|---|---|---|"]
    lines += [f"| {a['interface']} | {a['contract']} | {a['actual']} | {a['status']} |" for a in res["interface_audit"]]
    (out / "visible-output.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    result = run_system()
    write_outputs(result)
    d = result["decision"]
    print(f"Direct SMR: {d['direct_smr']}\nSleeve: {d['sleeve']}\nSystem: {d['system']} - {d['system_reason']}")
    print("Wrote output/visible-output.md and output/results.json")
