# Decision report

## Objective

The agent seeks to complete all 48 months and achieve sustainable career progression, Wealth, professional capability, relationships, Health, Dignity and risk control. These are competing objectives under uncertainty: excessive caution can forgo growth, while unchecked short-term gains may create vulnerability or end a run.

## Decision method

At each decision, `career-survival-core` checks current observations, trends, warnings, review results and the offered phase. It categorises needs qualitatively as Act, Watch or Stable. These labels are our own planning language, not unpublished simulator thresholds. It then delegates to `event-decision` or `quarterly-planning`.

For a monthly event, the agent reads all choices, separates explicitly stated outcomes from plausible but uncertain effects, and considers immediate costs, professional obligations, delayed consequences and ongoing commitments. It prioritises serious survival and integrity hazards before comparing sustainable Skill, Output, Network and financial benefits. If all choices involve damage, it chooses the most manageable trade-off instead of refusing to act.

For a quarterly phase, the agent considers how to use up to three Energy points across recovery, capability, relationships, output and risk mitigation. It avoids automatic exhaustion of Energy when the remaining actions would cause unjustified harm. The separate main career action is normally used when beneficial. Six-month performance grades and promotion feedback inform future plans without becoming guessed promotion equations.

## Public information and boundaries

The design relies on the public handbook and rules, the current `observe` result, offered choices, and relevant official logs from the same run. The public rules establish directional Energy/main-action effects, salary by level and broad review and failure directions; they do not disclose exact thresholds, event probabilities or scoring internals.

We do not inspect internal packages, databases, private state, hidden parameters or evaluation data. We do not encode event-name response mappings or optimise for memorised development scenarios. The proposed logic is intended to remain useful across different event sequences or narrative wording.

## Risks and mitigations

- **Early failure:** respond to credible Health, Dignity, solvency, relationship, review and organisational warnings before speculative gains.
- **Over-conservatism:** an Act label is not an unconditional veto; modest and reversible costs may be justified for stronger long-term outcomes.
- **Unbalanced progress:** assess Skill, Network and Output from trends, responsibilities and performance feedback, not raw cross-stat comparisons.
- **Wasteful resources:** use available and affordable quarterly actions deliberately; reassess after each tool action and do not force harmful spending.
- **Organisational risk:** prefer honest, appropriate and respectful handling of workplace problems; consider the published risk-control action when credible evidence warrants its opportunity cost, rather than on a memorised calendar.
- **Token overhead:** keep action notes short, load the handbook at most once when needed and avoid retrieving unchanged logs repeatedly.

## Validation and future revision

Initial manual command-line exploration illustrated the effects of poor Health management and professional trust problems. Those were manually selected actions, not evidence of AI-agent performance. An offline instruction review identified overly rigid vetoes, raw-stat comparison and automatic spending as plausible design weaknesses. These are qualitative design concerns, not measured performance improvements.

When model-driven logs are available, record survival length, career level, quantitative score, review trajectory, relevant warning responses and tokens per surviving month. Check whether the agent actually follows the Skills, then make only small, generalisable changes that address repeated or consequential reasoning problems. A single favourable or unfavourable run is insufficient to establish a reliable improvement. Do not infer hidden game rules from repeated probing.

**Before final submission:** replace or supplement this validation section with confirmed findings from the actual chosen agent version, and ensure the video accurately reflects the final Skills and evidence.
