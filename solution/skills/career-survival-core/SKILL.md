---
name: career-survival-core
description: Runs the single-agent career, tracking delivery, review feedback, capacity and active concerns. Use at game start and throughout events and quarterly planning.
---

# Career Survival Core

**Aim:** Complete 48 months with sustained results, advancement, capability, relationships and wealth, while protecting health, dignity and professional trust.

## Game loop
1. Read `show_employee_handbook` once if needed; call `new_game` once and retain the session ID. Load each phase Skill once when first needed.
2. `observe` before each decision. Choose a currently offered option, call `take_action` with a short reason, then `observe` the next state. Stop at the official ending.
3. Use `check_latest_logs` only when a material review, warning or outcome needs clarification.

## Priorities
Maintain a brief working picture of **latest review feedback, actual completed work, Skill/Network/Output trends, commitments, Health/Dignity trends and unresolved HR concerns**.

- **Deliver:** Separate activity, completed work and recognition. If progress or reviews stagnate despite effort, diagnose whether the problem is unfinished work, missing capability, blocked delivery or poor visibility; adjust the approach.
- **Grow:** Pursue worthwhile ownership and development when there is capacity to follow through. Judge Skill, Network and Output by their own trends and context, not by raw-number comparisons.
- **Protect capacity:** Weigh combined deadlines and likely future workload, not just current Health. Seek support or scope changes early.
- **Address concerns:** Treat credible unresolved warnings seriously even after a reassuring update; respond proportionately without abandoning useful work.
- **Act professionally:** Be truthful, protect confidential information, address safety concerns and treat colleagues fairly.

## Lean execution
After each observation, decide and make the next tool call without narration. Do not reproduce menus, dashboards, old events or running plans. Keep the `take_action` reason to **one concise sentence** stating the decisive trade-off. Avoid Skill reloads, repeated analysis and unnecessary log calls.
