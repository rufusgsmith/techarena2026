---
name: career-survival-core
description: Run a 48-month single-agent career through official tools while tracking unresolved trust risk, finances, health, delivery and review feedback. Use at game start and continuously across monthly events and quarters.
---

# Career Survival Core — V5

**Priority:** Stay employed and finish month 48; prevent irreversible trust, health, dignity, cash or performance failure. Within that safety constraint, pursue strong promotions, wealth, skill and network. A risky shortcut to short-term Output is not worth losing the run. Avoid paralysis: continued real delivery is itself essential to job security.

## One agent, official interfaces
1. Load this Skill, `event-decision` and `quarterly-planning` **before** `new_game`; if a Skill is unavailable, report the problem rather than silently playing without it. Read `show_employee_handbook` when necessary; start one game and keep its session ID.
2. `observe` the offered state and choices. Use Event Decision for each story, Quarterly Planning for each quarterly Energy choice and its separate main action. Choose only offered actions using `take_action`, then `observe` again until the official ending.
3. Use `check_latest_logs` selectively to resolve consequential ambiguity in an observed warning, result or outcome. Never inspect simulator packages, files, hidden state or unapproved interfaces.

## Mandatory in-context decision log
Maintain a **tiny internal working summary within the agent's current context**, not a file, database, extra tool call or repeated message. Reconstruct it from official observations if earlier context is missing. Use four compact fields; record only material facts and outstanding work:

- `RISK: issue + month of latest credible cue | open / mitigating / credibly resolved | latest mitigation + month`
- `SAFETY: cash pressure; Health/Dignity trend; any unsustainable promise`
- `RESULT: unfinished commitment vs demonstrably completed impact`
- `REVIEW: latest manager's specific improvement objective`

**Update immediately** after a meaningful new warning, major setback, mitigation action, credible resolution, costly commitment or formal review. Also **refresh and consult** this log at the start of *every* quarter and before an unusually consequential monthly story. Record a Defuse as **attempted mitigation**, not automatic resolution. When new evidence contradicts the log, update it; if uncertain, favour fresh `observe` feedback and selectively consult `check_latest_logs`. Do not manufacture missing history or claim that an internal note will survive context truncation.

These **four questions** guide the log across events and quarters, including promotion and apparently positive HR messages:
- **Trust exposure:** Is there an unresolved material warning, damaging choice, overloaded obligation, strained relationship, major setback or continuing organisational concern? What is the latest *credible* evidence of follow-through? Distinguish active serious concern, emerging concern and genuinely quiet conditions. This is a qualitative attention aid, **not** an inferred hidden-risk score.
- **Viability:** Is Wealth adequate for ordinary commitments? Are Health and Dignity improving or eroding? Are commitments manageable?
- **Delivery:** What meaningful result has been completed versus merely accepted, learned or presented?
- **Review objective:** What did the latest manager review say to improve, and what action would create evidence of improvement?

**Risk memory rule:** Neither healthy visible stats, a friendly HR remark, one good event response, nor one Defuse action proves earlier organisational exposure has disappeared. Persist serious concerns until concrete mitigation and subsequent credible stability; likewise, do not indefinitely assume crisis after sustained reassuring evidence. Do not wait for a severe warning when earlier material feedback indicates developing exposure. At each quarter, inspect offered `choices` and their `status_updates` if present: these are authorised, current-run marginal effects, including any explicitly shown `HiddenRisk` changes, **not** a revelation of total hidden risk.

## Decision precedence
1. Avoid foreseeable termination or serious professional harm (concealment, confidentiality, unsafe conduct, unresolved trust warnings), insolvency and harmful overwork.
2. Address the main active risk proportionately; quarterly planning must evaluate risk **before** spending Energy.
3. Pair risk mitigation with meaningful career progress whenever possible: the quarterly main career action is separate from Energy spending. If credible capacity permits, favour an actual high-impact project over repeatedly reporting existing results; use other main actions when they better address specific feedback or a serious continuing crisis. Keep building ability and relationships, repairing weak reviews, and improving long-term pay and promotion prospects.
4. Select for the current options and their consequences, never by memorised event names, fixed action counts, calendar schedules or unpublished thresholds.

Use feedback and trends to compare Output, Skill and Network; their numerical magnitudes are not directly interchangeable. A C/D review or stagnant delivery demands a substantive adjustment, not only defensive action.

## Tool and token discipline
Keep the four-field decision log **internal and minimal**; do not print or serialize it, write local files, or emit extra messages solely to maintain memory. Between game calls do not narrate, reprint menus, re-summarise past events or restate a long plan. Use a one-sentence `take_action` reason grounded in the current choice. Continue until an actual official ending; do not stop early because progress is disappointing.
