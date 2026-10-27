# Skills design

## Design problem and objective

The task is a 48-month engineering career simulation with monthly narrative events, quarterly resource allocation and six-month performance reviews. We aim for strong career progress and financial outcomes while avoiding premature termination from deteriorating wellbeing, relationships, performance, solvency or organisational risks.

We use the organiser-designated model with a single JiuwenSwarm 0.2.4b3 agent and only the five public MCP tools. The Skills supply reusable instructions, not a second simulator, a multi-agent workflow or access to private game information.

## Why three Skills

**career-survival-core** supplies the common operating loop: create or retain one session, inspect the live state, triage warnings and trends, apply priorities, choose the appropriate specialised Skill and maintain concise tool notes. Its Act / Watch / Stable labels are qualitative planning aids, not assertions about hidden failure thresholds.

**event-decision** handles monthly workplace story choices. It distinguishes explicit statements from uncertain consequences, compares immediate and delayed impacts, protects professional integrity and supports sustainable development when risk is controlled. It does not associate event identifiers with fixed responses.

**quarterly-planning** handles the published three-Energy budget and the separate main career action. It coordinates recovery and investment, avoids unaffordable or needlessly harmful spending, and uses review and promotion feedback to adjust priorities. It does not compare Skill, Network and Output by raw value because their scales differ.

The core Skill establishes shared principles without making both specialised Skills repeat a long strategy. Each specialised Skill makes decisions only in its assigned phase. The manifest points the single agent to all three.

## Information and tool flow

The agent uses `new_game`, `observe`, `take_action`, `check_latest_logs` and `show_employee_handbook` through the official MCP interface. It starts one session, reads the current observation, identifies the offered phase and applies the relevant Skill. After selecting a valid choice it records a short note, then observes the next state. It consults recent official logs selectively when warnings or review feedback make them useful.

All estimated outcomes of narrative choices are treated as uncertain unless explicitly stated. The agent may adapt to feedback from its own current run but does not claim knowledge of internal scoring formulas, event probabilities or hidden counters.

## Reasoning priorities

The shared principles are: obey the interface and professional obligations; prevent credible major losses; repair persistent weaknesses; and pursue long-term Skill, Network, Output, promotion and Wealth growth when sustainable. These priorities are not absolute rules forbidding any sacrifice in a weak dimension. The agent weighs severity, reversibility, alternatives and future obligations.

Quarterly planning uses the published action effects, including known Health and Dignity costs of high-intensity work and the Health cost of learning. It spends Energy for a useful purpose rather than automatically exhausting the budget. It normally selects a beneficial main action independently of Energy.

## Scripts, references and robustness

We use no custom scripts or reference files. The official runner already supplies tool connectivity, structured choices and the public handbook; our main task is contextual judgement rather than numerical computation. Avoiding extra code reduces unnecessary complexity and risks of unsupported access.

The Skills aim to generalise across changed wording, ordering and settings because they act on current observations, visible trends and published rules instead of hard-coded event answers or guessed thresholds. They cannot guarantee optimal actions: story effects and delayed outcomes can remain uncertain. Their value lies in making the model's decisions more consistent and auditable without removing needed flexibility.
