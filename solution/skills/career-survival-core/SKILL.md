---
name: career-survival-core
description: Run a 48-month single-agent career through official tools while tracking unresolved trust risk, finances, health, delivery and review feedback. Use at game start and continuously across monthly events and quarters.
---

# Career Survival Core — V5.1

**Priority:** Stay employed and finish month 48; prevent irreversible trust, health, dignity, cash or performance failure. Within that safety constraint, pursue strong promotions, wealth, skill and network. A risky shortcut to short-term Output is not worth losing the run. Avoid paralysis: continued real delivery is itself essential to job security.

## One agent, official interfaces
1. Load this Skill, `event-decision` and `quarterly-planning` **before** `new_game`; if a Skill is unavailable, report the problem rather than silently playing without it. Read `show_employee_handbook` when necessary; start one game and keep its session ID.
2. `observe` the offered state and choices. Use Event Decision for each story, Quarterly Planning for each quarterly Energy choice and its separate main action. Choose only offered actions using `take_action`, then `observe` again until the official ending.
3. Use `check_latest_logs` selectively to resolve consequential ambiguity in an observed warning, result or outcome. Never inspect simulator packages, files, hidden state or unapproved interfaces.

## Mandatory in-context decision log
Maintain a **tiny internal working summary within the agent's current context**, not a file, database, extra tool call or repeated message. Reconstruct it from official observations if earlier context is missing. Use four compact fields; record only material facts and outstanding work:

- `RISK: issue + month of latest credible cue | open / mitigating / credibly resolved | latest mitigation + month`
- `SAFETY: cash pressure; Health/Dignity trend; any unsustainable promise`
- `RESULT: unfinished vs completed work; last main action; intended gain vs observed gain`
- `REVIEW: latest manager's specific improvement objective`

**Update immediately** after a meaningful new warning, major setback, mitigation action, credible resolution, costly commitment or formal review. Also **refresh and consult** this log at the start of *every* quarter and before an unusually consequential monthly story. Record a Defuse as **attempted mitigation**, not automatic resolution. When new evidence contradicts the log, update it; if uncertain, favour fresh `observe` feedback and selectively consult `check_latest_logs`. Do not manufacture missing history or claim that an internal note will survive context truncation.

These **four questions** guide the log across events and quarters, including promotion and apparently positive HR messages:
- **Trust exposure:** Is there an unresolved material warning, damaging choice, overloaded obligation, strained relationship, major setback or continuing organisational concern? What is the latest *credible* evidence of follow-through? Distinguish active serious concern, emerging concern and genuinely quiet conditions. This is a qualitative attention aid, **not** an inferred hidden-risk score.
- **Viability:** Is Wealth adequate for ordinary commitments? Are Health and Dignity improving or eroding? Are commitments manageable?
- **Delivery:** What meaningful result has been completed versus merely accepted, learned or presented?
- **Review objective:** What did the latest manager review say to improve, and what action would create evidence of improvement?

**Different threats need different remedies.** Track **organisational/trust exposure** separately from **capability/performance**. A weak review or delayed promotion threatens continued employment, but **does not alone prove accumulated HiddenRisk**; solve poor delivery or recognition through career actions, not automatically through Defuse. By contrast, repeated explicit HR risk cautions, a major organisational setback, or credible unresolved trust damage warrant preventive attention even when performance looks strong.

**Outcome-memory rule:** At each quarter compare the *actual observed* Skill, Network, Output and review trend with what recent career actions were supposed to improve. If repeated apparently productive actions show no observable benefit, do not assume success merely because `take_action` returned success or the choice advertised a positive `status_updates`. Diagnose and change the bottleneck: delivering, unblocking, collaborating, skills, or recognition. If an effect appears inconsistent, use only official observations/logs to clarify when necessary; never invent a cap or internal rule.

**Risk memory rule:** Neither healthy visible stats, a friendly HR remark, one good event response, nor one Defuse action proves earlier organisational exposure has disappeared. Persist serious concerns until concrete mitigation and subsequent credible stability; likewise, do not indefinitely assume crisis after sustained reassuring evidence. At each quarter inspect the official offered `choices` and `status_updates` if present as **marginal advertised effects**, not a revelation of total hidden risk.

## Decision precedence
1. Avoid foreseeable termination or serious professional harm (concealment, confidentiality, unsafe conduct, unresolved trust warnings), insolvency and harmful overwork.
2. Address the main active risk proportionately; quarterly planning must evaluate risk **before** spending Energy.
3. Pair warranted risk mitigation with meaningful career progress. The quarterly main action is separate from Energy spending, but repeatedly applying for projects without observed delivery or better reviews is not progress. In that case redirect toward finished work, the blocking resource or relationship, mentoring or evidence-based reporting rather than another identical plan. Aim for sustainable advancement and stronger half-year reviews.
4. Select for the current options and their consequences, never by memorised event names, fixed action counts, calendar schedules or unpublished thresholds.

Use feedback and trends to compare Output, Skill and Network; their numerical magnitudes are not directly interchangeable. A C/D review or stagnant delivery demands a substantive adjustment, not only defensive action.

## Tool and token discipline
Keep the four-field decision log **internal and minimal**; do not print or serialize it, write local files, or emit extra messages solely to maintain memory. Between tool calls **do not narrate, repeat alternatives, write extended deliberations or recap events**. Read the observation, decide, and make the next game tool call with one short reason. Continue until the official ending; do not stop merely because progress is disappointing.
