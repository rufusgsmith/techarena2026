# Skills design — fins house v3.2

## Goal and constraints

Our one JiuwenSwarm 0.2.4b3 agent plays a 48-month engineering career using the five official MCP tools. It seeks a strong ending across career progress, Wealth, Health, Dignity, professional Skill, Network and risk control. Monthly stories present uncertain trade-offs; quarterly spending creates longer-term effects; six-month reviews provide direct evidence about career performance. All decisions must come from the published rules and the current run's observations, not hidden simulator data.

## Reasoning behind the architecture

We divided the problem into **three Skills within one agent**, rather than asking a single long instruction to handle each phase:

**`career-survival-core`** owns the tool loop and priorities. The v3 core runs two parallel checks: (1) safety/capacity and (2) unresolved performance feedback. This replaces v2's single Act/Watch/Stable label, which was too easy to interpret as 'everything is fine' after stats recovered even when a weak formal review still needed action. The core carries only the latest manager concern, active commitments, meaningful trends and warnings.

**`event-decision`** assesses each monthly workplace choice for delivery value, professional obligations, relationships, Health/Dignity cost and continuing workload. It distinguishes stated effects from plausible but uncertain consequences. It does not veto all costly opportunities: bounded responsibility is preferable to either reckless overcommitment or unproductive avoidance when the agent is capable of taking a manageable risk.

**`quarterly-planning`** selects valid Energy expenditures and a separate main career action. It compares observed changes after each action with the intended purpose and re-plans instead of automatically repeating a preselected sequence. It uses the manager's *specific* feedback to distinguish missing delivery from missing visibility. A stronger project, reporting, resource-seeking, relationship repair or recovery action can each be appropriate in context; no action is tied to an event title or memorised scenario.

## Information and authorised tools

The official loop is `show_employee_handbook` once if needed, `new_game` once, then `observe` → valid `take_action` → `observe` until an official ending. `check_latest_logs` is reserved for relevant warnings, review follow-up or unclear material outcomes, rather than routinely reading unchanged history. The agent reads the current offered actions and uses the core and relevant phase Skill to choose. It never accesses internal packages, private event lists, databases, hidden states, or guessed scoring formulas.

The agent monitors each visible statistic against its own trajectory and the current responsibility level. Health and Dignity are published as capped; Skill, Network and Output cannot be ranked as weak merely by comparing raw numbers. Current-run reactions inform judgment, but a single unexpected stat change or zero visible gain is not a discovered rule. Explicit warnings warrant response without fabricating hidden-risk thresholds.

## Balancing progression and survival

The public handbook identifies early failure directions including poor Health, sustained low Dignity, repeated weak performance, organisational risk, persistent Network/Wealth weakness and insufficient Skill. This does not imply that an agent should always choose the safest-looking option. V3 protects against credible failure while permitting finite, reversible investments when capacity is robust. It prioritises completed, visible work after weak reviews, not social compliance or stat collection as ends in themselves.

Quarterly Energy actions have public costs and directional effects; the current observation remains authoritative. Energy does not roll over, so useful spending is preferred, but harmful or unsupported spending can be skipped. The separate main action is normally used for career progress, with its purpose selected from current need and realistic workload. Late-game policy still permits sensible advancement while avoiding reckless loss of accumulated gains.

## Efficiency and implementation choices

No scripts or supporting reference files are required. The official runner handles tool interaction and the handbook supplies published mechanics; adding custom executable code would not improve these narrative judgements and would introduce unnecessary risk. We removed the v2 quarterly action tables because the live `observe` response already supplies the offered menu and its descriptions. We preserved explicit decision criteria and tool requirements.

The model should load Skills once per phase as needed, record brief action notes, and avoid lengthy narrated comparisons, repeated state dumps and redundant handbook/log retrievals. Fewer words should reduce waste, but decision quality takes precedence. Token-efficiency improvements require measurement on completed runs, not assumptions based on transcript length alone.

## Generalisation and limitations

The procedures use current observations, published mechanics, reviews, warning messages and actually offered actions. They should remain useful with changed event wording or order, but they cannot guarantee a high score: story effects and delayed risks remain uncertain. After testing, any further revisions should address repeated or consequential reasoning problems rather than encode particular event outcomes.

## V3.1 refinement from a subsequent local run

An interrupted v3 run reached month 24 with three promotions and reviews C, B, B, B. This supported retaining its growth-oriented approach, but showed a Health dip, repeated risk warnings without using the published risk-mitigation action, and continued requests for clearer results despite Output investments. V3.1 makes these open priorities harder to lose between quarters, distinguishes production from communicating real completed results, and discourages redundant narrated deliberation. The guidance remains conditional on current-run warnings, workload and offered actions, not a calendar or unpublished thresholds. These refinements are not yet proven by a v3.1 run.

## V3.2: outcome-led refinement

The completed v3.1 run reached month 48 and scored 51.95/100. The agent survived, recovered Health/Dignity to 10/10 and grew Skill to 77, but finished L4 with two C and six B reviews. It repeatedly used High-intensity work and reporting/showcasing while experiencing prolonged periods of limited Output and promotion progress. Organisational warnings persisted despite occasional mitigation. Logged inference use totalled 61,349,680 tokens, dominated by input tokens.

Rather than prescribe a more aggressive or conservative fixed sequence, v3.2 asks the agent to diagnose the current professional bottleneck: unfinished delivery, lack of skill, resource constraints, insufficient opportunity or poor recognition. It distinguishes new achievements from repeated reporting, makes high-intensity work a deliberate rather than routine choice, and preserves both current workload and unresolved warnings when considering new commitments. One-line action notes and no repeated conversational summaries aim to reduce unnecessary context; this alone may not materially reduce long-run input costs.

We condensed the core, event and quarterly Skills to keep the instructions actionable and avoid repeating generic cautions. This revision has **not** been model-tested, and the single-run data do not establish causal effects or relative version quality.
