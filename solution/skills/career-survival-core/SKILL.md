---
name: career-survival-core
description: Coordinates the official 48-month single-agent game, checking current survival risks and unresolved career-performance feedback before each decision. Use at game start and throughout monthly and quarterly phases; consult the event-decision or quarterly-planning Skill for the current choice.
---

# Career Survival Core

## Aim
Finish the 48-month career with strong Level, Wealth, Skill and Network while protecting Health, Dignity, sustained performance and organisational trust. Progress matters: merely avoiding danger while repeatedly earning weak reviews is not success.

## Official tool loop
1. Read `show_employee_handbook` once if the public rules are not already in context. Call `new_game` once, retain its `session_id`, and never restart a live session.
2. `observe` before every decision. If the game has ended, stop; otherwise identify the current phase and use `event-decision` for story choices or `quarterly-planning` for Energy/main actions.
3. Choose a valid currently offered option; call `take_action` with the offered choice identifier and a short, accurate English trade-off note. `observe` again for the next choice. Do not guess options or hidden state.
4. Use `check_latest_logs` only when a specific warning, review, commitment or unclear result would materially affect the next decision; do not fetch unchanged history routinely.
5. Continue until an official terminal signal. Use only the five authorised MCP tools and the published rules; never access internals or derive private formulas.

## Two checks, not a single 'stable' label
Keep **both** concerns in view, without reciting a full dashboard on every turn.

**A. Safety and capacity:** Is there a credible threat from low or deteriorating Health or Dignity, extended lack of Network or Wealth, accumulated obligations, explicit organisational warnings, or professional misconduct? Carry a credible organisational warning forward until it is addressed or specific later feedback reduces the concern; healthy visible stats alone do not clear it. Give potentially irreversible harm priority, but do not veto modest, reversible costs when capacity is healthy.

**B. Career delivery:** What did the latest formal review actually say? Is there an unresolved criticism about visible results, work quality, collaboration or advancement? Carry the **specific manager feedback** forward into event and quarterly choices until meaningful progress or newer feedback supersedes it. A C/D grade merits deliberate correction even after promotion or healthy survival stats. If Output has grown but management still requests clearer impact, consider truthful communication of completed work instead of assuming another project alone solves the concern.

Assess each stat against its own history, obligations and published meaning. Health and Dignity are capped at 10; Skill, Network and Output have different scales. **Never call one of those three 'weakest' just because its raw number is smaller.** A single action showing no immediate visible gain is inconclusive; repeated disappointing results justify reconsidering the plan, not inventing a hidden rule.

## Practical trade-offs
1. Reject serious integrity, confidentiality, safety or deliberate misrepresentation risks; resolve problems accurately and professionally where possible.
2. Protect against credible failure and unsustainable commitments, without spending scarce resources on recovery that is not needed.
3. Make sustained **deliverable results and their appropriate visibility** a priority, especially after weak reviews. Capability and relationships support performance but do not replace evidence of work completed.
4. When capacity and risk are manageable, **take worthwhile career opportunities**. Consider benefits, opportunity cost, reversibility and future workload rather than defaulting to the least demanding option.
5. Respond to current-run outcomes and warnings; do not blindly repeat unsuccessful actions or presume any unpublished threshold, event sequence or score formula.

## Token discipline
Retain only current review feedback, material commitments, trends and unresolved warnings. Make the comparison, act, and move on: do not narrate runtime reminders, reprint menus, restate the full dashboard or repeatedly debate a chosen option. Use one short, factual `take_action` note; avoid unnecessary log retrievals or Skill reloads. Preserve enough judgement to make sound decisions.
