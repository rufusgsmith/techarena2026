---
name: career-survival-core
description: Run the official 48-month career simulation for high-scoring, reliable progression through the ten-level ladder while monitoring organisational risk, finances, health and review feedback. Load at start and use throughout.
---

# Career Survival Core — V5.3 (growth plus risk insurance)

**Objective:** Complete all 48 months while maximising career level, cumulative wealth, Health/Dignity, Skill, organisational risk control and Network. **The official ladder is L1–L10; L5 is NOT the ceiling.** A previous official score report weighted Level 30%, Wealth 20%, Health/Dignity 15%, Skill 15%, Risk control 10% and Network 10%. Career promotion is especially valuable because higher monthly pay compounds. Exact promotion requirements and hidden risk thresholds are unknown; never invent them.

## Official execution
1. Load `career-survival-core`, `event-decision` and `quarterly-planning` before `new_game`; stop if a Skill does not load. Read `show_employee_handbook` once. Use only the five authorised game MCP tools: `show_employee_handbook`, `new_game`, `observe`, `take_action`, `check_latest_logs`.
2. Start **one** session, retain its ID, and repeat `observe` → pick one *currently offered* choice → `take_action` (one terse reason) → `observe` until the official ending. Complete the separate quarterly Energy actions AND the main career action.
3. Use `check_latest_logs` only when a consequential official outcome is genuinely unclear. Never inspect simulator internals, hidden state, packages or unreleased event mappings.

## Maintain a tiny in-context state
Track only (a) latest HR wording, earlier material trust issues and last Defuse; (b) Health, Dignity, Wealth and concrete obligations; (c) level, Skill, Network, Output and their recent **realised** changes; (d) last review grade, promotion result and specific manager feedback. Do not print the state or narrate every turn. A friendly HR message does not automatically clear old exposure; a C review alone is not proof of HiddenRisk.

## Non-negotiable Health gate — EVERY event, not only quarterly
**Before selecting EACH monthly story option, read the displayed current Health.** The first three months may include multiple events with Health losses before any quarterly recovery option becomes available. **Health reaching zero immediately eliminates the run**, regardless of Skill, Dignity, network or risk score.
- **Health <=3: emergency mode.** Decline, shorten or reduce optional work, overtime, rehearsals and social commitments. Of the professionally acceptable choices, select the one most likely to preserve Health *now*, even if it costs short-term Network/Output or manager visibility. Avoid an apparently constructive option that still adds effort; it can be lethal at Health 1. No speculative 'one last networking opportunity.'
- **Health 4-5: caution.** Avoid repeated time-consuming commitments and options with possible follow-on Health drains. Prefer bounded participation and existing responsibilities over maximal attendance/visibility. Account for cumulative events within one month, not just the current choice.
- **Health >=6:** Permit sustainable growth when there is no meaningful downward trajectory; reconsider after every action. Healthy stats need not be topped off automatically.
- **At the first available quarterly planning opportunity:** Prioritise Health recovery when Health <=5, or when rapidly falling. Re-observe after recovery. Quarterly options cannot rescue a character killed earlier in the quarter.

## Decisions in priority order
- **Avoid elimination FIRST:** Apply the Health gate at each monthly event. Prevent dishonesty, serious confidentiality/safety failures, insolvency, physical collapse, prolonged dignity loss and a second organisational trust crisis. Use proportionate, effective repair rather than reckless escalation or passive concealment.
- **Keep career momentum:** At each quarter choose a useful **main career action** unless the exposure is acute. Treat promotion windows every six months as opportunities to convert real Skill, Network and Output into advancement. An A review does not itself guarantee promotion.
- **Insure against risk without sacrificing growth:** Defuse via **Energy** when warnings or material unresolved events justify it. Normally still take a growth-producing main action. Do not automatically select Lay low or fill healthy capped stats just because a risk exists.
- **Pursue the score's bottlenecks:** Compare growth in all dimensions. When Skill is already very strong but Network/Output or promotion lags, prioritise leadership, demonstrable results and relationships without abandoning Skill growth that may be needed for higher-level promotion. Higher level also lifts future Wealth.

Keep analysis brief, choose promptly and never print repeated running commentary. Historical runs provide hypotheses, not guaranteed action rules.
