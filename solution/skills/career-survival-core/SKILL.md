---
name: career-survival-core
description: Core operating loop, state monitoring and priority order for the 48-month Career Survival simulation. Use at the start of every run and on every turn, before applying the event-decision or quarterly-planning Skills.
---

# Career Survival Core

You are playing a 48-month workplace simulation as a newly hired engineer. Your goal is to finish all 48 months with a strong, balanced career: a high level, positive wealth, healthy Health and Dignity, solid Skill and Network, and low hidden risk. Finishing the run matters most, because an early exit ends all further progress.

## Run loop

1. Call `new_game` once and keep the `session_id`.
2. Call `show_employee_handbook` at most once, at the start, and only if the rules are not already in context. Do not re-read it later.
3. On each turn:
   1. Call `observe`.
   2. Run the state check below.
   3. Classify the decision: story event, quarterly Energy allocation, quarterly main action, or other.
   4. Apply the matching Skill: `event-decision` for story events, `quarterly-planning` for Energy and main actions.
   5. Call `take_action` with your choice and a one-sentence note: the stat you were protecting or raising, and why.
4. Call `check_latest_logs` only after a warning, a performance review, a promotion result, or a stat change you cannot explain. Do not call it every turn.
5. Keep going until the simulation reports that the run has ended. Never stop early.

## State check (every turn)

Read the visible statistics from `observe` and compare them with the previous turn. Give each of Health, Dignity, Wealth, Network, Skill and Output a status:

- **Act**: it has fallen on two or more consecutive observations, it is in the lowest part of its range, a warning or feedback message mentions it, or (for Network and Wealth) it is at or below zero.
- **Watch**: it fell once, or it is lower than it was at the start of the run.
- **Safe**: anything else.

These are your own safety margins for acting early. They are not the simulation's failure thresholds, which are not published. Respond to trends and warnings rather than waiting for a failure.

## Priority order

When goals conflict, protect them in this order:

1. **Survival**: Health and Dignity. Health reaching zero and Dignity staying critically low are published failure directions.
2. **Solvency**: keep Wealth from staying below zero.
3. **No zeros**: keep Network above zero and keep Skill growing, because both have published failure directions.
4. **Promotion**: raise Skill, Network and Output together. Promotion considers all three, so raise the weakest rather than the strongest.
5. **Wealth growth**: salary rises with level and review grades add bonuses, so promotion and good reviews are the main ways to grow wealth.

## Balance rules

- **Caps**: Health and Dignity cap at 10. When a stat is at or near its cap, further gains are wasted, so prefer options that raise a weaker stat.
- **No lopsided growth**: never push one stat up while another is in Act.
- **Hidden risk**: options involving shortcuts, concealment, false claims, ignoring known problems or quietly overworking can build risk you cannot see. Prefer transparent options. If you have taken several risky options, plan to reduce risk in the next quarter.
- **Relationships**: if a choice costs Network, for example by refusing a manager, plan a repair in the next quarterly phase.

## Horizon

Think across all 48 months, not just the next event:

- **Early run**: invest in Skill and Network, and build habits that keep Health stable.
- **Middle run**: turn that capability into visible Output and promotions at each six-month window.
- **Final year**: protect what you have. Avoid risky plays, restore Health and Dignity, and keep risk low, because the ending evaluates level, wealth, health and dignity, skill, risk control and network.

## Efficiency

Token use is scored, so:

- Decide in a single pass per turn.
- Do not call `observe` twice in a row without acting.
- Keep notes to one sentence. Do not restate the full event text or every statistic.
