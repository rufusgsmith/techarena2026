# Test results and evidence for the final report — fins house
**Updated 1 November 2026.** This document consolidates *recorded* outcomes, not a complete per-execution test database. The same branch may have been run more than once, and many short experiments were stopped without a final score. **Do not infer a score merely from a branch name.**

## Official result (different from local tests)
- **Official second-submission / Round 2 leaderboard: 70.73** (team-reported).
- This is **not** the score from the separate local 68.87 run; the precise ZIP submitted to the official evaluator has not been independently matched to GitHub bytes.

## Completed 48-month local tests

| Version / tested strategy | Result / 100 | Final level | Evidence and relevant observation |
| --- | ---: | --- | --- |
| V3.1 | 51.95 | L4 | Recorded in historical design report; finished but limited advancement; experienced a landmine event |
| V4 | 66.02 | L5 | Historical design report; productive projects with substantial High-intensity use |
| V4.1 family — best recorded single run | **72.00** | L5 | Historical team audit; not a proven mean or guaranteed repeatable score; original full log is not archived here |
| V5.3 | **70.33** | L5 | Historical team-reported completed run; low reported final risk |
| V6 adaptive-memory family — strong run | **70.50** | L5 | Reviewed complete log; Health/Dignity 10/10, Network 54, Skill 111, final risk-control contribution 8/10 |
| Other V6 full run | 52.87 | L5 | Recorded full run; survived a landmine setback and finished with weaker risk/overall outcome |
| Other V6 full run | 58.08 | L4 | Recorded full run; demonstrated that 48-month survival alone is insufficient |
| Evidence-backed V4.1 / restored Round 2 runtime | **68.87** | L5 | Reviewed complete local test: 48/48, H/D 10/10, Skill 108, Network 37, Output 30, Wealth 36.8, risk-control 10/10; no recorded landmine explosion |
| **Adaptive Network V2** (`josh/experiment-adaptive-network-v2`) | **67.38** | **L5** | **User-supplied full final result on 1 Nov 2026:** 48/48, H/D 10/10, Skill 130, Network 54, Output 33, Wealth 33.5, risk-control 5/10; experienced an old-landmines event around Month 28 |

**Adaptive Network V2 score breakdown (direct final simulator output):**
Career 15/30; Wealth 8.38/20; Health and Dignity 15/15; Skill 15/15; Risk Control 5/10; Network 9/10. **Total 67.38/100.**
The ending report printed `competition_partial_score: 47.16` separately; **67.38** was its reported **quantitative_score**, so do not confuse the two.
V2 local output folder identifier: `20261101T200012Z`; run session ID `career-sim-runner-981026268521`. The full transcript and score report were on Josh's Mac, **not checked into this GitHub repository**.

## Eliminated, incomplete, and abandoned runs

| Version / description | Score reported | Ending / limitation |
| --- | ---: | --- |
| V3.2 (`josh/strategy-v3-2`) | 21.68 | Eliminated around Month 8, financial exhaustion |
| Earlier Health-failure experiment | 22.34 | Eliminated around Month 15; exact unique branch-to-run mapping not confirmed here |
| Earlier Health-failure experiment | 23.99 | Eliminated around Month 9; exact unique branch-to-run mapping not confirmed here |
| Earlier Health-failure experiment | 26.99 | Eliminated around Month 9; exact unique branch-to-run mapping not confirmed here |
| Post-Round-2 Network-efficiency V1 (`josh/experiment-network-efficiency-v1`) | 21.98 | Eliminated around Month 24 following weak reviews and capability dismissal |
| Post-Round-2 Wealth-efficiency V1 (`josh/experiment-wealth-efficiency-v1`) | 22.40 | Eliminated around Month 3 with Health 0 |
| V1, V3, simplification and many V4–V6 subvariants | **No verified final score** | Partial logs, interrupted tests, or branches representing edits without a complete archived result |
| Experimental L5-triggered Network variant (`josh/experiment-l5-endgame-network-v1`) | **No verified final score** | User cancelled the run; superseded by level-independent V2 |

## Failure cases and lessons for the debugging report

These are **observed failures, costly setbacks or abandoned tests**, not proof that an isolated wording change caused an outcome. Some ended early, some completed all 48 months with a disappointing score, and others were stopped deliberately. Where a run's exact branch mapping or raw log is missing, that limitation is stated explicitly.

