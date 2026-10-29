# V5 Skills design — fins house

## Objective and constraints
A single JiuwenSwarm 0.2.4b3 agent navigates 48 months using only `new_game`, `observe`, `take_action`, `check_latest_logs`, and `show_employee_handbook`. The central design objective is to **avoid catastrophic employment or trust failure** while continuing sustainable performance and promotions. A completed run matters more than spectacular short-lived progress; however, repeated weak performance and financial decline can also cause early termination.

Published information includes visible stats, 3 Energy per quarter, available actions and their general effects, six-month reviews, possible failure directions and the fact that promotion depends on sustained capability, contribution and relationships. The exact internal risk and promotion thresholds remain unpublished. This design never claims to know them.

## Three Skills, one coherent decision loop
1. **Career Survival Core:** starts and operates the game; remembers unresolved material trust concerns, financial/capacity constraints, tangible delivery and the latest manager objective. It distinguishes a risk-related note from the official hidden-risk state: the agent maintains only a compact, qualitative *concern record* using information actually observed.
2. **Event Decision:** compares all currently offered story options, filters avoidable harm, considers affordability and commitments, and seeks constructive, deliverable career opportunities. Importantly, event choices can create or address concerns that remain relevant in later quarters.
3. **Quarterly Planning:** executes the same crisis-evaluation procedure **before the first Energy expenditure** and revisits it when observations materially change. It compares active serious exposure, developing exposure and credible quiet conditions; reserves 2 Energy for Defuse when strongly warranted; then spends remaining Energy and picks a separate main action addressing the career bottleneck.

The manifest explicitly requests startup loading of all three Skills and the quarterly risk check. This mitigates an observed earlier failure where a quarterly Skill did not load correctly. Each Skill supplies complementary criteria, not competing schedules.

## Qualitative risk evaluator
- **Evidence:** current official observations, HR messages, setbacks, incident consequences, existing obligations, visible Health/Dignity, real corrective follow-through, and the previous review. No external data or simulator internals.
- **ACTIVE:** serious credible organisational warnings, major setbacks, unresolved harmful conduct or continuing serious consequences. Normally choose the offered 2-Energy Defuse **first**, and avoid optional high-intensity work until credible stabilisation.
- **DEVELOPING:** early/repeated concern, workload escalation or unresolved prior warnings. Prefer timely prevention where worthwhile, without waiting for catastrophe; compare against urgent health and financial needs.
- **QUIET / STABILISED:** no material active concern and convincing follow-through; invest more Energy in sustainable learning, networking or useful reporting, without automatic Defuse.

This is a repeatable decision rubric, **not** a numerical hidden-risk estimator. HR reassurance, high Health or an isolated Defuse selection do not automatically erase existing concerns; nor should the agent maintain a fictitious crisis after persuasive resolution. It must reassess evidence rather than force fixed quotas.

**Decision trade-off:** Prevention has high expected strategic value because a second trust crisis ended several observed runs. This does not establish a specific mathematical return on Defuse or its unpublished exact effect. The evaluator must not interpret risk so broadly that it continuously neglects career progress. The separate main action is used to build real Output, Skill and Network when practical, even when risk mitigation consumes Energy.

## Why no runtime script
The submission format allows optional `script/` resources, but the published simulation interface restricts game interaction to five official MCP tools and does not establish that Skills may execute arbitrary Python during evaluation. A script that cannot reliably execute cannot enforce decisions. This V5 candidate therefore implements crisis evaluation directly as an actionable Skill procedure with no executable files or unverified dependencies. Team-owned log analysis scripts may be used **offline** for development and must never access engine internals or manipulate run artifacts.

## Reliability and token design
The agent loads all Skills once, observes after actions, checks cost against remaining Energy, makes no unsupported tool calls and uses one brief reason per action. It avoids repeatedly printing menus, explaining every choice and expanding a full run transcript during play. This targets unnecessary output but cannot guarantee lower input-context consumption. It completes the run unless the official simulation ends, rather than stopping at an arbitrary month.

All specific event and outcome observations are confined to development reports, not hard-coded as runtime answer tables. No team-mode agents, hidden-state access, external services, fixed event replies or unverified thresholds are introduced.
