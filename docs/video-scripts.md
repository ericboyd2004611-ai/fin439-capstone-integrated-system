# Video scripts (outlines — speak in your own words; face on camera; YouTube Unlisted)

Every video opens with the two statements (about 15 seconds):
> "I used Claude, from Anthropic, to write the code and draft documents at my direction, and Purdue GenAI Studio inside the system to read company disclosures. The analysis and the decision are mine. This is education, not investment advice."

## Video 1 — How I built it with AI (max 6:00; aim for 5:00)

| Time | Show | Say |
|---|---|---|
| 0:00 | Face + README | Two statements; the question: does my NuScale call change my sleeve? |
| 0:30 | Project 1 & 2 repos | What I reused, unchanged (commits `ae869a1`, `cbbae96`) |
| 1:15 | Validation record §7.2 row 1 | **AI-output check 1:** the AI said no Edition A was needed; my local files said otherwise; I verified against the professor's GitHub commit `bb73c5f` → accepted after verification |
| 2:15 | §7.2 rows 2–3 + optimizer numbers | **AI-output check 2:** the AI assumed the link would be material; the test showed a 36-pt return cut is needed → I changed the design to the risk channel and reported "not material" honestly. Driver of change: my own analysis plus a test of an AI assumption |
| 3:30 | App §6, guard demo | The AI component: why code can't tell binding from MOU; the guard rejected 12 vs 6 modules |
| 4:30 | Your real challenged case (§7.3) | What I challenged on the real filing text and my disposition |
| 5:15 | Close | Why the evidence was sufficient; what I would not trust AI with |

## Video 2 — Technical overview (max 10:00; aim for 8:30)

| Time | Show | Say |
|---|---|---|
| 0:00 | Statements + README diagram | Architecture and data flow |
| 1:00 | `system.py` `corporate_component` | Project 1 engine, inputs, gap formula and floor |
| 2:00 | `bridge` + `data/nlr-holdings.json` | The one material input that crosses; source and as-of; proxy assumption |
| 3:00 | `investment_component` | Lowest-risk search, jump at the trough, stop test |
| 4:00 | `cross_component_test` | Bisection breach solve (−80.3%) and return-channel solve (36 pts) |
| 5:00 | `interface_audit` | The 70-day holdings FLAG → named limitation |
| 5:45 | `ai_component.py` | Prompt, `call_genai`, `guard`, `triggers`; key in `.env`, never committed |
| 6:45 | Terminal: `python -m pytest -q` | 15 passed; known answers from Projects 1 and 2 |
| 7:30 | Terminal: `python changed_input.py` (already run) + record | **Highest-risk changed-input result:** prediction vs actual, decision effect |
| 8:30 | Close | One failure mode: holdings date / proxy basket; how a clean user reproduces (README) |

## Video 3 — Committee presentation (max 8:00; aim for 7:00) — OPEN WITH THE SYSTEM RUNNING

| Time | Show | Say |
|---|---|---|
| 0:00 | Statements, then the live app already running | Decision card: Do not initiate SMR · PILOT sleeve · Approve system with named limitation |
| 0:45 | Live: move exit multiple / discount rate sliders | Show the direct-SMR decision responding; the hurdle is $11.51 |
| 1:45 | Live: basket radio + NLR weight slider | Sleeve stays inside the stop even at NLR 40% |
| 2:30 | Memo §1 | Recommendation and ranges ($0–$6.77 vs $9.21; NLR 10–30 tolerance) |
| 3:30 | Memo §3 | Strongest evidence: −11.75% → −13.28%; breach needs −80.3% |
| 4:30 | Memo §4–6 | Assumptions, what the system cannot establish |
| 5:30 | Memo §5 | Triggers: binding order, $11.51, holdings refresh, 25% vol signal |
| 6:30 | Face | **Committee ask:** confirm no direct SMR; keep the pilot; approve the system with the date limitation and a one-month holdings refresh rule |
