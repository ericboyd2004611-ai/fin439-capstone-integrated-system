"""Integrated NuScale / Energy Sleeve committee app (Streamlit).

Run from the repository folder:   streamlit run app.py
All finance logic lives in system.py (and the reused engines it imports) and ai_component.py;
this file only collects inputs and displays results.
"""
import json
from pathlib import Path

import streamlit as st

import ai_component as AI
import system as S

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Integrated NuScale / Energy Sleeve System", layout="wide")
st.title("Integrated System: NuScale valuation → NLR look-through → Energy sleeve")
st.info("**AI use:** built with Claude (Anthropic), which wrote code and drafted documents at my direction; "
        "the disclosure reader below calls Purdue GenAI Studio. The analysis and the decision are mine. "
        "**Education, not investment advice.**")

holdings = json.loads(S.HOLDINGS.read_text())
with st.sidebar:
    st.header("Corporate inputs (Project 1)")
    dr = st.slider("Discount rate (%)", 10.0, 25.0, S.DEFAULTS["discount_rate"] * 100, 0.5) / 100
    em = st.slider("Exit EBITDA multiple (x)", 2.0, 15.0, S.DEFAULTS["exit_ebitda_multiple"], 0.5)
    px = st.number_input("SMR price (USD)", min_value=0.5, value=S.DEFAULTS["price_usd"], step=0.25)
    st.header("Bridge")
    sc = st.selectbox("Stress scenario feeding the bridge",
                      ["Delayed", "Central illustrative", "Stronger execution"], index=1)
    bk = st.radio("Look-through basket", list(holdings["baskets"]), index=1)
    st.caption(holdings["assumption"])
    st.header("Investment what-if (Project 2)")
    nlr = st.slider("NLR weight what-if (%), offset in XLE; 20 = mandate result", 0, 35, 20, 5)

try:
    res = S.run_system({"discount_rate": dr, "exit_ebitda_multiple": em, "price_usd": px,
                        "stress_scenario": sc, "basket": bk,
                        "nlr_weight_override": None if nlr == 20 else nlr / 100})
except ValueError as e:      # engine validation (e.g. discount rate <= terminal growth)
    st.error(f"Input refused by the engine: {e}")
    st.stop()

d, c, b, i, x = res["decision"], res["corporate"], res["bridge"], res["investment"], res["cross_component_test"]
st.subheader("Committee decision")
c1, c2, c3 = st.columns(3)
c1.metric("Direct SMR position", d["direct_smr"])
c2.metric("Energy sleeve", d["sleeve"].split(" at ")[0])
c3.metric("System for decision use", d["system"])
st.write(f"**Sleeve:** {d['sleeve']}  \n**Why the system verdict:** {d['system_reason']}")

st.subheader("1 · Corporate component — NuScale value per share (Project 1 engine)")
st.table([{"Scenario": r["scenario"], "Value/share ($)": f"{r['value_per_share']:.2f}",
           "Gap to price": f"{r['gap']:.1%}", "Funding need ($m)": f"{r['funding_net_m']:,.0f}"}
          for r in c["scenarios"]])
st.caption(f"Price ${c['price_usd']:.2f}, valuation date {c['as_of']}. Direct initiation requires best-case value "
           f"≥ {S.INITIATE_HURDLE:.2f}× price (${S.INITIATE_HURDLE * c['price_usd']:.2f}). Module prices, margins, timing "
           "and the exit multiple are assumptions, not company guidance.")

st.subheader("2 · Bridge — the input that crosses components")
st.write(f"Gap **{b['smr_gap']:.1%}** ({b['stress_scenario']}) × SMR-type share of NLR **{b['basket_weight_in_nlr']:.2%}** "
         f"(VanEck, {b['holdings_as_of']}) = NLR jump **{b['nlr_jump']:.2%}**")

st.subheader("3 · Investment component — sleeve under the jump (Project 2 engine)")
st.write(" / ".join(f"{k} {v*100:.0f}%" for k, v in i["weights"].items()) +
         f" · expected return {i['expected_return']:.1%} · volatility {i['volatility']:.1%} · "
         f"mandate {'PASS' if i['mandate']['passes'] else 'FAIL'} · Project 2 verdict rule: **{i['verdict']}**")
m1, m2, m3 = st.columns(3)
m1.metric("Historical max drawdown", f"{i['max_drawdown']:.1%}", help=f"Trough {i['trough_month']}")
m2.metric("Drawdown with jump at trough", f"{i['stressed_max_drawdown']:.1%}")
m3.metric("Stop limit", f"{i['stop_limit']:.0%}", "PASS" if i["stop_passes"] else "BREACH",
          delta_color="normal" if i["stop_passes"] else "inverse")

st.subheader("4 · Cross-component test — does the contradiction change the action?")
st.write(f"- NLR jump needed to breach the stop: **{S._pct(x['nlr_jump_to_breach_stop'])}** → SMR-type weight needed at this gap: "
         f"**{S._pct(x['basket_weight_to_breach_stop'])}** (actual {x['actual_basket_weight']:.2%})\n"
         f"- Cut to NLR's expected return that first changes the mix: **{S._pct(x['nlr_return_cut_to_change_mix'])}**; "
         f"look-through cut if the gap closes within a year: {S._pct(x['lookthrough_return_cut_one_year'])}\n"
         f"- Contradiction changes the sleeve action: **{x['contradiction_changes_action']}**")

st.subheader("5 · Interface audit")
st.table([{k.title(): v for k, v in a.items()} for a in res["interface_audit"]])

st.subheader("6 · AI disclosure trigger reader (Purdue GenAI Studio, guarded)")
st.caption("Paste a passage from a NuScale 10-Q, 8-K or press release. The model extracts binding orders, equity raises "
           "and runway language; the guard accepts an item only if its quote appears word-for-word in your text and "
           "its numbers appear in its quote. Rejected items never set a trigger.")
text = st.text_area("Disclosure text (paste from the filing; note its URL and date)", height=180)
manual = st.checkbox("Manual protocol (no API key, or the API failed)")
reply = None
if manual and text.strip():
    st.code(AI.manual_prompt(text), language="text")
    reply = st.text_area("Paste GenAI Studio's reply here", height=150)
if st.button("Read disclosure", disabled=not text.strip() or (manual and not (reply or "").strip())):
    try:
        out = AI.read_disclosure(text, reply if manual else None)
    except RuntimeError as e:
        st.error(f"{e} Use the manual protocol checkbox instead.")
    else:
        g = out["guard"]
        st.write(f"Route: **{out['route']}** · Guard status: **{g['status']}**" + (f" · {g['error']}" if g["error"] else ""))
        st.table([{"Trigger": t["trigger"], "Status": t["status"], "Evidence (verified quote)": " | ".join(t["evidence"]) or "-"}
                  for t in out["triggers"]])
        if g["rejected"]:
            st.warning("Rejected by the guard:")
            st.json(g["rejected"])
        with st.expander("Raw model reply"):
            st.code(out["raw_reply"])

with st.expander("Sources and as-of dates"):
    st.markdown(f"- SMR price and balance sheet: `corporate/data/research-inputs.json` (10-Q for 2026-06-30; close {c['as_of']})\n"
                f"- NLR holdings: [{holdings['source']}]({holdings['source_url']}), as of {holdings['as_of']}\n"
                f"- Sleeve prices: `investment/data/prices.csv`, monthly to {i['as_of']} (see `investment/data/DATA-SOURCE.md`)\n"
                f"- Known gap: {holdings['known_gap']}")
