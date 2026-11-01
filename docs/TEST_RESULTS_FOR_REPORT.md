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

| **Adaptive Network + Risk V3 — Rufus independent run** (same V3 three-Skill blobs) | **35.83** | **Eliminated M29** | **1 Nov 2026, full supplied Rufus ZIP:** trust crisis after second major blow-up; old-landmines incident at M25, risk control **0/10**, ending Wealth **2.3**, Health+Dignity **16**, Skill **46**, Network **33**; same runtime Skill files verified by Git blob hashes against this branch |
| **Adaptive Network + Risk V3** (`josh/experiment-adaptive-network-risk-v3`, narrowed Defuse rule) | **69.72** | **L5** | **User-supplied full transcript and final score on 1 Nov 2026:** 48/48, L5 by M42, Health 9, Dignity 10, Skill 130, Network 54, Output 38, Wealth 33.9, final risk raw 2 (8/10 risk points); no old-landmine explosion found in supplied transcript |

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

## Completed Adaptive Network + Risk V3: detailed audit

- **Strategy branch:** `josh/experiment-adaptive-network-risk-v3` (narrow, evidence-based HR Defuse condition; adaptive Network wording retained). **Local quantitative score: 69.72/100; completed all 48 months, L5 by Month 42.**
- **Final raw values:** Health **9**, Dignity **10**, Skill **130**, Network **54**, Output **38**, Wealth **33.9** (the final printed stat rounds this to 33), ending hidden-risk raw **2**.
- **Weighted score contributions:** Career **15/30**; Wealth **8.47/20**; Health+Dignity **14.25/15**; Skill **15/15**; Risk Control **8/10**; Network **9/10**. Total **69.72/100**. The separate `competition_partial_score: 48.81` is **not** the final quantitative score.
- **Quarterly action audit from the supplied 4,386-line transcript:** **16/16** main actions were `Apply for a key project`; **3** `Defuse legacy risk` choices (Months **15, 24, 30**); **15** Network maintenance; **6** Health recovery; **9** Prepare report materials; **0** High-intensity work; **0** Lay low. The transcript does **not** show an old-landmines explosion. These counts refer to this one run, not all V3 executions.
- **Concrete debug evidence:** At Month 24 the HR partner said risks had piled up; the agent used two Energy on Defuse and its remaining Energy on Network maintenance, then still applied for a key project. At Month 30 repeated HR warnings prompted the same Defuse + Network + project pattern. This demonstrates the intended separation of risk insurance from career advancement, although later ending risk **2** shows mitigation was incomplete.
- **V3 against V2 (one completed run each):** V3 **69.72** versus V2 **67.38** (**+2.34 points**). Risk Control improved from **5 to 8** (**+3.00**); Wealth contribution **8.38 to 8.47** (**+0.09**); Health/Dignity contribution **15 to 14.25** (**-0.75**); Career, Skill, and Network contributions stayed at **15, 15, and 9**, respectively. These shifts sum to **+2.34**. Different scenario sequences prevent a causal claim for the Skill edit.
- **Other benchmarks:** V3 is **0.85 above** the standalone local **68.87** restored Round-2-baseline run, but **1.01 below** the separately reported official Round 2 **70.73** score; local-versus-official results are not directly controlled comparisons.
- **Run identifiers from actual terminal output:** `career-sim-runner-73d4616b6807`; local output directory suffix `20261101T205144Z`; session `a859090b739b4712b82413d7ef5ac0a3`; model `deepseek-v4-flash`; recorded model cost **$1.205342**.
- **Evidence:** Complete transcript and final score were supplied in conversation as `Pasted text(20261101-213921).txt`; the machine's `transcript-20261101T205144Z.log`, events JSONL, and `score_report.json` remain **on Josh's Mac**, not in GitHub. This report is a derived audit, not a raw-log archive.
- **Headroom (counterfactual only):** Final risk raw 0 rather than 2 would have added **2 points**, and Health 10 rather than 9 another **0.75**, all else equal. There is no guarantee an altered policy can achieve both without losing other points.

### V3 independent-run failure — Rufus (1 November 2026)

**This is critical counterevidence to treating Josh's 69.72 as V3's expected score.** Rufus ran the **identical** three runtime Skill files (`career-survival-core` blob `c0fc59e143d635930ddffcd350756c56297eba91`, `event-decision` `59fd0b27a91dbc8ee2430bc206bb09715026bb4a`, `quarterly-planning` `b1c71207fdeb492b77b127a54ab1dfa8ed2f55db`), confirmed by comparing the Skill contents embedded in his tool-result log to GitHub. The uploaded ZIP contained `score_report.json`, `transcript-20261101T211818Z.log`, `events-20261101T211818Z.jsonl`. The raw archive is **not** committed to GitHub.

