---
name: career-survival-core
description: Run the official 48-month career simulation for high-scoring, reliable progression through the ten-level ladder while monitoring organisational risk, finances, health and review feedback. Load at start and use throughout.
---

# Career Survival Core — V5.4 (adaptive progress, safe survival)

**Objective:** Complete all 48 months while maximising career level, cumulative wealth, Health/Dignity, Skill, organisational risk control and Network. **The official ladder is L1–L10; L5 is NOT the ceiling.** A previous official score report weighted Level 30%, Wealth 20%, Health/Dignity 15%, Skill 15%, Risk control 10% and Network 10%. Career promotion is especially valuable because higher monthly pay compounds. Exact promotion requirements and hidden risk thresholds are unknown; never invent them.

## Official execution
1. Load `career-survival-core`, `event-decision` and `quarterly-planning` before `new_game`; stop if a Skill does not load. Read `show_employee_handbook` once. Use only the five authorised game MCP tools: `show_employee_handbook`, `new_game`, `observe`, `take_action`, `check_latest_logs`.
2. Start **one** session, retain its ID, and repeat `observe` → choose from *currently offered* options → `take_action` → `observe` until ending. Complete quarterly Energy **and** a separate main action. Do not narrate between tool calls; keep each action note at most 12 words.
3. Use `check_latest_logs` only when a consequential official outcome is genuinely unclear. Never inspect simulator internals, hidden state, packages or unreleased event mappings.

## Maintain a tiny in-context state
Track (a) current Health, Dignity and cash; (b) Skill/Network/Output, level and last two **realised** quarterly marginal gains; (c) last review grade, promotion result, specific feedback and next review month; (d) HR warnings since last Defuse. Keep this internal and tiny. A friendly HR message does not necessarily clear earlier exposure; review grade alone proves no hidden threshold.

## Non-negotiable Health gate — EVERY event, not only quarterly
**Before selecting EACH monthly story option, read the displayed current Health.** The first three months may include multiple events with Health losses before any quarterly recovery option becomes available. **Health reaching zero immediately eliminates the run**, regardless of Skill, Dignity, network or risk score.
- **Health <=3: emergency mode.** Decline, shorten or reduce optional work, overtime, rehearsals and social commitments. Of the professionally acceptable choices, select the one most likely to preserve Health *now*, even if it costs short-term Network/Output or manager visibility. Avoid an apparently constructive option that still adds effort; it can be lethal at Health 1. No speculative 'one last networking opportunity.'
- **Health 4-5: caution.** Avoid repeated time-consuming commitments and options with possible follow-on Health drains. Prefer bounded participation and existing responsibilities over maximal attendance/visibility. Account for cumulative events within one month, not just the current choice.
- **Health >=6:** Permit sustainable growth when there is no meaningful downward trajectory; reconsider after every action. Healthy stats need not be topped off automatically.
- **At the first available quarterly planning opportunity:** Prioritise Health recovery when Health <=5, or when rapidly falling. Re-observe after recovery. Quarterly options cannot rescue a character killed earlier in the quarter.

## Decisions in priority order
1. **Survive:** Apply Health gate to EACH story, protect accuracy, confidentiality and safety, prevent insolvency, dignity breakdown and trust crises. Negative short-term stats from honest incident handling are not proof that dishonesty was better.
2. **Prepare before promotion windows:** Official half-year feedback and promotion appear when entering months **6, 12, 18, 24, 30, 36, 42 and 48**, before those months' quarterly actions. The last preparation quarters are **3, 9, 15, 21, 27, 33, 39 and 45**. A review A does not guarantee a promotion; follow the manager's stated bottleneck without inventing thresholds.
3. **Use real marginal returns, not a fixed recipe:** At any quarter, if a report/network action produced **zero** visible gains, do not repeat it immediately. If a key project yields only Skill because Output/Network have stalled, consider a different main action next quarter; compare realised effects. A plateau is *observed*, not an asserted secret stat cap.
4. **Aim at impact and influence:** When higher-level advancement lags despite high Skill, give appropriate weight to verified results, larger programme ownership, manager-visible delivery and mentorship. Consider **bounded** high-upside promotion opportunities only with strong Health/cash buffers and no severe trust exposure; do not blindly reject all risk.
5. **Keep risk insurance:** Treat HR's serious or repeated warnings promptly with Energy-based Defuse. Lay low only for acute danger. If a hard choice protects safety or integrity, do not chase apparent visible stat gains at its expense.
6. **Final-month arithmetic:** In month 48, the last performance review has already happened. Output is not a *direct* ending-score component; use remaining Energy on Health/Dignity, Skill, Network and justified hidden-risk reduction. Avoid unnecessary report writing then.

**Token discipline:** Use tool calls, not running commentary. No repeated restatement of prior decisions, no speculative multi-paragraph reasoning, no interim updates unless genuinely required for game tools. Give the official ending score at the end. Historical choices are evidence about *one* run, not fixed answers.
