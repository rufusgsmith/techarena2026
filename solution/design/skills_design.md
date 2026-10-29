# Skills Design — fins house | V5.7 Generalisation Candidate

## Purpose

We built a single JiuwenSwarm agent for the official career-survival challenge. It uses three complementary, small text Skills and the official game MCP interface. The objective is a **strong, reliable evaluation across unseen scenarios**, not the highest score from a single development run. Our submission prioritises durable career progress, survival, financial stability and organisational trust, adapting to live official feedback.

The competition's hidden evaluation may use different events and scenarios from the local development set. Accordingly, the runtime policy contains **no predetermined event answers, promotion levels, numeric stat cutoffs, assumed review dates, unseen risk formulas or development-path-dependent plans**. The live handbook and currently offered actions take priority.

## Architecture and responsibilities

The manifest instructs the agent to load these Skills before starting, consult the handbook and use only authorised game tools.

| Skill | Role | What it does *not* do |
| --- | --- | --- |
| `career-survival-core` | Maintains a tiny picture of career progression, survival margin, review feedback and unresolved trust concerns. | Does not prescribe development-run thresholds, levels or fixed outcomes. |
| `event-decision` | Evaluates unfamiliar story choices, preventing severe harm while favouring bounded, constructive growth. | Does not memorise event titles, story branches or private outcomes. |
| `quarterly-planning` | Allocates current resources using observed marginal returns, credible organisational risk and upcoming advancement opportunities. | Does not assume a fixed action menu, spend order, or review calendar. |

The phase separation avoids scattering a lengthy decision tree across every turn. Each Skill adds a distinct responsibility instead of duplicating all the rules.

## Decision policy

1. **Read current authoritative state.** The official handbook defines game rules. The current observation defines offered choices, available resources, recent feedback and constraints; game data wins over any local-development assumption.
2. **Avoid elimination and irreversible harm.** A temporary sacrifice in output or networking is appropriate when current Health, Dignity, finances or professional integrity are endangered. Capacity should include resilience to consecutive events before the next possible recovery.
3. **Pursue compounding advancement.** Promotions affect future earnings and opportunities; readiness must be built early enough for the next meaningful review. Prioritise actual delivery, capabilities and relationships rather than performative visibility or endless resource maintenance.
4. **Control accumulated organisational risk.** HR warnings, unresolved incidents and follow-through matter even when hidden risk totals are not shown. Prevention is valuable, but weak performance alone does not justify spending every quarter on trust repair.
5. **Use the actual action menu efficiently.** Compare realised marginal progress, opportunity cost and remaining resources. If the game offers both planning Energy and a distinct career action, combine justified protection with productive main actions where safe. Avoid repeating capped or demonstrably ineffective visible-stat actions.
6. **Respect the end of the horizon.** Once promotion opportunities are exhausted, the marginal value of directly scored final status, resilience and risk mitigation can exceed short-term Output.

These are **adaptable priorities**, not a fixed ranking of action names. The agent chooses from the live game options and responds to changed circumstances.

## Compact state and risk assessment

The agent keeps only five lightweight concepts in ordinary context: (a) immediate safety/cash buffer, (b) active advancement bottleneck, (c) manager/review objective, (d) whether recent investment realised a gain, and (e) unresolved organisational concern and any credible repair. It does not create external files, maintain a fabricated numerical risk estimator, or print this record each turn.

A serious or recurring HR warning is evidence for considering the game's risk-reduction options; it does not establish the hidden total or guarantee imminent elimination. Successful mitigation may reduce exposure, but a single reassuring comment is not evidence that earlier harm disappeared. Conversely, the agent should return to productive work once conditions are credibly stable.

## Tool and token discipline

Game interaction is limited to `new_game`, `observe`, `take_action`, `check_latest_logs` and `show_employee_handbook`. The agent loads each Skill and the handbook once where supported, performs one currently valid choice, and observes the resulting state before the next decision. It uses `check_latest_logs` only for a consequential uncertainty. It avoids speculative inspection of simulator files, code, hidden state or private evaluation content.

The agent is instructed to avoid interim narration, repeated explanations, verbose tool reasons, unused task-list tools and duplicate context summaries. This is intended to limit output and repeated context growth; **it cannot guarantee a specific token count**. The compact Skills are descriptive instructions, not executable scripts with unverified runtime dependencies.

## Generalisation and testing

Local tests are **development evidence**, not estimates of an official hidden score. Our prior runs demonstrated three distinct failure modes: premature Health exhaustion, cumulative organisational/trust collapse, and safe but slow advancement. A very short, minimally instructed candidate also showed the first failure can occur even when each event choice appears superficially reasonable. A more aggressive candidate achieved excellent visible stats but poor end-of-run risk control.

These observations justify the policy's *generic safeguards*, but not importing exact story answers, level-specific caps, fixed Defuse schedules or threshold guesses into runtime.

We evaluate candidate changes using completed-run scores, completion rate, promotion timing, hidden-risk contribution, career and resilience stats, and total tokens. When possible, independent repeated runs should be preferred to a single high score. Details and limits of the available development evidence are recorded in `decision_report.md`.

## Submission integrity

The Skills and manifest are ordinary text files. The accompanying design report describes only official observations and legitimate local testing. No engine source, hidden evaluation scenarios, reverse-engineered game internals, private event mappings, or unauthorised services are used. The team's presentation and packaging must be checked separately before official submission.
