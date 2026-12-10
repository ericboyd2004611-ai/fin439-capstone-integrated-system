# Investment Committee Memo — Integrated NuScale / Energy Sleeve System

> **AI use:** I used Claude (Anthropic), Claude Opus 5.5, to write the code and draft this memo at my direction; the system's disclosure reader uses Purdue GenAI Studio. Material AI uses and checks: `docs/validation-and-ai-use.md`. **The analysis and the decision are mine.**
>
> **Education, not investment advice.**

**To:** Investment committee (energy satellite allocation) · **From:** Eric Boyd, lead analyst · **Data as of:** SMR price 2026-09-01; sleeve prices 2026-09-30; NLR holdings 2026-12-09 · **Visible output:** `output/visible-output.md`

## 1. Recommendation and committee ask

| Decision | Recommendation | Range / condition |
|---|---|---|
| Direct NuScale (SMR) position | **Do not initiate** | Value range **$0.00–$6.77**/share vs **$9.21** price; even the strongest case is 26% below price |
| Energy sleeve | **Keep the 12-month no-capital PILOT** | Target XLE 15 / XOP 0 / AMLP 40 / ICLN 25 / NLR 20 (Project 2 tolerance NLR 10–30) |
| The integrated system | **Approve for decision use, with one named limitation** | Holdings date (2026-12-09) is 70 days after the sleeve's prices |

**The committee is asked to:** (1) confirm no direct SMR position; (2) keep the pilot unchanged; (3) approve the system with the date limitation, and require a holdings refresh dated within one month of the pilot's next price update.

**Horizon:** a 12-month pilot gate before any capital; the sleeve's strategic horizon is 5+ years (working assumption, same span as the data).

## 2. The question the system answers

Project 1 said NuScale's equity is worth less than its price. Project 2 holds NLR, a nuclear ETF that owns NuScale and similar reactor developers, at 20%. **Does the negative corporate view require changing the sleeve?** The system passes Project 1's value gap into Project 2 as a jump loss on NLR and re-tests the sleeve's −25% drawdown stop.

## 3. Strongest evidence

- **Corporate:** Project 1's engine reproduces its submitted values: Delayed $0.00, Central $0.00, Stronger execution $6.77 (test passes). The Central case needs about $2.6 billion of new funding.
- **Bridge:** SMR, OKLO, XE and NNE are 9.25% of NLR (VanEck, 2026-12-09). Assuming all four lose 100% (Central gap), NLR drops 9.25% in one month.
- **Investment:** that jump, added at the sleeve's worst historical month (2022-06), deepens the maximum drawdown from **−11.75% to −13.28%**, well inside the −25% stop. The mix and the PILOT verdict do not change.
- **Cross-component test:** the stop would only break if NLR fell **80.3%** in one month, i.e. if SMR-type names were ~80% of NLR instead of 9.25%. In the return channel, NLR's expected return would have to fall **36 points** before the optimizer picks a different mix; the look-through effect is 9.25 points at most.

**Conclusion:** the NuScale view is decisive for the direct position and **not material** to the sleeve at today's weights. These are not contradictory: NLR dilutes single-name risk, which is why nuclear exposure should come through the fund, not the stock.

## 4. Material assumptions and sensitivities

| Assumption | Base | Effect if wrong |
|---|---|---|
| NuScale module price, margin, timing, 15% discount rate, 6.0x exit | Project 1 assumptions | Locked changed-input test: doubling the exit multiple to 12.0x lifts the strong case from $6.77 to **$11.27**, about 2% below the $11.51 hurdle (1.25 × $9.21). No decision changed, but the direct-SMR call is close to the line on this unbenchmarked assumption |
| OKLO, XE, NNE share SMR's gap | Stress proxy, not a valuation | With SMR alone, the NLR jump is only −1.91% |
| One-month jump at the 2022-06 trough | Stress design | Does not model contagion to XLE/AMLP/ICLN |
| NLR weight | 20% | At NLR 35% (the most NLR can rise funded from XLE without going short), the stressed drawdown is −16.64%; still inside the stop |

## 5. Risks, monitoring and reversal triggers

| Trigger | Monitor | Action |
|---|---|---|
| A **binding** NuScale module order is disclosed (AI reader, guard-verified quote) | Each 10-Q/8-K | Re-underwrite Project 1 with the order's price and timing; revisit "do not initiate" |
| Best-case value ≥ **$11.51** (25% above $9.21); a 12x exit multiple already reaches $11.27 | Each valuation update; benchmark the exit multiple to peers | Reconsider a direct position |
| SMR-type share of NLR rises so that the stressed drawdown breaches −25% | Holdings refresh each quarter | Cut NLR toward the 10% tolerance floor |
| Sleeve 12-month volatility ≥ 25% (Project 2 signal) | Monthly | Pause the pilot for review |
| Holdings and price dates more than 31 days apart | Each run (interface audit) | Do not use the system's sleeve conclusion until refreshed |

## 6. What the system cannot establish

It does not value OKLO, XE or NNE; it does not forecast returns (historical estimates only); it cannot see disclosures I do not paste into the AI reader; and Project 1's valuation is conditional on unverified commercial assumptions. The AI component and every material check are documented in `docs/validation-and-ai-use.md`, including the Locked Changed-Input Record.
