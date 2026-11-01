# Development Decision Report — fins house | Restored Round 2 baseline

**Updated 1 November 2026.** Final-round working branch: `josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2`. It restores exactly the frozen Round 2 **runtime agent** from `josh/OFFICIAL-SUBMISSION-2-FROZEN`, with no new behavioural rules.

## Goal and principal choices

The 48-month simulation rewards career progression, Wealth, Health/Dignity, Skill, risk control and professional Network. Our aim is a strong **complete** outcome rather than a single peak run. The design balances real performance with employment, financial and health continuity.

The central strategy is to **separate quarterly Energy use from the main career action**. Preventive `Defuse legacy risk` should not by itself cause the agent to abandon a useful `Apply for a key project` action. `High-intensity work` is rare. The agent is cautious about discretionary spending when Wealth is thin and follows live feedback rather than fixed hidden thresholds.

## Development evidence

| Historical version | Outcome from available records | Lesson |
| --- | --- | --- |
| V3.1 | 51.95/100, full 48 months, L4 | Safety and publicity without enough career progression can underperform |
| V3.2 | 21.68/100, eliminated at Month 8 | Short policies must still preserve cash safety |
| V4 | 66.02/100, 48 months, L5 | Project focus supported promotions, but frequent High-intensity introduced risk |
| V4.1 family | One local run reported 72.00/100, L5 | Best historical single result; not a measured average |
| V5.3 | One local run reported 70.33/100, L5 | Different risk management policy could also work |
| V6 | One completed local run 70.50/100, L5, Network 54 | Higher Network possible, but with some residual risk |
| **Frozen Round 2 baseline** | **68.87/100, 48/48, L5, Health 10, Dignity 10, final hidden risk 0** | Selected as the evidence-backed fallback |
| **Official Round 2 leaderboard** | **fins house 70.73** | Separate competition result, not the 68.87 local test |
| Network-efficiency experiment | **21.98/100, eliminated Month 24, L1** | **Rejected** after one local run; no demonstrated benefit |

### Selected baseline: detailed local result

| Dimension | Points earned |
| --- | ---: |
| Career level | 15 / 30 |
| Wealth | 9.20 / 20 |
| Health and Dignity | 15 / 15 |
| Skill | 13.50 / 15 |
| Risk control | 10 / 10 |
| Network | 6.17 / 10 |
| **Total** | **68.87 / 100** |

Its final raw values were Wealth 36.8, Skill 108, Network 37, Output 30, Health/Dignity 10/10, final hidden risk 0. Reviewed action counts: **16/16 key-project main actions**, **5 Defuse**, **6 Health recovery**, **11 Network maintenance**, **21 Prepare report materials**, **0 High-intensity**, and no logged landmine explosion. These results describe **one local simulation**. They do not establish that every future run will complete or score similarly.

## Why the Network experiment was rejected

We changed just one quarterly instruction to favour networking over redundant report preparation. In its subsequent local test, the agent **did not choose Network maintenance in the reviewed quarters**. Instead, early weak Output and performance reviews made it prioritise report materials, recovery and Defuse. It remained **L1** with reviews **C (Month 6), C (Month 12), D (Month 18)**, and was dismissed for capability at **Month 24** after a second weak half-year review.

The Month 18 feedback said recent incidents had caused dropped work and missing updates. HR reported rising risk around Months 17–19. The run therefore shows a serious **performance-review and workplace-risk failure**, not evidence that a Network-point adjustment is an effective optimisation. Because the game presents differing workplace scenarios, **we cannot infer that the single wording change caused the failure**. It could have happened with the baseline too.

We rejected the variant rather than layering further rules onto an unvalidated branch. Future investigation should focus on why key-project applications do not always translate into reviewable outcomes, without automatically sacrificing the effective project strategy.

## Limits and validation

We used public game documentation, available Git history and our own run outputs, not hidden simulator implementation, private event tables or invented numerical elimination thresholds. Differences between one run of each variant do not establish causation or statistical reliability.

The team-reported official score **70.73** is independent evidence of competitive performance, but we cannot establish the exact original ZIP bytes from the repository alone. The original frozen Round 2 agent is preserved as an immutable reference; changes should occur only on separate branches and be validated with complete runs.

## Final submission

All three runtime Skills and `manifest.json` are unchanged in this working branch. The repository `presentation.mp4` remains **0 bytes** and must be replaced by the team's real playable recording **in the actual archive**. Check organiser format and video instructions, assemble and inspect the final ZIP, and submit before **2 November 2026, 00:01 GMT**. An invalid upload is not an alternative to a known working submission.
