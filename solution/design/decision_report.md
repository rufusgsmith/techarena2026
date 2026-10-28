# Decision report — fins house v3

## Objective and method

The agent aims to complete 48 months and grow career level, Wealth, Skill and Network while protecting Health, Dignity, professional integrity and organisational trust. It must also earn sustainable performance reviews; surviving while repeatedly underperforming is not the intended outcome.

The v3 core checks **two independent priorities** at each choice: credible survival/capacity risks and the latest unresolved review feedback. For monthly events it balances useful work, integrity, relationships and the future cost of commitments; for quarterly phases it chooses up to three Energy points of purposeful actions plus a separate main career action. It re-observes after acting and adapts if the intended improvement is not appearing over time. The public handbook, actual offered actions and official current-run feedback are the only bases for these decisions.

## Model-driven development evidence

We inspected an interrupted local **v2** DeepSeek/JiuwenSwarm run recorded on **28 October 2026**. The agent made 54 successful game actions and reached the beginning of month 13 before interruption. Its first-year outcomes were:

- One promotion, reaching **L2** around month 12.
- **C** performance reviews at months 6 and 12, with explicit management feedback requesting clearer or more substantial results.
- Health fell to **2** during an overloaded early period, recovered with quarterly Energy and stood at **7** at the start of month 13; Dignity was **10**.
- The quarterly main action **Apply for a key project** was chosen in **all four** first-year quarters despite performance feedback. Some repeated Energy actions showed no *immediate* visible improvement in the next observation; we do not claim to know the underlying reason.
- The interrupted run produced no complete ending score, and its structured stream did not report model usage. This is **not** evidence of free inference or a measurable token-efficiency score.

These are observations from one development run, not universal claims about the simulator. We did not inspect engine internals or analyse a hidden dataset. An earlier development version also showed the risks of repeatedly accepting work, but run-to-run events differ and cannot establish a controlled score advantage.

## What changed from v2 and why

**1. Persistent performance feedback.** V2 could label a healthy post-review state 'Stable' despite two C reviews. V3 separates performance concerns from safety and carries the manager's actual criticism forward until there is meaningful progress or newer feedback. This avoids treating promotion as proof that all career problems have been solved.

**2. Delivery rather than action repetition.** Repeatedly applying for projects is not the same as delivering or making outcomes visible. V3 chooses among project work, resource requests, truthful manager reporting, broader showcases, mentorship and repair according to the outstanding need and available capacity. This is general decision logic, not an event-specific answer map or a claim about private promotion formulas.

**3. Outcome-aware Energy spending.** V2 sometimes precommitted to repeating an Energy action even when the visible stats had not changed. V3 checks the updated observation before spending the next point. An unexpected or zero visible effect is ambiguous, particularly where a stat may be capped or effects may be delayed; repeated disappointing results should prompt reconsideration, not reverse engineering.

**4. Capacity without over-conservatism.** V3 weighs cumulative work already accepted before taking on new obligations, but permits worthwhile, bounded risks when Health, Dignity and warnings are manageable. Serious dishonesty or unsafe conduct remains disfavoured. It distinguishes professional candour from needless antagonism.

**5. Lower token overhead.** V2's transcript contained repeated full stat summaries and verbose option comparisons. V3 uses short action notes, more direct tool calls, selective history retrieval and no duplicate quarterly menu tables. We have not yet measured the cost reduction in a completed run.

## Explicit safety and fair-play boundaries

Only `new_game`, `observe`, `take_action`, `check_latest_logs` and `show_employee_handbook` may interact with the simulation. We do not inspect internal code, datasets, databases, hidden counters or closed evaluation content. We do not use event-name mappings, fixed answers, assumed hidden thresholds, leaked outcomes or unofficial tool interfaces. Organisational-risk mitigation responds to current-run evidence, not a memorised schedule. No custom scripts or reference files are included because the task calls for contextual decisions over public observations rather than independent computation.

## Validation plan and uncertainty

**V3 is written and can be statically reviewed, but it has not yet completed a model-driven game.** A full 48-month run and multiple independent runs are needed to assess premature termination, review grades, career level, ending `quantitative_score`, risk-warning responses, and token usage per surviving month. Official automated live play uses three runs, and a local result cannot substitute for that evaluation. Compare v2 and v3 cautiously because events vary. Investigate documented failure modes through the official logs, not by probing private scoring thresholds.

Before submitting, ensure the selected Skills, manifest, design documents and the real English video all describe the same version, and validate the assembled `solution/` with the official runner. The video should not claim that v3 has improved scores unless completed tests support that claim.
