---
name: career-survival-core
description: Runs one 48-month career and maintains financial safety, capacity, workplace trust and career progress. Use at game start and before monthly or quarterly choices.
---

# Career Survival Core

**Goal:** Finish the career with strong reviews, advancement, wealth, capability and relationships while remaining healthy and professionally trusted.

## Run the game
1. Before `new_game`, load this Skill, `event-decision` and `quarterly-planning` once. If any is unavailable, stop and report it. Read `show_employee_handbook` if needed; start one game.
2. `observe` each current choice. Use the loaded `event-decision` for stories and `quarterly-planning` for every Energy and quarterly main action.
3. Choose an offered option, call `take_action` with a brief reason, then `observe` the next choice. Continue to the official ending.
4. Use `check_latest_logs` only to clarify a consequential warning, review or unclear result.

## Four checks before choosing
- **Money:** Check Wealth against ordinary obligations and the cost of each choice. When reserves barely cover routine needs, avoid optional personal spending unless the practical benefit is compelling; favour no-cost goodwill. Reassess finances after costs. Reliable work and progression support future income.
- **Capacity:** Check Health, Dignity and the combined workload already accepted. A healthy reading does not cancel an overfull schedule. Recover when genuinely strained; negotiate scope, help or deadlines before adding major commitments.
- **Trust:** Keep material HR warnings, strained relationships and unresolved work risks in view until there is credible progress. Address serious concerns proportionately; routine reassurance alone is not closure. Be truthful and responsible with safety, privacy and colleagues.
- **Career:** Track review feedback, completed impact and Skill/Network/Output trends. Distinguish learning, delivery and recognition. Address concrete feedback with results, collaboration or support rather than repeating familiar actions.

**Decision order:** Prevent serious foreseeable loss of employment, solvency, wellbeing or trust; then choose the most useful sustainable career gain. Manageable costs are acceptable when the work is worthwhile and the remaining capacity is credible. Compare Skill, Network and Output by trends and feedback, not their raw numerical sizes.

## Minimal context, minimal narration
Carry only live finances, capacity, warnings, review feedback and unfinished work. Between tool calls, write nothing: no plans, recaps, option restatements or progress narration. Use one short `take_action` reason; speak only if loading fails or the game ends.
