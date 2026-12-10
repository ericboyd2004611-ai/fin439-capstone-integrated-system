# Integrated NuScale / Energy Sleeve System — FIN 43900 Capstone

> **AI use:** I used Claude (Anthropic), Claude Opus 5.5 in the Claude app, to write the code, run the tests and draft the documents at my direction. The app's disclosure reader calls Purdue GenAI Studio (`gpt-oss:120b`). Full record: `docs/validation-and-ai-use.md`. **The analysis and the decision are mine.**
>
> **Education, not investment advice.** Course project built on historical data and stated assumptions.

**Decision (lead analyst → investment committee):**
1. **Action:** do **not initiate** a direct NuScale (SMR) position; keep the energy sleeve in its **12-month no-capital PILOT** at XLE 15 / XOP 0 / AMLP 40 / ICLN 25 / NLR 20.
2. **System:** **approve for decision use with one named limitation** — the NLR holdings date (2026-12-09) does not match the sleeve's price date (2026-09-30).

**Intended user:** the investment committee that received my Project 1 (NuScale, watch/defer) and Project 2 (energy sleeve, pilot) recommendations and now needs one consistent answer: *does my negative view of NuScale change how the sleeve should hold nuclear exposure?*

The visible result (inputs, as-of dates, decision) is in **`output/visible-output.md`** — no need to run anything to see it. The committee memo is `docs/decision-memo.md`.

## How the system works

```
corporate/  (Project 1 engine)     NuScale value per share in 3 scenarios  ─┐
                                                                           │  SMR value gap = value/price − 1
data/nlr-holdings.json (VanEck)    SMR-type share of NLR                   ─┼─► NLR jump loss = share × gap
                                                                           │
investment/ (Project 2 engine)     lowest-risk sleeve; jump injected at its ┘
                                   worst historical drawdown; −25% stop re-tested
ai_component.py                    Purdue GenAI Studio reads a NuScale disclosure → guard → trigger status
system.py                          runs all of the above, the cross-component test and the interface audit
app.py                             Streamlit screen; displays system.py results only
```

| File | What it does |
|---|---|
| `system.py` | Orchestrator: `corporate_component`, `bridge`, `investment_component`, `cross_component_test`, `interface_audit`, `run_system`. `python system.py` rewrites `output/`. |
| `corporate/commercialization.py` | **Reused from Project 1** (repo `TICKER-research-v1`, commit `ae869a1`), unchanged. Scenario FCFF valuation of NuScale. |
| `corporate/data/*.json` | Project 1 inputs: 10-Q balances (2026-06-30), SMR close $9.21 (2026-09-01), scenario assumptions. |
| `investment/portfolio.py`, `investment/data/` | **Reused from Project 2** (repo `fin439-project2-energy-sleeve`, commit `cbbae96`), unchanged. |
| `investment/decision.py` | Project 2's PILOT/ADOPT/REJECT rule, moved into a function (same logic). |
| `data/nlr-holdings.json` | NLR holdings for SMR, OKLO, XE, NNE from VanEck, as of 2026-12-09 (new for the capstone). |
| `ai_component.py` | **The AI component:** `read_disclosure()` → `call_genai()` → `guard()` → `triggers()`. |
| `changed_input.py` | Locked Changed-Input Record runner; refuses to run until my prediction is committed. |
| `tests/test_system.py` | 15 tests: Project 1 and 2 known answers, bridge arithmetic, breach solve, interface flag, AI guard. |

## Run it (clean machine)

Python 3.10+. From this folder:

```sh
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python system.py                   # prints the decision, rewrites output/visible-output.md
python -m pytest -q                # 15 passed
streamlit run app.py               # opens http://localhost:8501
```

**AI component setup (optional for the rest of the app):** `cp .env.example .env`, then put your Purdue GenAI Studio key after `GENAI_API_KEY=` (genai.rcac.purdue.edu → avatar → Settings → Account → API Keys). `.env` is git-ignored. Without a key, tick **Manual protocol** in the app: it shows the exact prompt to paste into the GenAI Studio web chat, and the same guard checks the pasted reply.

## Data sources and as-of dates

| Input | Source | As of |
|---|---|---|
| NuScale balance sheet, shares | SEC 10-Q: https://www.sec.gov/Archives/edgar/data/1822966/000182296626000085/smr-20260630.htm | 2026-06-30 |
| SMR price $9.21 | https://stockanalysis.com/stocks/smr/history/ (cross-check Yahoo) | close 2026-09-01 |
| Module price, margin, delivery timing, 15% discount rate, 6.0x exit | Project 1 **assumptions** (not company guidance) | — |
| ETF monthly prices (XLE, XOP, AMLP, ICLN, NLR) | `investment/data/DATA-SOURCE.md` | month-ends to 2026-09-30 |
| NLR holdings (SMR 1.91%, OKLO 3.45%, XE 3.06%, NNE 0.83%) | https://www.vaneck.com/us/en/etfs/uranium-and-nuclear-tech-etf-nlr/ | 2026-12-09 |

## Known limitations

- **Date mismatch (named limitation):** holdings are 70 days after the sleeve's price date. The conclusion holds unless the SMR-type share of NLR is far higher than measured (see the cross-component test).
- **SMR-type group is a stress proxy.** It assumes OKLO, XE and NNE share NuScale's value gap; I did not value them.
- **The stress is a one-month jump** added at the sleeve's 2022-06 trough. It does not model contagion to other funds.
- Project 1's valuation rests on assumed module economics, discount rate and exit multiple (see Project 1's feedback). The AI reader only sees the text I paste.