- **Outcome:** eliminated **Month 29/48**, **L4**, `quantitative_score: 35.83`, `competition_partial_score: 25.08` (different metric), final Risk Control **0/10** (raw hidden risk **10**), Wealth **2.3**, Health+Dignity **16**, Skill **46**, Network **33**. Run session `e87864e75cbd4888943c10159ed22f3c`; completed run exit code 0 refers to runner success, **not survival**.
- **Career progression:** Rufus was **L1 at M6 (C)**, **L2 at M12 (C)**, **L3 at M18 (B)**, and **L4 at M24 (B)**. Josh's successful independent V3 run had reached **L4 already at M18**. Scenario paths differed substantially.
- **Warning chronology:** mild HR risk at **M10/M15**, severe at **M16** ("risks have piled up") and **M17** ("you're on your own"). Rufus Defused **M18**. Serious warnings recurred at **M22/M23**; at **M24**, despite this recent history, the agent used **two Health recovery** actions (Health **5→9**) and **Prepare report materials**, with **no Defuse**. The most recent M24 HR signal sounded milder, but the serious M22/M23 warnings had not been demonstrably resolved.
- **M25 first blow-up:** HR said "you're on your own". After the agent joined senior colleagues in a named complaint about a toxic VP culture, the next tool observation reported **"Old landmines all go off at once"**, with visible Output **21→10**, Wealth **5→1** and Dignity **10→8**. The order is documented; do **not** assert that joining a legitimate complaint by itself caused the accumulated landmines.
- **M27 mitigation:** Rufus used a **second Defuse** and **Health recovery** while keeping a **key-project main action**. This protected career momentum but did not reverse previous high hidden risk.
- **M29 dismissal:** HR warned **"Everything you buried is about to go off."** The agent then chose to **rewrite an incident-accountability report to reflect actual facts rather than falsely blame an intern**. The next observation reported **"Trust crisis — a second major blow-up"** and ended the game. The log does **not** prove the truthful report caused the crisis: high unresolved organisational risk was already signaled.
- **Quarterly audit:** There were only **two Defuse actions**, at **M18 and M27**, and **one High-intensity work** allocation (M9). **At M24 there were enough Energy points to combine one Health recovery (1) with Defuse (2)** instead of two recoveries plus reporting. This is a specific testable counterfactual, not proof it would have prevented dismissal.
- **Consequence:** One independent V3 run produced **69.72 (L5, 48/48)**, another **35.83 (L4, eliminated M29)**, a **33.89-point observed spread** with **n=2**. Never claim a measured success probability, average performance or improved reliability from these two runs. Treat V3 as **not proven safer** than the preserved official Round 2 fallback.

**Candidate next hypothesis (not implemented):** At each quarterly planning point, explicitly retain serious unresolved HR warnings from recent months and prefer *one Health recovery + one Defuse* where both needs genuinely compete, rather than filling Health to its cap and ignoring an escalating trust crisis. Do **not** hardcode a month, event answer or guaranteed recovery; validate on multiple independent runs. Keep the submitted Round 2 baseline frozen.

## Suggested report interpretation
1. **Design:** Three concise Skills split tool control, individual events and quarterly planning. Core priorities: solvency, capacity, workplace trust and productive career progression.
2. **Debugging evidence:** Financial/Health eliminations showed that over-simplification can remove safeguards. Over-defensive versions missed promotions. A V2 Month-28 landmine setback reduced its final risk-control score to 5/10 despite high Skill and Network.
3. **Iteration:** V3 narrows Defuse to specific unresolved organisational risks or serious/repeated concerns while keeping networking and the independent career action. The completed V3 test scored **69.72** with three proportionate Defuse choices, 16/16 project main actions and no observed landmine explosion; ending risk was still 2.
4. **Generalisation:** Do not claim superiority or a statistical success rate from one run per version. Simulator scenarios vary. No fixed level triggers, unseen mechanics or static event-answer mapping are needed for the latest V3 change.

## Sources within this repository
- [Experiment ledger](BRANCH_EXPERIMENT_LEDGER.md) — full branch map and historical scored tests.
- [Full Josh-to-Rufus handover](RUFUS_CLAUDE_HANDOVER.md) — detailed development chronology and limitations.
- [Historical decision report](../solution/design/decision_report.md) — older results and scoring dimensions.
- [Historical Git archive](https://github.com/rufusgsmith/techarena2026/tree/josh/DEVELOPMENT-HISTORY-ARCHIVE) — preserved historical code snapshots, **not** a scored-run log archive.

**Important:** GitHub contains instructions, development notes and scores above, but **not every raw transcript, `events-*.jsonl`, or `score_report.json` from Josh's local emulator runs**. To make a fully auditable test dataset, the team would have to separately upload those actual local files. In the final report, clearly distinguish **official leaderboard**, **local completed test**, **early termination**, and **partial observation**.
