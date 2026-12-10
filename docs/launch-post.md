# I asked whether my bearish stock call should change my portfolio. The answer surprised me.

> **AI use:** I built this with Claude (Anthropic), which wrote the code and drafted this post at my direction; the app's disclosure reader uses Purdue GenAI Studio. The analysis and the decision are mine.
>
> **Education, not investment advice.** This is a student project built on historical data and stated assumptions.

*Draft*

This semester in FIN 439 at Purdue I built two separate tools. The first valued **NuScale Power (SMR)**, a company designing small modular nuclear reactors. My conclusion was blunt: under every scenario I could defend, the equity was worth less than its $9.21 share price. Two of my three cases came out at zero, because the company would need billions of dollars of new funding before its reactors earn money. The best case reached $6.77.

The second tool built an **energy "satellite" portfolio**: five ETFs covering oil and gas, pipelines, clean energy and nuclear. The mandate is simple: earn at least 8% a year with the lowest possible risk, and never put more than 40% in one fund. The answer was to test it with paper money for a year, with 20% in **NLR**, VanEck's uranium and nuclear ETF.

Then I noticed the problem. NLR owns NuScale.

## The question

If I believe NuScale is overpriced, should I still hold a nuclear fund that owns it? Two separate tools had given two separate answers, and nobody had checked whether they agreed. For my capstone, I joined them into one system so the committee gets one consistent answer.

## How the system works

The system passes one number between the two halves: **NuScale's value gap**, meaning how far my estimated value sits below the market price. In my central case the gap is −100%.

NLR's holdings page shows NuScale at 1.91% of the fund. Three similar pre-revenue reactor developers bring that group to 9.25%. As a deliberately harsh stress, I assumed all four lose everything at once. That knocks 9.25% off NLR in a single month.

The portfolio tool then adds that shock in the worst month of its history (June 2022) and re-tests the mandate's −25% maximum-drawdown stop.

## The surprise

Nothing changed. The portfolio's worst drawdown went from −11.8% to −13.3%. That's far from the −25% stop, and the recommended mix and the pilot decision stayed the same.

So I ran the problem backwards. How big would the shock need to be? NLR would have to fall **80% in one month** to break the stop. Even raising NLR to 35%, as far as it can go without shorting another fund, it would take a 46% one-month drop. I also tried a second route, cutting NLR's expected return. The portfolio search wouldn't pick a different mix until NLR's expected return fell by 36 percentage points. That's because the search picks the *lowest-risk* mix that clears 8%, and past that hurdle, extra return doesn't change the choice.

I had expected my bearish NuScale call to force a change in the portfolio. Instead the system showed why it doesn't: **a diversified fund dilutes single-name risk.** The NuScale view decides whether to buy the stock directly (don't), not how to hold the fund. Those two answers don't conflict; they work together. If you want nuclear exposure, get it through the fund.

## Where AI fits, and where it doesn't

The system contains one generative-AI component. You paste text from a NuScale filing or press release, and Purdue's GenAI Studio pulls out the three facts my reversal triggers depend on:
- any **binding** reactor order,
- any new equity raised, and
- any warning about how long the cash will last.

Ordinary code can't do this well. The hard part is telling a binding contract apart from a "strategic partnership" or a "prospective customer."

I don't trust the model's answers on their own, so a guard checks every one. Each quote has to appear word for word in the text I pasted, and each number has to appear inside its quote. In testing, the guard caught a reply that claimed 12 reactor modules when the text said 6.

The real test was more interesting. I gave it NuScale's actual 10-Q paragraphs on its 2026 stock sales. Every quote was real, so the guard passed it, and it even handled the filing's "in thousands" units correctly. But it reported gross proceeds ($962 million) where the cash that matters is net ($947 million), and it listed the quarter and the six-month total as two separate raises, which would double-count to almost $2 billion. Its dilution alert also fired for shares my valuation already counted. A guard can prove the words are real; it can't prove the reading is right. That part stayed my job.

I also used Claude to write most of the code, and I checked its claims as well. It told me the assignment didn't require a step that my local course files said it did. I verified that against my professor's GitHub, where a dated change confirmed it. It suggested NuScale's valuation would matter to the portfolio. The tests said otherwise, so I changed the design and reported the result honestly instead of forcing the link.

## What it can't tell you

The system doesn't value the other reactor companies; it only assumes they share NuScale's gap as a stress test. Its NLR holdings are dated December, while the portfolio data ends in September, and I list that as a named limitation. My NuScale valuation also depends on assumptions about reactor prices and timing that no one can verify yet.

## What would change my mind

- A verified binding order for NuScale's reactors.
- A best-case valuation above $11.51, which is 25% above the price.
- Small-reactor names growing into a much larger share of NLR.

Each of these is a written trigger, and the system checks them every time it runs.

The biggest lesson wasn't about nuclear power. Two models that each look right can still disagree, and the only way to find out is to connect them and test whether the disagreement matters.

*The code, the committee memo and the validation record are in my GitHub repository.*
