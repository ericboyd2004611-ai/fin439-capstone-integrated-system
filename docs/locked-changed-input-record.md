# Locked Changed-Input Record

> **AI use:** this record is written by me with AI closed. The runner script (`changed_input.py`) was written by Claude at my direction; it does not write any part of the prediction or reconciliation. **Education, not investment advice.**

## Part 1 — Prediction (written by me, AI off, committed before the run)

**Steps:** close every AI tool → fill this section and `docs/locked-changed-input.json` → `git add docs/locked-changed-input-record.md docs/locked-changed-input.json` → `git commit -m "Lock prediction"` → `git push` → only then `python changed_input.py`.

- **AI-off attestation:** I wrote Part 1 with all AI tools closed. Signed: Eric Boyd Date/time: Dec 10th 2027 1:59PM
- **Input changed (exact, with units):** exit_ebitda_multiple (× EBITDA)  **Old value:** 6.0x  **New value:** 12.0x
- **Why this input (which claim it tests):** My Project 1 feedback identified the exit EBITDA multiple as weakly supported. This tests whether the investment recommendations are sensitive to that valuation assumption.

- **Expected direction** (direct-SMR decision, SMR gap, NLR jump, stressed drawdown): The SMR valuation will increase, potentially changing the direct-SMR decision. I expect the central SMR gap and NLR jump to remain unchanged or become less negative, while stressed drawdown should remain unchanged or improve.
- **Expected size** (rough numbers): I predict the stronger scenario will increase from $6.77 to approximately $12–$15. I expect the central valuation to remain near $0, keeping the SMR gap near -100%, the NLR jump near -9.25%, and stressed drawdown near -13.28%.
- **Expected decision effect** (direct SMR / sleeve / system verdict — which change, if any?): I predict Direct SMR will change to INITIATE, the sleeve will remain PILOT, and the system verdict may change to APPROVE if the valuation limitation is resolved.
- **Finance reasoning** (why, in 2–4 sentences): Increasing the exit EBITDA multiple increases NuScale's terminal value, which increases its estimated value per share. I expect the stronger scenario to exceed the $11.51 investment threshold. However, the central scenario may remain near zero because of weak projected cash flows. This would leave the NLR shock and sleeve risk largely unchanged.

## Part 2 — Lock evidence (filled after the run from `output/changed-input-result.json`)

- Lock commit hash: ____  Commit time: ____  Run time: ____

## Part 3 — Actual result (paste the table `changed_input.py` prints)

## Part 4 — Reconciliation (written by me)

- Direction matched? ____  Size matched? ____  Decision effect matched? ____
- **Diagnosis** (where my prediction was wrong and why, or why the action did not change): ____________
