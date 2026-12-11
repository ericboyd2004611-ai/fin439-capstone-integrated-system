# Video scripts — word for word

> **AI use:** Claude (Anthropic) drafted these scripts at my direction from my repository's outputs and records. The analysis and the decision are mine. **Education, not investment advice.**

Reading pace ~140 words/minute. **[SHOW: …]** = what is on screen. Webcam visible the whole time. Upload each as **Unlisted**.

### Before any recording

Start the app first: in Terminal run `cd ~/"Fin 439/Capstone"`, then `source .venv/bin/activate`, then `streamlit run app.py`. Leave that window open.
Each video below has its **own tab group**: close the previous video's tabs and open only that video's list, left to right. Zoom the browser with **⌘+** so code reads on camera. Push to GitHub first, so the line links match your code.

---|---|
| 1 | Repo front page: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system |
| 2 | README: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/README.md |
| 3 | Validation record: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/validation-and-ai-use.md |
| 4 | Instructor's commit: https://github.com/cinderzhang/FIN43900-Fall2026/commit/bb73c5f |
| 5 | system.py: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py |
| 6 | Holdings data: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/data/nlr-holdings.json |
| 7 | AI component: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/ai_component.py |
| 8 | Locked record: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/locked-changed-input-record.md |
| 9 | Memo: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md |
| 10 | The app: http://localhost:8501 (start it first: `cd ~/"Fin 439/Capstone"` → `source .venv/bin/activate` → `streamlit run app.py`) |

Also keep **a Terminal window** open in the Capstone folder with `(.venv)` showing (for Video 2).
Tip: a GitHub link ending in `#L56-L74` jumps to and highlights those lines. Use the links below exactly. Press ⌘+ in the browser to zoom so code is readable on camera.

---

## VIDEO 1 — How I built it with AI (limit 6:00 · target ~5:00)

**Title:** FIN 439 Capstone — Video 1: How I built it with AI (Eric Boyd)

**Tab group for Video 1:**

| Tab | Open this |
|---|---|
| 1 | README: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/README.md |
| 2 | Validation record: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/validation-and-ai-use.md |
| 3 | Instructor's commit: https://github.com/cinderzhang/FIN43900-Fall2026/commit/bb73c5f |
| 4 | The app: http://localhost:8501 |

Before recording: in the app (tab 4), paste the 10-Q text into section 6, click Read disclosure, and open Raw model reply.

**[SHOW: Tab 1 — README, scrolled to the very top so the two statements in the grey box are visible. Webcam on.]**
Quick note before I start. I used Claude, from Anthropic, to write the code and draft my documents, at my direction. And inside the system, I use Purdue's GenAI Studio to read company filings. The analysis and the decision are mine, and this is education, not investment advice.

