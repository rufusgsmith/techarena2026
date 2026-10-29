# Development Decision Report — fins house | V6 Adaptive Memory Candidate

## Evaluation objective and boundaries

Optimise reliable performance on unseen scenarios. Published Stage 1 scoring weights live play over three official runs (80%), Skill design quality (10%) and token efficiency (10%). Local runs are development evidence, not official predictions. We analysed our own tool-visible logs, published handbook and action menus, not simulator internals or hidden evaluation data.

The organisers' Discord clarification permits using development-run patterns for a general adaptive strategy, not hard-coded event answers or unpublished formula guesses. It also permits Skill scripts to store data within one run. It does not establish that an authorised script executor is always available.

## Evidence that guided changes

- V4.1 completed at 72.00 in one development run but was eliminated by a trust crisis in another: high peak score does not establish reliability.
- V5.5 was eliminated after Health exhaustion: protect a margin against cumulative strain.
- V5.6 completed with 64.70 yet had weak organisational-risk scoring: visible stats do not establish trust stability.
- V5.7 reached L4 at Month 30 but was still L4 at Month 42 when interrupted: accumulating skill does not automatically generate promotions.
- V5.8 reached L2 at Month 6, L3 at Month 18 and L4 at Month 24, but was eliminated by Month 39 with a reported local quantitative score of 43.32. Its local transcript included repeated HR warnings, no selection of the explicit risk-reduction quarterly option across 12 planning phases, and the same key-project main action in all 12 phases. These are unmatched, scenario-specific observations, not proven hidden mechanics.

## V6 intervention

**Risk continuity:** Retain material HR warnings, unresolved incidents and whether mitigation followed them. Treat severe or recurring warning signals as evidence for timely risk reduction, without inventing a hidden numeric risk threshold. Positive feedback alone does not guarantee previous exposure cleared. Weak reviews alone are not HR incidents.

**Career adaptability:** Use manager feedback and realised gains to choose current promotion investments. If technical Skill improves while actual delivery or recognition is the bottleneck, prioritise the latter. Switch when repeated actions fail to deliver useful progress, rather than always selecting the same main action.

**Survival without overprotection:** Recover when Health/Dignity/cash buffers are actually threatened. Do not waste planning resources on safe, high or already-capped stats when career development or credible risk reduction is more valuable.

**Compact run-only memory:** The new script under career-survival-core/script/run_memory.py stores small qualitative observations and action outcomes in its own JSON file in the authorised current run workspace, guarded by a new run token. It neither reads engine data nor communicates with the game. If no authorised script executor is available, the agent must use an in-context ledger instead without searching for tools. The script's separate major-risk watch retains significant earlier warnings even after numerous routine HR updates. Script execution in the pinned agent has not yet been validated.

## V6 completed-run evidence and V6.1 limited adjustment

A V6 local development run completed all 48 months at L5 with quantitative score 70.50, risk-control contribution 8/10 and 47,095,111 total tokens (about 981,148 per survived month). The agent used the explicit quarterly risk-defusing action twice, but selected the same key-project main action in each of 16 quarters; occasional high-intensity investments continued after renewed HR warnings. Late events also showed deferment of a consequential product-scope correction and acceptance of some disputed blame. These observations motivated only small changes to quarterly marginal-value comparison and the event-decision guidance for prompt, tactful factual clarification. A single run cannot establish V6.1 improvement or general reliability; V6 remains preserved as the benchmark. V6's optional file-memory script was installed but no call to execute it appeared in the observed run, and no run-local memory file was found; the fallback strategy remained usable.

## Testing and remaining uncertainty

The revised script was syntax checked and tested separately for new run initialisation, recording, reading, retaining a serious warning through routine HR updates, resetting mitigation evidence after a new serious incident, and rejecting a wrong or stale token. An earlier script implementation **lost a serious warning from its compact summary after repeated routine HR updates**; this was reproduced and corrected before simulation testing. The manifest and two Skills were also shortened to limit repeated input-token cost. V6 has one completed local test; V6.1 is not yet tested. Validate all Skills, manifest and fallback in the official local runner; complete independent runs; compare survival and full quantitative score alongside risk, promotions and tokens. Never claim that a new version outperforms its predecessor on the strength of an isolated run.

Keep previous branches intact. Ensure the submitted README and design materials align before final submission, and replace the existing placeholder video with the team's authentic English presentation.
