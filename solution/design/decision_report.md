# V5.1 development decision report — fins house

## Method and primary objective
The team compared publicly published rules and the **official outputs of its own local runs**. No source code or data from the simulator engine, installed packages, private events, internal databases or hidden state was inspected. The V5 objective is robust 48-month **completion**, followed by high sustained career score. This is motivated by the official scoring rule: Stage 1 uses the mean of three `quantitative_score` runs (80%), Skills design quality (10%), and token efficiency (10%). Early termination seriously damages career score and caps the token-efficiency term at 50, although the early-exit quantitative score is not necessarily zero.

### Source evidence table — observations, not causal proof
| Version / run | Duration / ending | Score | Key observed issues |
| --- | --- | ---: | --- |
| V2 | Interrupted M13, L2 | — | C/C reviews, concerning Health dips |
| V3 | Interrupted M24, L4 | — | Rapid progress alongside HR/workload concerns |
| V3.1 | Completed M48, L4 | 51.95 | Stable ending but middling advancement; 61.35M tokens |
| V3.2 | Eliminated M8, L1 | 21.68 | Empty-wallet failure; financial discipline missing |
| V4 | Completed M48, L5 | 66.02 | 10 high-intensity and 15/16 key-project mains; risk score 8/10; 48.93M tokens |
| V4.1 (first) | Completed M48, L5 | **72.00** | Risk score 10/10; 13 Defuse, 2 high-intensity; 42.28M tokens |
| V4.1 (rerun) | Eliminated M32, L4 | 35.51 | Risk score 0/10, second trust crisis; 2 Defuse, 2 high-intensity; 28.78M tokens |
| V4.2 | Interrupted M18 | — | Quarterly Skill loading issue |
| V4.3 | Interrupted M41, L4 | — | Good observed progress but no verified ending |
| V4.4 | Eliminated M48, L5 | 57.39 | Second trust crisis; 0 Defuse, 13 high-intensity; 39.54M tokens |
| V4.5 | Eliminated M27, L2 | 23.22 | Second trust crisis; 3 Defuse; stalled career and 15.30M tokens |

The V4.1 two-run local score mean was **53.76**, but two non-identical simulated paths cannot establish the strategy's expected official score. V4.3 has no completed score. The final competition averages three official runs; version-specific local one-offs are development evidence only.

## What the runs actually show
1. **Trust failures are the most consequential repeated weakness.** V4.4 reached L5 with strong visible stats but suffered a second organisational blow-up and elimination at month 48. V4.1's rerun reached L4 yet was eliminated at M32; V4.5 failed at M27 even after several Defuse choices. Good Skill, Health or current Network are not evidence that accumulated workplace exposure is absent.
2. **Late or isolated prevention may not be enough.** Team-owned observations include mild warnings, later stronger HR concern, major setbacks and, sometimes, subsequent reassuring messages. V4.5 encountered an explicit risk warning at M7, a major organisational setback at M15 and another trust crisis at M27. V4.1's rerun experienced a major setback at M21 before elimination at M32. Our working hypothesis is that better risk continuity and earlier preventive choices will be more robust. We **do not** claim the exact simulator mechanism, cost/benefit or that particular actions caused these results.
3. **Excessive defensiveness also underperforms.** V4.5 stayed at L2 until elimination and earned weak reviews. Preventive Energy spending must not replace meaningful outcomes. The public quarterly **main action** is separate from Energy spending: credible key projects can improve Output, Skill and Network; resources, mentorship and relationships should respond to feedback.
4. **Financial and physical survival remain real.** V3.2 illustrates the hazard of optional personal spending without reserves. Published failure directions also include low Health/Dignity, weak Network, performance lag and Skill lag. Risk management must cover all of them.
5. **Skill startup and verbosity matter.** V4.2's quarterly Skill was not reliably loaded. V4.3 demonstrated correct loading but a verbose transcript. V4.1's rerun used more output tokens over 32 months than the first V4.1 used over 48 months. V5 uses early loading and short action reasons.

## Pre-test V5 critical review: improve the risk/growth trade-off

A second review of our team-owned official game `observe` outputs revealed an important additional permitted signal. The current offered Energy choices explicitly list `HiddenRisk -1` for Defuse and `HiddenRisk +1` for High-intensity work; the separate main action **Lay low and reduce risk** lists `HiddenRisk -1, Health +1`. The static public rules provide coarser summaries. These are direct, official, **marginal action effects** and may vary with current offered options; they do not reveal the actual hidden-risk level, the distance from a crisis or the chance of successful recovery.

The original V4.1 completed with 13 Defuse selections **and 15/16 key-project main actions**, demonstrating that risk prevention with Energy and high-impact career growth through the separate main action can coexist. The failed V4.1 rerun used 2 Defuse actions and 8 key projects over its shorter run; V4.5 used 3 Defuse and 4 key projects before elimination at M27, and returned to High-intensity work after its first major setback. These are observed associations, not a causal proof or a quota to imitate. The refined V5 therefore **strengthens the default to prevent early and recurring warnings**, while explicitly favouring a productive key-project main action whenever feasible. When immediate serious organisational exposure justifies further containment, the agent may choose Lay low instead of a project **only if currently offered effects confirm risk reduction**, potentially combining it with Defuse in the same quarter. It should return to growth after credible stabilisation.

This pre-test revision is a reasoned hypothesis, not evidence that V5 is optimal: repeated independent complete runs are still required, especially to detect late crises and stagnant promotions.

