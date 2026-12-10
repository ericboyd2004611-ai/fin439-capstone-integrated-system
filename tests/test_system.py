"""Tests: known answers from Projects 1 and 2, bridge arithmetic, cross-component test, AI guard.

Run:  python -m pytest -q
"""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ai_component as AI  # noqa: E402
import system as S         # noqa: E402

BASE = S.run_system()


# ---- known answers carried from the submitted projects ------------------------------------
def test_project1_known_answer_reproduced():
    """Project 1's submitted visible output: Delayed 0, Central 0, Stronger 6.772141626066317."""
    vals = [r["value_per_share"] for r in BASE["corporate"]["scenarios"]]
    assert vals[0] == 0 and vals[1] == 0
    assert vals[2] == pytest.approx(6.772141626066317, abs=1e-9)


def test_project2_known_answer_reproduced():
    """Project 2's submitted result: 15/0/40/25/20 and PILOT."""
    assert BASE["investment"]["weights"] == {"XLE": 0.15, "XOP": 0.0, "AMLP": 0.4, "ICLN": 0.25, "NLR": 0.2}
    assert BASE["investment"]["verdict"] == "PILOT"
    assert BASE["investment"]["mandate"]["passes"]


# ---- bridge -------------------------------------------------------------------------------
def test_bridge_arithmetic_and_sources():
    h = json.loads(S.HOLDINGS.read_text())
    b = BASE["bridge"]
    assert b["basket_weight_in_nlr"] == pytest.approx(sum(h["holdings"].values()))
    assert b["nlr_jump"] == pytest.approx(b["basket_weight_in_nlr"] * b["smr_gap"])
    assert h["as_of"] and h["source_url"].startswith("https://")


def test_gap_floored_at_minus_100pct():
    assert all(-1.0 <= r["gap"] for r in BASE["corporate"]["scenarios"])


def test_bigger_jump_means_deeper_drawdown():
    a = S.run_system({"basket": "SMR only"})["investment"]["stressed_max_drawdown"]
    b = BASE["investment"]["stressed_max_drawdown"]
    assert b < a <= BASE["investment"]["max_drawdown"] + 1e-12


def test_changed_input_flows_end_to_end():
    """A price change at the start of the pipeline must reach the NLR jump (here: Stronger case)."""
    lo = S.run_system({"stress_scenario": "Stronger execution", "price_usd": 9.21})["bridge"]["nlr_jump"]
    hi = S.run_system({"stress_scenario": "Stronger execution", "price_usd": 12.0})["bridge"]["nlr_jump"]
    assert hi < lo < 0


# ---- cross-component test -----------------------------------------------------------------
def test_breach_solve_is_consistent():
    x = BASE["cross_component_test"]
    inv = S.investment_component({"nlr_jump": x["nlr_jump_to_breach_stop"] + 0.001}, S.DEFAULTS)
    assert inv["stressed_max_drawdown"] >= S.STOP_LIMIT
    inv = S.investment_component({"nlr_jump": x["nlr_jump_to_breach_stop"] - 0.001}, S.DEFAULTS)
    assert inv["stressed_max_drawdown"] < S.STOP_LIMIT


def test_interface_audit_flags_stale_holdings():
    flags = [a for a in BASE["interface_audit"] if a["status"] == "FLAG"]
    assert any("holdings" in a["interface"].lower() for a in flags)
    assert BASE["decision"]["system"] == "APPROVE WITH NAMED LIMITATION"


def test_engine_refuses_bad_discount_rate():
    with pytest.raises(ValueError):
        S.run_system({"discount_rate": 0.02})   # below terminal growth


# ---- AI guard (fixtures are invented test text, not filing text) --------------------------
SRC = ("TEST FIXTURE. The Company entered into a definitive agreement with Example Utility for 6 NuScale "
       "Power Modules. The Company sold 86,568,060 shares for net proceeds of $947.2 million.")


def test_guard_accepts_verbatim_quote():
    reply = json.dumps({"binding_orders": [{"customer": "Example Utility", "modules": 6,
                        "quote": "definitive agreement with Example Utility for 6 NuScale Power Modules"}],
                        "equity_raises": [], "going_concern_or_runway": []})
    g = AI.guard(reply, SRC)
    assert g["status"] == "OK" and len(g["accepted"]["binding_orders"]) == 1


def test_guard_rejects_invented_quote():
    reply = json.dumps({"binding_orders": [{"customer": "TVA", "modules": 6,
                        "quote": "a firm order from TVA for 6 modules"}], "equity_raises": [], "going_concern_or_runway": []})
    g = AI.guard(reply, SRC)
    assert g["status"] == "REJECTED" and "word-for-word" in g["rejected"][0]["reason"]
    assert AI.triggers(g)[0]["status"] == "not fired"


def test_guard_rejects_number_not_in_quote():
    reply = json.dumps({"binding_orders": [{"customer": "Example Utility", "modules": 12,
                        "quote": "definitive agreement with Example Utility for 6 NuScale Power Modules"}],
                        "equity_raises": [], "going_concern_or_runway": []})
    assert AI.guard(reply, SRC)["status"] == "REJECTED"


def test_guard_accepts_amount_in_millions_and_handles_fences():
    reply = "```json\n" + json.dumps({"binding_orders": [], "going_concern_or_runway": [],
             "equity_raises": [{"amount_usd_m": 947.2, "quote": "net proceeds of $947.2 million"}]}) + "\n```"
    assert AI.guard(reply, SRC)["status"] == "OK"


def test_guard_rejects_prose_and_extra_keys():
    assert AI.guard("Sure! NuScale has orders.", SRC)["status"] == "REJECTED"
    assert AI.guard(json.dumps({"price_target": 20}), SRC)["status"] == "REJECTED"


def test_missing_key_is_a_safe_error(monkeypatch, tmp_path):
    monkeypatch.delenv("GENAI_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)          # no .env here
    with pytest.raises(RuntimeError, match="GENAI_API_KEY is not set"):
        AI.call_genai("text")