So, here's what my capstone is about. In Project 1, I looked at NuScale, ticker SMR, and decided it was worth less than its price, which was nine twenty-one. In Project 2, I built an energy ETF sleeve and recommended a pilot, with twenty percent in NLR, a nuclear fund. And then I realized: NLR actually owns NuScale. So the question was, if I'm negative on NuScale, should that change how I hold the fund? I put both projects together into one system to find out.
**[SHOW: Tab 1 — scroll down to the heading "How the system works" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/README.md#how-the-system-works). Point your cursor at each box of the diagram as you name it: corporate → bridge → investment.]**
Here's how it fits together. I kept both engines exactly as they were. The Project 1 model gives NuScale a value per share. The system turns that into a gap versus the price, runs it through NuScale's weight inside NLR, and then stress-tests the Project 2 sleeve against its minus twenty-five percent drawdown limit.

I used AI a lot on this, so I think the most important thing to show is how I checked it. I'll walk through three examples.
**[SHOW: Tab 2 — scroll to "7.2 Material AI-output checks (Claude)" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/validation-and-ai-use.md#72-material-ai-output-checks-claude). Hover over row 1 ("The capstone needs no Edition A/B"). Then click Tab 3 — the instructor's commit page — and point at the date (Nov 10, 2026) and the line "capstone Edition A checkpoint retired" in the commit message.]**
The first one's about the assignment itself. From my Project 2 work, the AI told me the capstone didn't need an Edition A or B. But the course files on my laptop said it did. They even showed a November window. So I didn't trust either one. I went to my professor's GitHub, and this commit, from November tenth, retired the capstone Edition A checkpoint. So the AI was right, but I only accepted it once I'd checked the actual source.
**[SHOW: Tab 2 — same §7.2 table, hover over rows 2 and 3. Then Tab 4 (app) — scroll to "4 · Cross-component test" and point at "Cut to NLR's expected return that first changes the mix: 36.00%". Then scroll up to "3 · Investment component" and point at the two metrics: −11.8% and −13.3%.]**
The second one changed my design. The AI assumed my NuScale view would matter for the sleeve, since NLR holds NuScale. I wanted to test that rather than just assume it. Turns out NuScale is only about two percent of NLR, and the whole group of small-reactor companies is about nine percent. When I lowered NLR's expected return, the portfolio didn't change at all until I'd cut it by thirty-six points. That's huge.

So the link was real, it just wasn't material. I switched to a risk approach instead: what if all four of those companies went to zero in one month? Even then, the sleeve's worst drawdown only goes from about minus eleven point eight to minus thirteen point three percent. That change came from my own testing, pushing back on an assumption the AI made.
**[SHOW: Tab 4 (app) — scroll to "6 · AI disclosure trigger reader". BEFORE you start recording Video 1, paste the same 10-Q text and click "Read disclosure" so the result is already showing (the AI can take up to a minute). On camera, just scroll to it: open "Raw model reply" and point at `962.068` and `1000`. Then Tab 2 — scroll to "7.3 AI component — guard and challenged case" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/validation-and-ai-use.md#73-ai-component--guard-and-challenged-case-required-item-3) and point at each row of your dispositions table as you say Corrected / Qualified / Qualified.]**
The third check is on the AI that's built into the system. It reads NuScale's filings and looks for three things: binding orders, stock sales, and any warnings about running out of cash. There's a guard that only accepts a quote if it shows up word for word in the text.

I gave it the real paragraphs from NuScale's 10-Q about its 2026 stock sales. The guard passed it, and honestly, it got the tricky part right. The filing is in thousands, and it correctly read nine hundred sixty-two thousand as about nine hundred sixty-two million dollars.

But when I read the filing myself, I found three things the guard can't catch. First, that number is gross proceeds. The cash NuScale actually got was the net, about nine forty-seven million, so I corrected it. Second, it listed the quarter and the six-month total as two separate raises. That would double count to almost two billion. It's really one program, so I qualified that. And third, it flagged that I need to update the share count. But the program finished in June, and my share count is from June thirtieth, so those shares are already in there.
**[SHOW: Tab 2 still open on §7.3 is fine — look at the camera for this closing paragraph.]**
So the main thing I learned is this: the guard can prove the words are real, but it can't prove the reading is right. That's why every trigger in my system just tells me to go look at something. It never changes the model on its own. And in all three cases, I trusted the result because I went back to the original source: my professor's repo, a test I could rerun, and the filing itself.

---

## VIDEO 2 — Technical overview (limit 10:00 · target ~8:30)

**Title:** FIN 439 Capstone — Video 2: Technical overview (Eric Boyd)

**Tab group for Video 2:**

| Tab | Open this |
|---|---|
| 1 | Repo front page: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system |
| 2 | README: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/README.md |
| 3 | system.py: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py |
| 4 | Holdings data: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/data/nlr-holdings.json |
| 5 | AI component: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/ai_component.py |
| 6 | The app: http://localhost:8501 |
| 7 | Locked record: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/locked-changed-input-record.md |
| 8 | Memo: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md |

Also open a Terminal window in the Capstone folder with (.venv) showing.

**[SHOW: Tab 1 — repo front page (file list + README visible). Webcam on.]**
Quick note before I start. I used Claude, from Anthropic, to write the code and draft my documents, at my direction. And inside the system, I use Purdue's GenAI Studio to read company filings. The analysis and the decision are mine, and this is education, not investment advice.

In this video I'm going to walk through the code: how the data flows, how you'd reproduce my results, and the test I think matters most.
**[SHOW: Tab 2 — README, heading "How the system works". Scroll slowly through the file table right below it; point at the rows `system.py`, `corporate/commercialization.py` (says "Reused from Project 1 … ae869a1"), `investment/portfolio.py` ("cbbae96"), `ai_component.py`, `app.py`.]**
The repo has four main pieces. The corporate folder is my Project 1 NuScale model, unchanged. The investment folder is my Project 2 portfolio model, also unchanged. system dot py is what connects them. And ai component dot py is the part that calls the AI. app dot py is just the screen. It shows whatever system dot py gives it.
**[SHOW: Tab 3 — open https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L56-L74 (function `corporate_component`). Point at: the line `research["price_usd"] = s["price_usd"]`; the line with `"gap": max(v / s["price_usd"] - 1, -1.0)` (the gap and its −100% floor); and the last line with `INITIATE_HURDLE` (the 25% rule). Also scroll up to line 37 (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L36-L37) to show `STOP_LIMIT = -0.25` and `INITIATE_HURDLE = 1.25`.]**
Let's start with the corporate side. This function loads the Project 1 inputs: the June thirtieth balance sheet from the 10-Q, and the September first price of nine twenty-one. Then it runs the Project 1 cash flow model for three scenarios. Delayed and Central both come out at zero. Stronger execution is six seventy-seven.

Then it calculates the gap. That's just value divided by price, minus one. I cap it at minus a hundred percent, because you can't lose more than you put in. It also applies my buy rule from Project 1: I'd only consider buying if the best case is at least twenty-five percent above the price. Here, that's eleven fifty-one.
**[SHOW: Tab 3 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L77-L85 (function `bridge`); point at `"nlr_jump": basket_weight * gap`. Then Tab 4 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/data/nlr-holdings.json#L1-L17; point at `"as_of": "2026-12-09"`, the four weights (SMR 0.0191, OKLO 0.0345, XE 0.0306, NNE 0.0083) and the `"assumption"` line.]**
This is the bridge. It's the one number that passes from the NuScale side to the portfolio side. It reads NLR's holdings from VanEck, dated December ninth. NuScale is one point nine one percent, then Oklo, X-Energy, and Nano Nuclear. Altogether that's nine point two five percent.

The NLR shock is just that weight times the gap. In the Central case, that's minus nine and a quarter percent. And I want to be upfront: treating those other three companies like NuScale is a stress assumption. I didn't actually value them. In the app, you can switch to NuScale only.
**[SHOW: Tab 3 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L95-L129 (function `investment_component`). Point at `P.lowest_risk_mix(...)` (the Project 2 search), the loop that finds the trough (`worst, trough = ...`), and `stressed = _stressed_drawdown(...)` then `"stop_passes": stressed >= STOP_LIMIT`.]**
On the portfolio side, this runs my Project 2 search. It looks for the lowest-risk mix that still earns eight percent, with no fund over forty percent. And it gets the same answer as Project 2: fifteen XLE, zero XOP, forty AMLP, twenty-five ICLN, and twenty NLR. Still a pilot.

Then it backtests that mix and finds the worst point, which was June 2022, at about minus eleven point eight percent. It drops the NLR shock right into that month. The new worst drawdown is about minus thirteen point three, which is still well inside the minus twenty-five percent limit.
**[SHOW: Tab 3 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L131-L165 (function `cross_component_test`). Point at the bisection loop `for _ in range(60):` (stop-breach solve) and the loop `for bp in range(0, 10001, 25):` (return-cut solve).]**
This is the cross-component test. Basically, it asks: does the disagreement between my two projects actually change anything? It works backwards in two ways. First, it finds how big the NLR drop would have to be to break the limit. That's about minus eighty percent in one month. Second, it finds how much NLR's expected return would have to fall before the portfolio changes. That's thirty-six points. Neither one is anywhere close, so the answer is no.
**[SHOW: Tab 3 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/system.py#L167-L189 (function `interface_audit`). Point at the check named "NLR holdings date vs sleeve prices". Then Tab 6 (app) — scroll to "5 · Interface audit" and point at the FLAG row (70 days).]**
The interface check looks at every handoff: dates, currency, units, and making sure it's the same company. One of them gets flagged. The holdings are from December ninth, but my price data ends September thirtieth. That's seventy days apart. And that's exactly why the system says approve with a named limitation, and not just approve.
**[SHOW: Tab 5 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/ai_component.py#L67-L88 (`call_genai`: point at `os.environ.get("GENAI_API_KEY")` and `API_URL`). Then https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/ai_component.py#L120-L160 (`guard`): point at the line `"quote not found word-for-word in the source text"` and the line `does not appear in its quote`. Then https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/ai_component.py#L163-L176 (`triggers`). Optionally show https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/.gitignore to point at `.env`.]**
Here's the AI piece. It sends the filing text to Purdue's GenAI Studio. The API key lives in a dot env file that git ignores, so it never ends up on GitHub.

Then the guard checks the answer. It has to be valid JSON, every quote has to appear word for word in the filing, and every number has to show up inside its quote. Only things that pass can set off a trigger. And if the API is down, there's a manual option. It shows you the exact prompt, and the same guard checks whatever you paste back.
**[SHOW: Terminal (in the Capstone folder). Type and run `python system.py` — the three decision lines print. Then type and run `python -m pytest -q` — wait for "15 passed" and point at it.]**
To reproduce everything, you just follow the README: make a virtual environment, install the requirements, then run system dot py and the tests. All fifteen pass. Two of them check that I get my old answers back: the six seventy-seven from Project 1, and the same mix and pilot from Project 2. The rest test the math, the stress test, the date flag, and whether the guard catches made-up quotes.
**[SHOW: Tab 7 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/locked-changed-input-record.md, scroll to "Part 1 — Prediction" and show your filled-in prediction. Scroll to "Part 2 — Lock evidence" and point at the commit hash `766959a…` and the two times (14:01:37 and 14:06:44). Then switch to Terminal and run `python changed_input.py` — it reprints the saved result without rerunning (point at the line "Locked run already recorded … nothing overwritten").]**
For my locked test, I picked the exit EBITDA multiple. My Project 1 feedback said that number wasn't well supported, so it felt like the riskiest one. I changed it from six to twelve. Before running anything, with AI closed, I wrote down my prediction and committed it at two-oh-one. The script won't even run until that's committed. Then I ran it at two-oh-six.
**[SHOW: Tab 7 — scroll to "Part 3 — Actual result"; point at the row `best_case_value_per_share | 6.7721 | 11.2734` and the three decision rows (unchanged). Then scroll to "Part 4 — Reconciliation" and show your text.]**
I predicted the best case would go up to somewhere between twelve and fifteen dollars. It went from six seventy-seven to eleven twenty-seven. So I had the direction right, but I overshot. It landed just under the eleven fifty-one hurdle, so the decision didn't change. The bridge didn't move either, because it uses the Central case, and that's still zero.
**[SHOW: Tab 8 — memo, scroll to "5. Risks, monitoring and reversal triggers" and point at the rows "Best-case value ≥ $11.51 …" and "Holdings and price dates more than 31 days apart". Then look at the camera.]**
If I had to point to one weakness, it's that the don't-buy decision is only about two percent away from flipping, on a number I haven't compared to other companies yet. The other one is the holdings date. Both of those are in my memo as things to watch. And everything you've seen here, you can rebuild from the README.

---

## VIDEO 3 — Committee presentation (limit 8:00 · target ~7:00)

**Title:** FIN 439 Capstone — Video 3: Investment committee presentation (Eric Boyd)

**Tab group for Video 3:**

| Tab | Open this |
|---|---|
| 1 | The app: http://localhost:8501 |
| 2 | Memo: https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md |

Start recording with the app (tab 1) on screen.

**[SHOW: Tab 1 — the app already loaded at the top of the page (title "Integrated System: NuScale valuation → NLR look-through → Energy sleeve" and the blue AI-use box visible). Start recording ON this screen. Webcam on.]**
Quick note before I start. I used Claude, from Anthropic, to write the code and draft my documents, at my direction. And inside the system, I use Purdue's GenAI Studio to read company filings. The analysis and the decision are mine, and this is education, not investment advice.

Hi everyone. I'm presenting today as the lead analyst. You've already seen my two earlier recommendations: wait and see on NuScale, and a no-money pilot for the energy sleeve. Today I want one clear answer on both, plus a decision on whether this system is ready to be used.
**[SHOW: Tab 1 — the "Committee decision" row of three boxes: "DO NOT INITIATE", "PILOT", "APPROVE WITH NAMED LIMITATION". Point at each as you say it, then at the line underneath starting "Sleeve: PILOT at XLE 15 …".]**
I'm asking for three things. First, we don't buy NuScale directly. Second, we keep the sleeve's twelve-month pilot just as it is: fifteen XLE, zero XOP, forty AMLP, twenty-five ICLN, and twenty NLR. And third, we approve this system for decision-making, with one limitation I'll explain.
**[SHOW: Tab 1 — left sidebar, slider "Exit EBITDA multiple (x)". First scroll the main page to "1 · Corporate component" so the value table is visible. Drag the slider from 6.0 to 12.0; point at the "Stronger execution" row ($11.27) and the caption under the table ($11.51 hurdle). Drag it back to 6.0.]**
Let me show you why, live. My model values NuScale somewhere between zero and six seventy-seven a share, and it's trading at nine twenty-one. So even my best case is about a quarter below the price. My rule is I'd want the value at least twenty-five percent above the price, so eleven fifty-one.

Now watch what happens when I bump the exit multiple. At twelve times, the best case gets to eleven twenty-seven. That's still just short. So the decision holds, but it's closer than it looks, and I'll come back to that.
**[SHOW: Tab 1 — scroll the main page to "2 · Bridge" and "3 · Investment component". In the sidebar, "Look-through basket": click "SMR only" (jump becomes −1.91%), then click back to the group (−9.25%). Point at the metrics −11.8% → −13.3% and "Stop limit −25% PASS". Then drag sidebar slider "NLR weight what-if" to 35 (drawdown with jump ≈ −16.6%), then back to 20.]**
Now the sleeve. NLR owns NuScale plus three similar companies, about nine percent of the fund. If all four went to zero in one month, NLR drops about nine percent. If that happened in the sleeve's worst month, June 2022, the drawdown goes from about minus eleven point eight to minus thirteen point three. We're still nowhere near our minus twenty-five limit. Even if we bumped NLR up to thirty-five percent, it's about minus sixteen and a half. It would take NLR falling about eighty percent in one month to break the limit.
**[SHOW: Tab 1 — scroll to "4 · Cross-component test" and point at "NLR jump needed to breach the stop: −80.30%". Then Tab 2 — https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md#3-strongest-evidence; point at the "Conclusion" paragraph.]**
So my two projects don't actually disagree. The NuScale view tells us whether to own the stock. It doesn't change how we hold the fund. The fund spreads that risk out, and that's exactly why, if we want nuclear exposure, NLR is the better way to get it.
**[SHOW: Tab 2 — scroll to "4. Material assumptions and sensitivities" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md#4-material-assumptions-and-sensitivities); point at each row as you name it. Then scroll to "6. What the system cannot establish".]**
Now, where you should be careful. First, my NuScale value depends on assumptions: reactor prices, timing, a fifteen percent discount rate, and a six times exit multiple. My locked test showed that doubling the multiple almost flips the decision. Second, the stress test treats Oklo, X-Energy, and Nano Nuclear like NuScale, and I didn't value them separately. Third, the holdings are from December, but the price data ends in September. That's the limitation I mentioned. And fourth, the AI only sees what I give it. I showed in my validation record that it can pass the guard and still mix up gross and net.
**[SHOW: Tab 2 — scroll to "5. Risks, monitoring and reversal triggers" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md#5-risks-monitoring-and-reversal-triggers); point at each row in order as you say it.]**
Here's what would make me change my mind. If NuScale announces a real, binding reactor order, I'd redo the valuation. If the best case gets to eleven fifty-one, I'd look at buying again, and I'd compare the exit multiple to other companies. If those reactor stocks grow enough inside NLR to break our limit in the stress test, I'd cut NLR toward ten percent. If the sleeve's volatility hits twenty-five percent, we pause the pilot. And if the holdings and prices are more than a month apart, we don't rely on the system until they're updated.
**[SHOW: Tab 2 — scroll to the top, "1. Recommendation and committee ask" (https://github.com/ericboyd2004611-ai/fin439-capstone-integrated-system/blob/main/docs/decision-memo.md#1-recommendation-and-committee-ask); point at the line starting "The committee is asked to:". For the last two sentences, look at the camera.]**
So, to wrap up, I'm asking the committee for three things. One, confirm we don't buy NuScale directly. Two, keep the sleeve pilot as is. And three, approve this system for decisions, with the date limitation, and require that the holdings get updated within a month of each price update. Thank you. I'm happy to take any questions.
