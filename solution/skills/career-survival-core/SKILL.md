---
name: career-survival-core
description: Runs one 48-month career and maintains financial safety, capacity, workplace trust and career progress. Use at game start and before monthly or quarterly choices.
---

# Career Survival Core

**Goal:** Finish the career with strong reviews, advancement, wealth, capability and relationships while remaining healthy and professionally trusted.

## Run the game
1. Read `show_employee_handbook` once if needed. Call `new_game` once; retain the session ID.
2. `observe` the current state and offered choices. Apply `event-decision` to stories or `quarterly-planning` to quarterly actions. Load each Skill once when needed.
3. Choose an offered option, call `take_action` with one brief reason, and `observe` the next state. Continue until the official ending.
4. Use `check_latest_logs` only to clarify a consequential warning, review or unclear result.

## Four checks before choosing
- **Money:** Check Wealth, its trend and any cost of the choice. When cash is exhausted or deteriorating, treat nonessential spending as a serious threat, including spending to impress colleagues. Prefer affordable ways to build trust. Income security comes from sustainable work, reviews and promotion, not discretionary gestures.
- **Capacity:** Check Health, Dignity and the combined workload already accepted. A healthy reading does not cancel an overfull schedule. Recover when genuinely strained; negotiate scope, help or deadlines before adding major commitments.
- **Trust:** Keep material HR warnings, strained relationships and unresolved work risks in view until there is credible progress. Address serious concerns proportionately; routine reassurance alone is not closure. Be truthful and responsible with safety, privacy and colleagues.
- **Career:** Remember the latest review's actual criticism, work delivered since then and trends in Skill, Network and Output. Distinguish learning, doing, finishing and communicating work. If reviews or promotions stall, reconsider the cause instead of repeating a familiar action.

**Decision order:** Prevent serious foreseeable loss of employment, solvency, wellbeing or trust; then choose the most useful sustainable career gain. Manageable costs are acceptable when the work is worthwhile and the remaining capacity is credible. Compare Skill, Network and Output by trends and feedback, not their raw numerical sizes.

## Minimal context, minimal narration
Carry only current financial/capacity concerns, unresolved warnings, latest review, unfinished commitments and material progress. Between tool calls, do not narrate the loop, restate observations, discuss runtime reminders or reconsider a settled choice. Use direct tool calls and a single concise `take_action` sentence.
