# Career Survival Agent - fins house

This proposed submission uses one JiuwenSwarm 0.2.4b3 agent and the designated competition model to play Huawei TechArena UK's 48-month Career Survival Agent simulation through the five official MCP tools.

## Three coordinating Skills

- `skills/career-survival-core/SKILL.md`: controls the game loop, monitors risks and current trends, and routes decisions to the appropriate phase-specific Skill.
- `skills/event-decision/SKILL.md`: compares monthly workplace options using public information, credible risks, professional integrity and sustainable career growth.
- `skills/quarterly-planning/SKILL.md`: chooses Energy actions and the separate main career action, adapting to resource needs and six-month review feedback.

These are three Skills for **one** agent, not three agents. The design avoids event-to-answer mappings, private simulator information and unpublished failure or promotion thresholds. No custom scripts or reference files are needed because the official interface already provides state, actions, logs and a handbook.

## Documentation

- `design/skills_design.md` describes Skill responsibilities and coordination.
- `design/decision_report.md` explains the decision approach, development limits and evaluation method.
- A real English `presentation.mp4` covering the five required topics must be present in the **final** submission ZIP. No video is included in this review-only proposal.

Manual exploration illustrates general risks but is not evidence of the AI agent's performance. Any claims about model-driven tests should be added only after verifying the actual logs.
