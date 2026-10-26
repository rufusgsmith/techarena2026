# Career Survival Agent — fins house

This submission is a single-agent JiuwenSwarm 0.2.4b3 solution to Huawei TechArena UK's Career Survival Agent challenge. It aims to finish the 48-month game while balancing career progression, financial resilience, Health, Dignity, professional capability, relationships and organisational risk.

## Skills

- **career-strategy** (`skills/career-strategy/SKILL.md`): manages the quarterly Energy budget, selects one main career action, and adapts the plan using performance reviews and visible trends.
- **event-decisions** (`skills/event-decisions/SKILL.md`): evaluates the options in each workplace story event, prioritising survival and integrity alongside sustainable long-term career growth.

The two Skills guide one agent; they are not separate agents. The official participation runner supplies the model connection and the five permitted game tools. No custom executable scripts or private game data are required by this design.

## Design and evaluation

- `design/skills_design.md` describes the Skill architecture and how decisions are made.
- `design/decision_report.md` describes the decision process, its limitations, and the approach to validation.
- `presentation.mp4` must be replaced with the team's real English presentation before final submission. An empty placeholder is not a valid final video.

Development and evaluation must use the official public game interfaces. Manual gameplay is exploratory feedback, not evidence of agent performance. The Skills do not contain event-to-answer mappings or unpublished rules.

The final package is a ZIP with exactly one top-level `solution/` directory, including all required documents and the real video.
