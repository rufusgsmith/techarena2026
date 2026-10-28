# Career Survival Agent — fins house (v3 development build)

This solution uses **one** JiuwenSwarm 0.2.4b3 agent and the organiser-designated competition model to play the 48-month simulation using only the five official MCP tools. It is a development revision; **v3 has not yet been tested in a complete model-driven run**.

## Three coordinating Skills

- `skills/career-survival-core/SKILL.md` — controls the game loop, remembers specific performance feedback alongside safety warnings and keeps model output economical.
- `skills/event-decision/SKILL.md` — makes monthly decisions that protect professional integrity while supporting concrete delivery, manageable responsibility and relationships.
- `skills/quarterly-planning/SKILL.md` — allocates Energy, adapts to observed results and selects a separate main career action aligned with manager feedback.

These are Skills for one agent, not additional agents. No scripts or extra reference files are included: the official MCP tools and public handbook provide the necessary interface and rules. The Skills contain no event-answer tables, guessed hidden thresholds or instructions to inspect simulator internals.

## Why v3 exists

A locally interrupted v2 development run reached the beginning of month 13. The agent survived and gained a promotion but received two C reviews. It repeatedly selected the same quarterly main action despite feedback asking for clearer results, and sometimes repeated Energy actions without an immediate visible benefit. The third version keeps the good survival and integrity checks while making performance concerns persistent, strengthening learning from observed outcomes and discouraging repetitive narrative output. This is a **design hypothesis**, not a demonstrated v3 performance gain.

## Documentation and submission

- `design/skills_design.md` — responsibilities, allowed interfaces and adaptation strategy.
- `design/decision_report.md` — documented v2 development evidence, v3 modifications, trade-offs and validation plan.

A real English `presentation.mp4` covering all five required competition topics must be included in the final ZIP, along with the required manifest, README, design documents and Skills. Replace any empty video placeholder with the team's real recording. Validate the assembled final solution with the official runner before submission.
