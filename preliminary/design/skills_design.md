# Skills Design (Preliminary)

## Task understanding
The agent plays a new engineer in a product R&D organisation for 48 simulated months. Each month brings up to three story events with choices. At each quarter end the agent spends 3 Energy on energy actions and picks one main action or none. Every 6 months there is a performance review with a bonus and a promotion window. The goal is to reach month 48 with the highest final score, which depends on career level, wealth, health and dignity, skill, risk control and workplace network.

The handbook lists several ways a run can end early: health giving out, dignity staying empty for months, accumulated risk turning into serious organisational consequences, repeated weak performance, isolation, running out of money, and skill falling behind the role. Promotion thresholds, performance formulas and hidden risk rules are not published, so the agent must infer progress from stats, logs, warnings and review outcomes.

## Planned Skills
1. **career-strategy** decides quarterly energy actions and the main action. It is responsible for long-term balance across the 48 months: protecting health and dignity, growing skill, network and output for reviews and promotion, and spending energy on defusing legacy risk when feedback suggests risk is building.
2. **event-decisions** decides each monthly story event choice. It weighs the immediate stat effects suggested by the event text against the current state, recent warnings and the expectations of the current level.

The two Skills share one priority order: survival first, then correcting the weakest dimension, then balanced growth toward promotion.

## Information used
- `observe`: current stats, level, month, event text and choices.
- `check_latest_logs`: recent outcomes, warnings, review grades and promotion results.
- `show_employee_handbook`: public rules, read once at the start of the run.
- Short notes written with `take_action`, which carry trends and lessons between turns.

## Main risks
- Early failure from Health or Dignity falling too low, or Network or Wealth staying low.
- Over-investing in one stat while others decline.
- Hidden risk building up unseen until a blow-up.
- Weak reviews from under-investing in Output and visibility.
- Overfitting to the development dataset instead of reasoning generally.
- Token cost from re-reading the handbook or logs too often.