## V5 synthesis and non-goals
- **Core:** maintain a compact continuing record of unresolved trust, financial strain, capacity and actual delivery, independent of HR tone. Persist prior major incidents until credible repair, not a one-off precaution.
- **Monthly event choices:** strongly avoid foreseeable ethical/security/privacy violations, unmanaged commitments, risky concealment and discretionary personal expenses when short of cash; still select constructive growth opportunities.
- **Quarterly risk gate:** classify serious/developing/quiet exposure from current observations. Under serious exposure normally spend the two-point Defuse action FIRST if feasible, and avoid unnecessary high-intensity work. For early credible concerns consider prevention promptly rather than waiting for crisis. Reassess after action; do not hardcode a Defuse frequency or assume instantaneous clearance.
- **Career growth:** preserve separate main career action for genuine delivery, relationships, unblocking or recognition. Use six-month review feedback and Output/Skill/Network trajectories to avoid being busy but ineffective.
- **Operational discipline:** observe, check offered options and current Energy, act with a short reason, repeat. Keep all three Skills loaded and run to an official ending. Use only published tools and data.

V5 introduces **no executable scripts**: arbitrary skill-script execution is not confirmed in the permitted evaluation interfaces. Its small qualitative evaluator is directly embedded in the quarterly Skill, avoiding a fragile external dependency.

## Final pre-test V5 update: compact mental continuity

Added an explicit four-field **internal decision log** shared conceptually by the three Skills: RISK (latest observed concern and mitigation status), SAFETY (cash/Health/Dignity and commitments), RESULT (unfinished versus completed work), and REVIEW (specific managerial improvement). It is refreshed after material events, at reviews and before each quarter. An attempt to Defuse risk is not treated as verified closure. This is an in-context instruction, not a persistent data file or a guarantee that the model retains old context indefinitely; missing information is not invented. It requires no additional tool or token-heavy narration. It preserves the existing principle of combining warranted risk mitigation with a productive main career action.

## V5 local partial run — findings and resulting V5.1 decision

The supplied `techarena-v5-month13.zip` contains the team's own official `observe` and `take_action` outputs through an **unacted month-15 event**, rather than only month 13. We analyzed those outputs, not simulator files, hidden data, event collections or source code.

| Quarter end | Quarterly Energy selections | Main action | Observed career situation |
| --- | --- | --- | --- |
| M3 | Defuse (2), Health recovery (1) | Apply for key project | L1, early Skill/Output gains |
| M6 | Health recovery (1), Defuse (2) | Apply for key project | C review, L1, manager asks for clearer results |
| M9 | Defuse (2), Prepare report materials (1) | Apply for key project | Explicit HR warning that organisational risks have piled up |
| M12 | Health recovery (1), Prepare report materials (1), Network maintenance (1) | Apply for key project | Second C review, still L1, manager warns about effort without results |

The uploaded event stream includes 56 submitted `take_action` results, all with `success=true`, and 57 official observations. Four productive key-project choices were made, but Skill, Network and Output became effectively flat at the observed values **9, 3, 3**, with occasional dips and rebounds, for many subsequent months. The same-moment `status_updates` promising positive changes were not consistently reflected in *later observed status*. The team has no grounds to claim why this happened: perhaps the system applied other consequences or an unreported mechanic, but none is established, and we must not infer hidden formulae or inspect packages. It is also insufficient evidence to say V5 simply lacked career-oriented main actions.

The agent's decision log mixed **review C / capability underperformance** with **HiddenRisk / organisational exposure**. These are different published failure directions. The first quarter's Defuse was justified by a single strained relationship and no explicit HR warning; later Defuse at M9 followed a clear accumulated-risk warning. Choosing Defuse with Energy did not displace the separate key-project main actions, but it did consume **6/12 total quarterly Energy**, leaving fewer chances for learning, reporting or networking. The agent seldom questioned why repeated main actions weren't translating into visible progress. The run's transcript was ~21,191 words through month 15, far above the preferred concise tool-loop style.

**V5.1 changes (general, not event-specific):** (1) Treat trust risks and weak performance reviews separately, so credible material organisational cues trigger timely Defuse while poor reviews drive targeted career repair; (2) audit expected vs observed Skill/Network/Output and review outcomes at each quarter and change approaches when a repeated action fails to improve them; (3) support productive, bounded initiative when organisational risk is genuinely quiet, with careful Health/Dignity safeguards; (4) reduce repeated commentary. The script-free in-context four-field log remains, now including actual outcomes of recent actions.

**No claim of optimality:** This is a partial run and an untested strategy revision; do not optimise on one scenario. Compare multiple independent runs and measure both 48-month survival and progression. If advertised positive effects repeatedly fail to appear in observations across new runs, document the reproducible official-tool evidence and ask organisers for clarification, without reading engine internals or asserting a hidden stat cap.

## Validation plan — do not claim success before trials
First ensure three Skills load, manifest is valid and every Energy expenditure is affordable. Perform at least three independent complete runs if feasible; log official completion, crisis/termination reasons, reviews, first promotion months, final level, Wealth, Health/Dignity, Skill, Network, Output, quantitative score, risk-control points and token usage. Audit risk warnings and whether the agent acted at the **next available opportunity**, while comparing against the original and rerun V4.1 and V4.5. For any poor result, inspect only the team's official game outputs to identify an avoidable general decision weakness, not a named-event answer or hidden numerical threshold. Do not automatically abandon an otherwise valid run at a weak review; incomplete runs conceal late failure modes and waste comparative evidence.

The broader objective is a **reliable three-run performance distribution**, not one lucky 72-point completion. The design is a hypothesis pending validation, not a guaranteed or mathematically optimal policy. Before final submission, include an authentic English `presentation.mp4` and validate `solution/` with the official command.