| Version / case | What happened in the observed run | Practical lesson | Evidence status |
| --- | --- | --- | --- |
| **V3.2 — financial exhaustion** (`josh/strategy-v3-2`) | Eliminated around **Month 8**, **21.68/100**, after an empty-wallet failure; short instructions had weakened cash discipline. | Keep recurring obligations and discretionary affordability in the decision process even when simplifying Skills. | Historical report and handover; do not attribute the entire failure to one choice. |
| **Health-zero failures** (several V6-era tests) | **23.99/100 at Month 9**, **26.99/100 at Month 9**, and **22.34/100 at Month 15**; each reached **Health 0**. | Protect capacity and recover from real Health strain without neglecting career progress. | Recorded historical test results; precise one-to-one branch mappings are not verified. |
| **Post-Round-2 Wealth efficiency** (`josh/experiment-wealth-efficiency-v1`) | Eliminated around **Month 3**, **22.40/100**, when Health reached 0. | A narrow optimisation can still fail catastrophically on a different event sequence. | Team-observed local run; full raw log not archived in GitHub. |
| **Post-Round-2 Network efficiency** (`josh/experiment-network-efficiency-v1`) | Eliminated at **Month 24**, **21.98/100**, after weak reviews (**C at M6, C at M12, D at M18**) and capability dismissal; remained L1. | Visible Skill instructions alone cannot guarantee deliverable results or satisfactory reviews. | Local-run outcome discussed in handover; no proof networking wording caused dismissal. |
| **Simplified-rules experiment** (`josh/simplified-rules-experiment`) | Initially reached **L3 at Month 18**, then a **Month 21 landmine** cut Output approximately **16 → 6**. The agent used Defuse but also chose **Lay low** for the independent main action; **L3 with a D review at Month 24**. | Risk mitigation should use quarterly Energy when appropriate without routinely surrendering the separate career opportunity. | Partial test only; **no verified completed score**. |
| **Persistent-risk wording experiment** (`josh/strategy-v4-1-career-persistent-risk`) | Despite stronger HR wording, a run had an **old-landmines explosion by Month 18** and remained **L2 with a C review**; high-intensity choices under warnings were observed. | Vague risk reminders can be ignored or misinterpreted; extra wording does not guarantee safer actions. | Partial/abandoned run; **no final score**. |
| **V3.1 — weak full-run outcome** | **48/48**, **51.95/100**, final **L4**; experienced a landmine around **Month 41** and overemphasised reporting and high-intensity activity. | Surviving a landmine is possible, but insufficient career progression can cap the score. | Historical completed run. |
| **Other V6 completed runs** | One finished **52.87/100, L5**, following a landmine around **Month 8** and scored **1/10** for risk control; another finished **58.08/100, L4**. | Risk control matters even when reaching L5; survival without promotion also underperforms. | Historical completed-run summaries; not necessarily unique Git branches. |
| **Adaptive Network V2** (`josh/experiment-adaptive-network-v2`) | **48/48**, **67.38/100**, **L5**. A **Month 28 landmine** sharply reduced Output; final risk-control contribution was **5/10** despite Skill **130** and Network **54**. | Strong visible stats cannot compensate reliably for unresolved hidden organisational risk. This motivated the narrower V3 Defuse rule. | **Direct user-supplied final score**; raw transcript remains on Josh's Mac. |
| **Earlier V1 and V3 development tests** | V1 was stopped around **Month 13** (**L2, C/C reviews, Health briefly 2**). V3 was interrupted around **Month 24**, having reached **L4** but with Health/HR concerns. | Intermediate statistics are useful debugging evidence, but not completed-run scores. | Partial tests only. |
| **L5-triggered Network experiment** (`josh/experiment-l5-endgame-network-v1`) | Cancelled before a completed result because a career-level-specific instruction might generalise poorly to different progression structures. | Prefer conditions based on observed reviews and relationships, not a hardcoded level trigger. | Deliberately cancelled; **no final score**. |
| **Early-health-safety candidate** (`josh/experiment-early-health-safety-v1`) | Created but not chosen as the replacement for the restored baseline; no validated completed result has been recorded. | A proposed safeguard is not a successful or failed test without observed evidence. | Not adopted / **no confirmed full test**. |

**Reporting cautions:** Distinguish *eliminated* (ended before Month 48), *completed with a weak score*, *partial/abandoned*, and *created but untested*. Logs and changing event sequences do not isolate causality. Report the exact score only where actually recorded, and never label an interrupted run as a 48-month result.

## Latest ongoing test — **not a final score**
- **Current experimental branch:** `josh/experiment-adaptive-network-risk-v3`, with a **narrowed** evidence-based Defuse instruction and the adaptive Network instruction carried over from V2.
- Latest result supplied as of preparing this note: **Month 31 / 48**, **L4**, Health 10, Dignity 10, Skill 73, Network 36, Output 26, Wealth 18. **No final V3 score yet.**
- At Month 30, the agent used **Defuse legacy risk (2 Energy)** in response to repeated HR warnings, **Network maintenance (1 Energy)** and **Apply for a key project** as its independent main career action. This is an observed decision pattern, **not proof** of a higher final score.
- V2's earlier risk-loss episode motivated a narrower V3 Defuse policy. Different event histories mean a single run cannot establish that one line of Skill text caused a different outcome.

## Suggested report interpretation
1. **Design:** Three concise Skills split tool control, individual events and quarterly planning. Core priorities: solvency, capacity, workplace trust and productive career progression.
2. **Debugging evidence:** Financial/Health eliminations showed that over-simplification can remove safeguards. Over-defensive versions missed promotions. A V2 Month-28 landmine setback reduced its final risk-control score to 5/10 despite high Skill and Network.
3. **Iteration:** V3 narrows Defuse to specific unresolved organisational risks or serious/repeated concerns while keeping networking and the independent career action. The Month-30 choice demonstrates intended behaviour, but final performance remains unverified.
4. **Generalisation:** Do not claim superiority or a statistical success rate from one run per version. Simulator scenarios vary. No fixed level triggers, unseen mechanics or static event-answer mapping are needed for the latest V3 change.

## Sources within this repository
- [Experiment ledger](BRANCH_EXPERIMENT_LEDGER.md) — full branch map and historical scored tests.
- [Full Josh-to-Rufus handover](RUFUS_CLAUDE_HANDOVER.md) — detailed development chronology and limitations.
- [Historical decision report](../solution/design/decision_report.md) — older results and scoring dimensions.
- [Historical Git archive](https://github.com/rufusgsmith/techarena2026/tree/josh/DEVELOPMENT-HISTORY-ARCHIVE) — preserved historical code snapshots, **not** a scored-run log archive.

**Important:** GitHub contains instructions, development notes and scores above, but **not every raw transcript, `events-*.jsonl`, or `score_report.json` from Josh's local emulator runs**. To make a fully auditable test dataset, the team would have to separately upload those actual local files. In the final report, clearly distinguish **official leaderboard**, **local completed test**, **early termination**, and **partial observation**.
