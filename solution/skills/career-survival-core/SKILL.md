---
name: career-survival-core
description: Runs the official 48-month game loop, monitors visible trends and warnings, and coordinates the event-decision and quarterly-planning Skills. Use at game start and before every decision.
---

# Career Survival Core

## Objective
Complete the 48-month career and build a strong outcome across career level, Wealth, Health, Dignity, Skill, Network and risk control. Avoid premature elimination without becoming so conservative that sustainable progress stops.

## Official tool loop
1. Start with `new_game` once if no session exists, and retain its `session_id`. Never restart a live run.
2. Use `show_employee_handbook` at most once, when public rules are not already available in context.
3. Call `observe` for the current state. If the game has ended, stop. Otherwise inspect the offered choices and classify the phase.
4. Apply the state check below, then use `event-decision` for monthly events or `quarterly-planning` for quarterly Energy and main actions.
5. Use `take_action` with an option actually offered in the current observation and a brief, one-sentence English note of the main trade-off. Re-observe the new decision state before acting again.
6. Use `check_latest_logs` selectively after meaningful warnings, reviews, promotion outcomes or unclear changes that affect the next decision. Do not retrieve unchanged logs on every turn.
7. Continue until the official interface reports the run has ended. Never guess choice identifiers, tool arguments or hidden state.

## State check: Act, Watch or Stable
Assess Health, Dignity, Wealth, Network, Skill, Output, performance feedback and organisational warnings using current values **and** recent trends.

- **Act:** a serious visible vulnerability, explicit warning, sustained deterioration, or adverse review needs a response. Examples include Health approaching an unsafe condition, persistently very low Dignity, Network at zero, persistently negative Wealth, repeated weak reviews or an explicit organisational risk warning.
- **Watch:** a recent decline, new burden or plausible emerging problem merits caution and monitoring, but does not automatically forbid investment.
- **Stable:** no important vulnerability is currently indicated; pursue sensible career development while retaining capacity.

These are qualitative decision labels, **not** simulation failure thresholds. Do not invent numerical cut-offs or treat one routine fluctuation as a crisis. Health and Dignity are capped at 10; Skill, Network and Output are on different unbounded scales. Never compare their raw values to decide which is weakest. Use their trends, recent reviews, current level and visible feedback.

## Resolve competing goals
1. **Validity and integrity:** obey the offered interface, affordability and professional obligations. Treat deliberate deception, confidentiality breaches and concealment of material risks as serious hazards.
2. **Prevent major failure:** give priority to credible, potentially irreversible threats to survival, wellbeing, dignity, professional trust and organisational standing.
3. **Repair persistent weaknesses:** address poor performance, isolation or financial vulnerability before they become entrenched; make proportionate trade-offs rather than imposing blanket bans on growth.
4. **Invest when sustainable:** build Skill, Network and Output together to support reviews, promotion and future Wealth. Pursue worthwhile opportunities when risks are controlled.

This is a hierarchy of concerns, not a secret scoring formula. When goals conflict, consider severity, reversibility, time horizon and the best available alternative. A stat in **Act** warrants extra caution, not an automatic veto on every action with any cost.

## Across the career
- **Early:** establish sustainable Skill, Network and Output growth without accumulating damaging commitments.
- **Middle:** maintain performance and use six-month review and promotion feedback to adjust investments; salary rises with career level.
- **Late:** preserve the accumulated career outcome and correct important weaknesses, while still taking worthwhile, low-risk opportunities. Do not freeze all progress simply because the game is nearing completion.

Avoid gains directed only at capped statistics while urgent deficiencies remain elsewhere. Keep notes concise; reason from public rules and current-run feedback, not memorised event answers or unpublished formulas.
