# Validation and AI-Use Record — Capstone

> **AI use:** I used Claude (Anthropic), Claude Opus 5.5 in the Claude app (2026-12-10), to write the code, run the tests and draft this record at my direction. The system's disclosure reader calls Purdue GenAI Studio (`gpt-oss:120b`). **The analysis and the decision are mine.**
>
> **Education, not investment advice.**

Items marked **(student)** are mine to complete; nothing in them was written by AI.

## 1. Sources and as-of boundary

| Input | Source | As of | Definition / transformation |
|---|---|---|---|
| NuScale balances, diluted share inputs | SEC 10-Q (link in README) | 2026-06-30 | Class A + exchangeable units + options + RSUs (Project 1) |
| SMR price | stockanalysis.com, Yahoo cross-check | close 2026-09-01 | USD per share |
| Scenario economics, 15% discount rate, 6.0x exit | Project 1 assumptions | — | Labeled assumptions, not guidance |
| ETF prices | `investment/data/DATA-SOURCE.md` | month-ends 2021-09 to 2026-09 | Simple monthly returns; arithmetic mean × 12 |
| NLR holdings | VanEck NLR page, Daily Holdings | 2026-12-09 | Decimal share of net assets |
| SMR value gap | computed | — | value/price − 1, floored at −100% |
| NLR jump | computed | — | basket share × gap, applied once in the trough month |

No licensed or private data; no credentials are committed (`.env` is git-ignored; `.env.example` has empty names).

## 2. Known answers

| Test | Expected (published) | Result |
|---|---|---|
| Project 1 engine reproduces Project 1 submitted output | Delayed 0, Central 0, Stronger 6.772141626066317 | PASS (`test_project1_known_answer_reproduced`) |
| Project 2 engine reproduces Project 2 submitted output | 15/0/40/25/20, PILOT | PASS (`test_project2_known_answer_reproduced`) |
| Reconcile Project 1 engine to a published training case (e.g. Week 3 FCFF) | per course case | **Not done — limitation carried from Project 1 feedback** |

## 3. Tests (`python -m pytest -q` → 15 passed)

Bridge arithmetic and source fields; gap floor; bigger basket → deeper drawdown; price change flows end to end; breach solve consistent on both sides; interface audit flags the stale holdings; engine refuses a discount rate below terminal growth; AI guard accepts a verbatim quote, rejects an invented quote, rejects a number not in its quote, accepts $ millions and code fences, rejects prose and extra keys; missing API key gives a safe error.

## 4. Cross-component test (required item 5)

**Contradiction:** the corporate component says SMR is overpriced (gap −26% to −100%); the investment component holds NLR, which owns SMR, at 20%. **Test:** does the contradiction change the action?

| Channel | Needed to change the action | Actual | Changes action? |
|---|---|---|---|
| Jump loss vs −25% stop | NLR −80.3% in one month | NLR −9.25% (group) / −1.91% (SMR only) | No |
| Expected-return channel | NLR return cut of 36.0 pts | ≤ 9.25 pts if the gap closes in a year | No |
| NLR at 35% (XLE at 0%, the long-only limit of the what-if) | stop breach at NLR −46.1% | −9.25% | No |

**Shared-input finding:** both components use SMR's market price — Project 1 as the denominator of the gap, Project 2 inside NLR's price history. Their "agreement" about nuclear risk is not two independent confirmations. The bridge adds information the price history lacks (a fundamental downside jump); it does not re-use the same evidence.

## 5. Interface audit

| Interface | Contract | Actual | Status |
|---|---|---|---|
| Valuation date vs sleeve prices | within 31 days | 2026-09-01 vs 2026-09-30 (29 days) | PASS |
| NLR holdings date vs sleeve prices | within 31 days | 2026-12-09 vs 2026-09-30 (70 days) | **FLAG → named limitation** |
| Currency/scale | USD/share; decimals | same | PASS |
| Gap sign/floor | value/price − 1 ≥ −100% | −1.0000 (Central) | PASS |
| Entity | SMR in holdings file | present | PASS |

## 6. Failure budget (top three)

| # | Failure mode | Decision impact | Decisive test | Response |
|---:|---|---|---|---|
| 1 | Holdings weights wrong for 2026-09 | Could understate the jump | Breach needs ~80% SMR-type weight vs 9.25% | Named limitation; refresh trigger |
| 2 | Project 1 valuation too pessimistic | Direct-SMR decision could flip | Changed-input record (§8); sidebar sensitivities | Re-underwrite trigger |
| 3 | AI reader invents a binding order | False re-underwrite signal | Guard: quote must be verbatim; numbers inside the quote | Guard tests; challenged case (§7.3) |

## 7. AI use and checks

### 7.1 Named tools
- **Claude Opus 5.5** (Anthropic, Claude app), 2026-12-10: wrote `system.py`, `ai_component.py`, `app.py`, `changed_input.py`, tests and drafts of every document, at my direction.
- **Purdue GenAI Studio**, model `gpt-oss:120b` via `https://genai.rcac.purdue.edu/api/chat/completions` (or manual protocol): the in-system disclosure reader.

