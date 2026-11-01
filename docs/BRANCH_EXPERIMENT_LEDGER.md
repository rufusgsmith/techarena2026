# Experiment ledger and branch map (for Rufus / Claude)

> **Submission history update (1 November 2026):** `josh/OFFICIAL-SUBMISSION-2-FROZEN` is the team's **second official submission (Round 2)**, created as a preserved copy of `josh/FINAL-RECOMMENDED`. New development should branch separately. The logged 68.87 outcome is a local simulation result; the scoreboard shows 70.73 for the team, not a score from that individual local test.
> **Current experiment (1 November 2026):** `josh/experiment-network-efficiency-v1` is an **untested**, one-line quarterly Energy-choice change from frozen official Submission 2: prefer Network maintenance to redundant additional reporting once work is documented and Health/HR are stable. The repository's current design reports and runbook contain its evaluation and submission instructions. No final-round score is claimed.

**Recommendation as of 30 October 2026:** [`josh/FINAL-RECOMMENDED`](https://github.com/rufusgsmith/techarena2026/tree/josh/FINAL-RECOMMENDED), based on [`josh/final-evidence-backed-v4-1`](https://github.com/rufusgsmith/techarena2026/tree/josh/final-evidence-backed-v4-1). **Only the latter was emulator-tested at 68.87; the recommended branch adds documentation and preserves `solution/` exactly.**

This is a map of **historical GitHub branches actually seen in this repository**, plus observed outcomes where the team supplied logs. Branch existence and a clear description **do not imply a completed test**. For a narrative, read [the complete handover](RUFUS_CLAUDE_HANDOVER.md).

## Naming and chronology

| Branch | Intent / change made | Outcome / evidence |
|---|---|---|
| `main` | Original three-Skill core, event, quarterly model with mechanical Act/Watch/Safe classification; historic prototype | Baseline, not final |
| `josh/strategy-v1` | Early three-Skill V2: proportional Act/Watch/Stable checks, less rigid repair | Partial M13 L2 C/C, Health 2; no full score |
| `josh/strategy-v3` | Feedback-driven delivery and review management | Partial about M24 L4; Health/HR concerns |
| `josh/strategy-v3-2` | Shorter Skills; less repeated reporting | Eliminated M8, 21.68, empty-wallet failure |
| V3.1 (historical commit in earlier report) | More systematic review / reporting, resilient survival | Completed 51.95, L4, old-landmines episode survived |
| `josh/strategy-v4` | Restored cash/capacity/trust checks + sustainable career focus | Completed 66.02, L5; 15/16 key projects, ten High-intensity |
| `josh/strategy-v4-1` | Better affordability, balanced Network, evidence-led choices | Completed reported 72.00, L5 M42; strongest one-off result |
| `josh/strategy-v4-2` | More direct review-to-delivery correction | Research variant; no full score established here |
| `josh/strategy-v4-3` | Refined review correction wording | Research variant |
| `josh/strategy-v4-4` | Delivery evidence, HR and career balance | Research variant |
| `josh/strategy-v4-5` | Stronger HR risk gating vs visible stat safety | Research variant |
| `josh/strategy-v5` | Large risk-severity taxonomy and four-field internal memory | Complex; not final |
| `josh/strategy-v5-1` | Further severity/mitigation rules | Complex; not final |
| `josh/strategy-v5-2-recovery` | Stronger response to career stagnation | Risk of overcorrecting into defensive main action |
| `josh/strategy-v5-3` | Health guard + preventive Defuse + productive main action | Completed reported 70.33, L5, near-zero ending risk |
| `josh/strategy-v5-4` | Evaluate marginal stat returns | Experimental, not final |
| `josh/strategy-v5-5-minimal` | Almost empty quarterly policy (~47 words) | Brevity experiment, not demonstrated superior |
| `josh/strategy-v5-6-minimal-growth` | Tiny balanced-growth policy (~122 words quarterly) | Brevity experiment |
| `josh/strategy-v5-7-adaptive` | Avoid repeated unproductive actions | Marginal-gains experiment |
| `josh/strategy-v5-8-marginal-value` | Compare actual value and elimination margin | Marginal-gains experiment |
| `josh/strategy-v6-adaptive-memory` | Context ledger + optional memory script | Completed V6-family 70.50, L5; optional memory not core requirement |
| `josh/strategy-v6-1-surgical-tuning` | Targeted small rule changes | Experimental |
| `josh/strategy-v6-2-health-runway` | Protect health until next recovery opportunity | Experimental |
| `josh/strategy-v6-3-explicit-health-warning` | Explicit Health=0 elimination reminder | Experimental |
| `josh/strategy-v6-4-event-health-guard` | Tighten health reasoning in event choices | Experimental |
| `josh/strategy-v6-5-hr-warning-guard` | React more explicitly to HR warnings | Experimental |
| `josh/strategy-v6-6-direct-risk-mitigation` | More direct Defuse guidance | Experimental |
| `josh/strategy-v6-7-promotion-visibility` | Make actual results visible for promotions | Experimental |
| `josh/strategy-v6-baseline-risk-guard` | Controlled risk-focused V6 baseline | Experimental |
| `josh/strategy-v6-baseline-risk-health-guard` | Add Health warning policy | Experimental |
| `josh/strategy-v6-baseline-risk-health-promotion-timing` | Promotion timing and buffer guard | Experimental |
| `josh/v6-career-stagnation-switch` | Switch actions after ineffective reviews | Experimental |
| `josh/v6-minor-low-health-choices` | Event choices protecting low Health | Experimental |
| `josh/strategy-v4-1-career-l5-by-42` | Accelerate promotion; keep V4.1 lineage | Career-focused benchmark; not final |
| `josh/strategy-v4-1-minimal-risk-guard` | Minimal stronger risk phrasing | Experimental |
| `josh/strategy-v4-1-career-persistent-risk` | Carry severe HR concern despite happy visible stats | At M18 L2/C, old landmines detonated; abandoned |
| `josh/simplified-rules-experiment` | Shrink three Skills ~1128→454 words, explicit priorities | L3 M18 B; landmine bomb M21; L3 with D review M24; abandoned |
| **`josh/final-evidence-backed-v4-1`** | Reset to original V4.1; six targeted quarterly rule replacements; other submission files preserved | **Completed 68.87, L5, 48/48, risk 0, H/D 10/10, no landmines** |
| **`josh/FINAL-RECOMMENDED`** | Duplicate exact tested `solution/` + clear top-level documentation | **CURRENT RECOMMENDATION; no new simulator call / no agent modification** |

The branch names do **not** imply the exact chronological order of every simulation, and a single branch may have had multiple local runs. The original V3.1 source is referenced in historical `solution/design/decision_report.md` by commit `cb44305a`; V3 original by `5510d761`; V3.2 original commit `02aa18d5`. Consult git history for those provenance details.

## Major full-run results that influenced the selection

| Run | Completed | Level | Score | Health + Dignity | Risk-control points | Notes |
|---|---|---:|---:|---|---:|---|
| V3.1 | Yes | L4 | 51.95 | 10 + 10 | 4/10 | Survived one landmine crisis; too much reporting, weaker outcomes |
| V4 | Yes | L5 | 66.02 | 10 + 10 | 8/10 | Strong career, more risk/Health-intensive actions |
| V4.1 best | Yes (team audit) | L5 | **72.00** | 10 + 10 | 10/10 | Highest historical observed run |
| V5.3 | Yes (team audit) | L5 | **70.33** | See original output | Very low final risk | Distinct strong candidate |
| V6 best | Yes | L5 | **70.50** | 10 + 10 | 8/10 | Wealth 38.5, Skill 111, Network 54 |
| Other V6 | Yes | L5 | 52.87 | 9 + 8 | 1/10 | HR landmine at M8, still survived |
| Other V6 | Yes | L4 | 58.08 | 18 total | 8/10 | Survival without L5 limited score |
| **Final selected** | **Yes** | **L5** | **68.87** | **10 + 10** | **10/10** | Wealth 36.8, Skill 108, Network 37; no HR explosion |

**Partial or fatal runs** are not comparable to full 48-month scores. Documented low-Health eliminations include **22.34 at M15**, **23.99 at M9**, **26.99 at M9**. Another V3.2 run was eliminated from financial exhaustion **21.68 at M8**. Some other experiments finished poorly, and some logs were stopped deliberately to save credits.

## Why V4.1 FINAL was chosen instead of chasing the maximum

This is a **risk preference based on the single observed final run**, not a claim of measured variance. Final submitted behaviour was:
- 16/16 productive key-project main actions rather than regular Lay low.
- 5 quarterly risk Defuses, chosen in response to actual warnings.
- Zero High-intensity work, which advertises Health/Dignity costs and additional HiddenRisk.
- Five or more severe warning moments successfully followed by continuing employment (exact count depends on wording).
- Health as low as 2 during the early story phases, then recovered; finished 10.
- No old-landmines explosion in the full transcript.
- L5 by Month 48 and risk=0. Network and Skill lower than the best runs but fully scored where Health/Dignity and Risk matter.

The key trade-off: trying to add extra performance points using more aggressive quarterly actions may worsen the downside in a few unlucky runs; trying to avoid *all* warning states by choosing Lay low can leave the character stuck at L2–L3. **Continue safely and productively** is the preferred middle way.

## Source confidence notes

- **Direct source/verified:** GitHub branches and Skill contents; original V4, V3.1 and V3.2 figures in the archived design report; full V6 70.50 and final 68.87 logs uploaded and read; simplified-rules experiment and persistent-risk run excerpts.
- **Historical summaries from team discussion:** V4.1 72.00, V5.3 70.33, some action-count audits and intermediate run details; link specific logs if Rufus later archives them.
- **Hypotheses:** expected score, lower run-to-run variance, interpretation of why any single action caused an HR event, and assumptions about the external evaluator's exact distribution.
- The simulator is stochastic/variable and the chosen model can behave inconsistently. Do **not** attribute every outcome to a one-sentence change without controlled repeated tests.
- Historical `solution/design` and `solution/README.md` are archived snapshots that predate the final full test. The current documents supersede their outdated status claims.

## Links

- [Final recommended branch](https://github.com/rufusgsmith/techarena2026/tree/josh/FINAL-RECOMMENDED)
- [Exact tested branch](https://github.com/rufusgsmith/techarena2026/tree/josh/final-evidence-backed-v4-1)
- [Original V4.1](https://github.com/rufusgsmith/techarena2026/tree/josh/strategy-v4-1)
- [Original V4](https://github.com/rufusgsmith/techarena2026/tree/josh/strategy-v4)
- [V5.3](https://github.com/rufusgsmith/techarena2026/tree/josh/strategy-v5-3)
- [V6 adaptive memory](https://github.com/rufusgsmith/techarena2026/tree/josh/strategy-v6-adaptive-memory)
- [Simplified-rules experiment](https://github.com/rufusgsmith/techarena2026/tree/josh/simplified-rules-experiment)
- [Persistent-risk experiment](https://github.com/rufusgsmith/techarena2026/tree/josh/strategy-v4-1-career-persistent-risk)
