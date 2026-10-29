# Development Decision Report — fins house | V5.7 Generalisation Candidate

## Evaluation basis and boundaries

The agent is designed for high **reliable** career-survival performance across a distinct hidden test set. The reported Stage 1 evaluation weights are quantitative simulation performance (mean over three runs), Skill design, and token efficiency. Consequently, a strategy that occasionally scores highly but fails a substantial fraction of runs is undesirable.

We used the organiser's published game interface and the official transcripts, action menus, feedback, ending reports and token counters from **our own local sessions**. These are legitimate development observations. We did **not** inspect game engine code, internal packages, unpublished scenarios, hidden state, test-set content or private scoring formulas. We do not assert causality from unmatched runs or single observed outcomes.

The Round 1 leaderboard provides a competitive external reference, but it must not be translated into a hard-coded numerical run target; the development and hidden test paths can differ.

## Local evidence

The table reports available individual runs, not controlled identical-seed comparisons. Incomplete runs and eliminated runs must not be treated as full-length token-efficiency victories.

| Candidate | Outcome | Local quantitative score | Total tokens | Main observation |
| --- | --- | ---: | ---: | --- |
| V3.1 | Completed | 51.95 | 61.35M | Stable but slow progression |
| V3.2 | Eliminated early | 21.68 | — | Financial failure |
| V4 | Completed | 66.02 | 48.93M | Competitive growth with substantial risk |
| V4.1 (first) | Completed | **72.00** | 42.28M | Strong career/risk balance on one path |
| V4.1 (rerun) | Eliminated | 35.51 | 28.78M | Second trust crisis; large between-run variance |
| V4.4 | Eliminated late | 57.39 | 39.54M | Trust failure after meaningful advancement |
| V4.5 | Eliminated | 23.22 | 15.30M | Trust collapse and underperformance |
| V5.2 | Completed | 65.75 | 64.77M | Risk concerns and incomplete promotion progress |
| V5.3 (initial) | Eliminated early | 22.40 | 0.98M | Optional commitments exhausted Health |
| V5.3 (corrected) | Completed | 70.33 | 56.96M | Strong survival and risk score; advancement limited |
| V5.4 | Completed | 65.57 | 62.91M | Greater narration and weaker Network/Wealth |
| V5.5 minimal | Eliminated | 21.50 | 4.00M | Insufficient cumulative Health protection |
| V5.6 minimal growth | Completed | 64.70 | 48.27M | Strong visible stats, poor remaining-risk score |
| V5.7 | **Not yet tested** | — | — | Generalised strategy candidate |

All scores here describe specific local paths. The V4.1 rerun in particular shows why the highest observed individual score is a poor proxy for a strategy's expected hidden-test performance.

## What changed, and why

### 1. Maintain hard survival safeguards without constant topping up

The minimal V5.5 run ended from Health exhaustion after several ordinary-looking career and social commitments. Some earlier versions also suffered severe Health declines before a recovery phase. By contrast, excess recovery was observed when Health was already full in later runs. The general lesson is to preserve a **buffer for cumulative events**, not to use a fixed numerical Health trigger or constantly maximise the bar.

The event Skill therefore evaluates declining capacity and the possibility that further story choices may occur before the next recovery opportunity. It favours a responsible, limited commitment over optional extra workload when Health is fragile.

### 2. Prevent trust crises and avoid unnecessary risk

Trust-related elimination occurred in multiple earlier versions despite good visible career stats. In V5.6, the run completed with excellent Health, Dignity, Skill and Network but a poor risk-control contribution. The observed game offered risk-reduction actions, yet the agent largely ignored recurring warnings.

The general lesson is to react to **credible unresolved incidents and repeated HR signals** before a crisis, not to spend risk-reduction resources mechanically each quarter. A weak performance review alone is not an organisational trust warning. Protection and growth can coexist when the offered menu provides separate planning Energy and a productive career action.

### 3. Do not sacrifice compounding career progress

A promotion early in a career horizon can increase future earnings and open new opportunities. Across local candidates, similar final levels were reached at different times, with corresponding Wealth differences. Repeated resource maintenance can leave professional progress behind.

The general lesson is to prepare for the **next real review** using current manager feedback and actual delivered results rather than a fixed development-run month or level target.

### 4. Correct ineffective repetition, without assuming hidden caps

Several completed runs showed extended periods where advertised Output or Network improvements did not translate into increased observed stats. This alone does not reveal a hidden cap, formula or reason for the discrepancy.

V5.4 attempted to address this by avoiding unproductive actions but sometimes reserved usable resources and repeatedly chose main actions with no visible benefit. The general lesson is to compare *offered* with *realised* effects and switch to another useful capability, delivery, relationship or risk option when appropriate. Hidden-risk mitigation must be assessed qualitatively because its progress may not appear as a visible stat.

### 5. Keep narration small, but respect tool correctness

V5.4 shortened the average game-tool reason substantially yet increased total tokens relative to V5.3. Its transcript also showed consecutive action calls without fresh observation in some places. Conversely, minimal instructions did not guarantee low token usage or good decision quality.

The implementation therefore requests short reasons, little or no between-tool prose, no unnecessary log checking and **fresh observation before every new choice**. Short prompt length is only one component of efficiency: repeatedly reprocessing a long conversation can dominate measured input tokens.

## Generalisation policy for the hidden test

The official hidden test uses different event scenarios from the local development set. Runtime Skills therefore intentionally omit:

- predetermined story titles, choice numbers or branch-specific responses;
- exact promotion targets or dates imported from local sessions;
- local Output/Network plateaus represented as universal stat caps;
- numerical Health maintenance thresholds guessed from one path;
- fixed Defuse quotas or hidden-risk thresholds;
- hard-coded final score targets taken from the leaderboard.

The handbook and live action menu remain the only authoritative sources for mechanics and valid choices. The Skills encode transferable principles: preserve runway, invest in meaningful advancement, recognise unresolved trust exposure, test realised returns and adapt to surprises.

## Remaining uncertainty and validation plan

**V5.7 has not been demonstrated to outperform the existing benchmarks.** The observed improvements are reasoning-based, not verified causal interventions. We also cannot infer the hidden evaluation score from local scores, nor assume equal scenario difficulty.

Before official submission, validate manifest syntax, Skill frontmatter and directory structure; confirm all Skills load, the official tool loop works, and the run can reach its official ending. Given finite credits, begin with a few independent complete runs and track completion, quantitative score, risk and advancement outcomes, final resource balance and tokens. Preserve a tested fallback candidate, and select for consistent performance rather than a single lucky high score.

Separately check the final ZIP, design documents, README consistency and authentic presentation video. Committing to GitHub or completing a local run does **not** constitute a competition submission.
