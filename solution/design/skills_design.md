# Skills Design — fins house | Restored Round 2 baseline

**Updated 1 November 2026.** This describes the exact runtime strategy on frozen official Submission 2, preserved on working branch `josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2`. The manifest and all three Skills are unchanged.

## Agent architecture

One JiuwenSwarm agent completes a 48-month simulated career with the designated MCP tools: `new_game`, `observe`, `take_action`, `check_latest_logs`, `show_employee_handbook`. The agent reads rules as needed, observes live stats and choices, takes an offered action with one concise reason and re-observes. It uses logs only for consequential uncertainty.

| Skill | Primary responsibility |
| --- | --- |
| `career-survival-core` | Running the tool loop and carrying key information about money, capacity, workplace trust and career development |
| `event-decision` | Evaluating immediate and ongoing professional, financial, interpersonal and workload consequences of monthly event choices |
| `quarterly-planning` | Allocating 3 Energy and selecting an independent, productive quarterly main career action |

Short Skills avoid copying the handbook into every decision and avoid costly verbose decision narration. No custom script or local file execution is required inside the agent. The design does not depend on access to hidden simulator data.

## Policy logic

**Money:** Check affordability and future obligations, especially when reserves are low. Quarterly Energy is not a direct source of Wealth.

**Capacity:** Consider Health, Dignity and existing commitments; recover when strained rather than overcommitting.

**Trust:** Track genuine HR warnings, unresolved interpersonal conflict and delivery risks beyond one friendly message. Preventive `Defuse legacy risk` consumes quarterly **Energy**, **not** the main career action. Reserve `Lay low` for genuinely acute employment danger.

**Progress:** Prioritise real delivered work and advancement rather than recognition without evidence. `Apply for a key project` is a default when offered and feasible because it has produced combined Output, Skill and Network gains in observed runs. Reviews and actual bottlenecks can justify choosing a different main action. Report results when achievements deserve recognition; do not endlessly re-report the same activity.

**Risk:** Avoid habitual `High-intensity work`, which can increase hidden organisational risk and drain wellbeing. Respond to observed conditions, not invented thresholds or fixed action schedules.

## Iterative design choices

Earlier approaches included too much repetitive reporting or high-intensity effort, lacked sufficient cash discipline, or became too complex with nested risk classifications and special-case instructions. Some versions reached strong levels and scores, while others failed early from money or health exhaustion. A critical lesson was that the agent could spend Energy on risk mitigation **and still choose an advancing main action**.

We froze an evidence-backed policy after a full local **68.87/100** run that survived 48 months, reached L5 and ended with Health/Dignity 10/10 and final hidden risk 0. The team separately reported **70.73** on the official scoreboard; the exact upload archive is not confirmed by GitHub.

A later isolated Network-efficiency wording experiment produced no demonstrated gain in a single local run and was abandoned. This working branch contains **none of that behavioural edit**. Our key limitations remain randomness across simulations and lack of repeated-run evidence for causal comparisons.

See `decision_report.md` for observations, risks and evidence boundaries. These reports explain the design; runtime instructions remain exclusively in the manifest and Skills.