### 7.2 Material AI-output checks (Claude)
| AI claim / suggestion | Check | Disposition |
|---|---|---|
| "The capstone needs no Edition A/B" (carried from my Project 2 chat) | Local course files said the opposite; checked the instructor's GitHub: commit `bb73c5f` (2026-11-10) retired the capstone Edition A checkpoint | **Accepted after verification** |
| "SMR is an NLR holding, so the link is material" | VanEck holdings confirm SMR (1.91%); but the optimizer test showed a 36-pt return cut is needed to move the mix | **Qualified:** link is real, not material through returns; redesigned to the risk channel |
| Risk channel would be material | Bisection solve: stop breaks only at NLR −80.3% | **Corrected:** reported as "not material at today's weights" instead of claiming it drives the sleeve |

### 7.3 AI component — guard and challenged case (required item 3)
- **Load-bearing role:** the model reads disclosure prose and returns binding orders, equity raises and runway language. These set the trigger status (re-underwrite NuScale; refresh share count; treat Delayed as base). Regex cannot tell a *binding* order from an MOU or a "prospective customer".
- **Guard:** JSON schema; each quote must appear word-for-word in the pasted text; each reported number must appear inside its own quote. Rejected items never set a trigger.
- **Guard demonstration (development, synthetic test text):** a reply claiming **12** modules where the text said **6** was rejected ("modules=12 does not appear in its quote"); the equity-raise item in the same reply was accepted.
- **Challenged case on real filing text (run 2026-12-10, Purdue GenAI Studio API, `gpt-oss:120b`):**
  - **Source:** NuScale 10-Q for the quarter ended 2026-06-30, Notes to the financial statements, 2026 ATM Program paragraphs plus the "(in thousands, except shares and per share amounts)" header — https://www.sec.gov/Archives/edgar/data/1822966/000182296626000085/smr-20260630.htm
  - **Model reply:** no binding orders; two equity raises — `amount_usd_m: 962.068` (three-month quote) and `amount_usd_m: 1000` (six-month quote); no going-concern language. **Guard result: OK** (both quotes verbatim; numbers inside their quotes).
  - **What I checked against the filing myself, and my dispositions:**

| AI output | My check | Disposition |
|---|---|---|
| Amounts in $ millions (962.068; 1000) | Header says "in thousands": $962,068 thousand = $962.1 million | **Accepted** — units correct |
| $962.1m raised in the quarter | That is **gross**; **net** proceeds were $947,214 thousand = $947.2m, the cash that matters for funding | **Corrected** to net $947.2m |
| Two separate raises ($962.1m and $1,000m) | The six-month total includes the three-month sales; adding them double-counts to ~$1.96bn. One program: $1,000m gross / $984.5m net | **Qualified** — one raise, not two |
| Dilution trigger FIRED ("refresh the diluted share count") | Program completed in June; Project 1's share count (410,367,790 Class A) is measured at 2026-06-30, so these shares are already included | **Qualified** — flag valid, no refresh needed for this disclosure |
| No binding orders; no going-concern/runway language | Correct for this text | **Accepted** |

  - **What this shows about the guard:** it verifies that quotes and numbers are real, but it cannot catch gross-vs-net choice, overlapping periods, or whether a fired trigger is already reflected in the model. Those need my reading of the filing. Response: the trigger text tells the analyst to *check* the share count, not to change it automatically; the guard limitation is listed in §10.

## 8. Locked Changed-Input Record

See `docs/locked-changed-input-record.md` (prediction written by me with AI off, committed `766959a` at 2026-12-10 14:01:37 ET, before the run at 14:06:44 ET) and `output/changed-input-result.json`. Input: exit EBITDA multiple 6.0x → 12.0x. Result: best-case value $6.77 → $11.27, below the $11.51 hurdle; SMR gap, NLR jump (−9.25%) and stressed drawdown (−13.28%) unchanged; no decision changed. My reconciliation and diagnosis are in Part 4 of the record.

## 9. Cold run (student)

I ran the project on my MacBook with Anaconda installed. I followed the README instructions by creating a virtual environment, activating it, installing the requirements, and running the tests. The process took approximately five minutes, and all 15 tests passed.

I encountered three issues. First, I opened Terminal in the wrong directory, which I fixed by navigating to the Capstone folder. Second, editing the configuration file on GitHub introduced extra brackets; the format was corrected by Claude at my request without changing the input values, and I verified the fixed file on GitHub. Third, I had to run git pull to synchronize my local files with GitHub.

I successfully accessed the application at localhost:8501 and confirmed that its decisions matched output/visible-output.md. This was my first installation of the project on my MacBook, but I did not test it on a separate machine.

## 10. Limitations that drive action

Date mismatch → refresh requirement in the committee ask. AI guard checks provenance, not meaning (gross vs net, overlapping periods, already-counted shares — §7.3) → every fired trigger is a prompt for analyst review, never an automatic model change. Proxy basket → reported both ways (group and SMR only). No published known-answer reconciliation for the Project 1 engine → the direct-SMR "do not initiate" rests on Project 1's conditional valuation, which is why its reversal triggers are explicit.

## 11. Student review

I checked the 10-Q filing and confirmed the gross proceeds of $962,068 thousand, net proceeds of $947,214 thousand, and the ATM Program's completion in June 2026. I also checked that the financial figures were reported in thousands.

I committed my locked prediction before running the changed-input test, compared my prediction with the actual results, and completed the reconciliation. I also reviewed the JSON configuration file on GitHub.

Student edits to AI drafts: edited the launch-post draft marker.
