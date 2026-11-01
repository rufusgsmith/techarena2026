# Career Survival Agent — fins house | Current final-round candidate

**Status: 1 November 2026.** This directory describes the current experimental candidate on branch **josh/experiment-network-efficiency-v1**. The strategy is derived from our frozen **second official submission**, branch **josh/OFFICIAL-SUBMISSION-2-FROZEN**, with **one untested line-level change** to quarterly planning. This branch has NOT yet earned an official score; do not describe its performance as verified.

## Agent overview

The solution uses one JiuwenSwarm agent, the organiser-approved model/environment and five game MCP tools: **new_game**, **observe**, **take_action**, **check_latest_logs**, and **show_employee_handbook**. The agent makes decisions through the 48-month simulated career, including monthly workplace events and quarterly plans with up to 3 Energy plus a separate main career action.

Three compact Skills divide responsibility:

- **career-survival-core:** tool loop and persistent checks for affordability, capacity, workplace trust, and career progress.
- **event-decision:** responsible, context-aware responses to individual workplace situations.
- **quarterly-planning:** allocate quarterly Energy, mitigate HR risk, and select a separate productive main career action.

The design deliberately avoids hardcoded event answers, guessed hidden thresholds, overly rigid schedules and large memory machinery.

## Decision principles

1. Protect survival: avoid financial exhaustion, serious Health or Dignity decline, and accumulating workplace risk.
2. Continue productive work: normally apply for feasible key projects; improve reviews through actual results rather than repeatedly advertising unfinished work.
3. Manage risk *with quarterly Energy* when credible HR warnings develop; **do not automatically sacrifice the separate main career action**.
4. Avoid routine High-intensity work; its apparent Output benefit can come with wellbeing and hidden-risk costs.
5. Reassess current needs from observed feedback rather than comparing different stats by raw scale.

## Evidence and version history

Our final completed **local test of the Round 2 baseline** achieved **68.87/100**, survived **48/48 months**, reached **L5**, and ended with Health 10, Dignity 10 and hidden risk 0. It selected key projects in all 16 quarters, made 5 Defuse decisions, 6 Health recovery choices, 11 Network maintenance choices and 21 Prepare report materials choices, with no High-intensity work or logged old-landmines explosion. These are observations from **one full local run**, not a measured failure probability.

The team later appeared on the **official Round 2 leaderboard at 70.73**. The exact uploaded ZIP has not been independently verified against this repository; do not imply the official score came from the 68.87 local run. Historical V4.1-family testing also reported a single 72.00 result; that is not this candidate's established average.

**One current experiment:** In quarterly-planning, the Prepare report materials instruction now says to prefer Network maintenance **after meaningful results are already adequately documented, if Health and HR are stable**. Everything else in the agent's Skills and manifest is unchanged relative to the frozen Round 2 branch. This may reduce redundant reporting and increase Network, but **has not been tested**.

Read **design/skills_design.md** for architecture and **design/decision_report.md** for evidence, trade-offs and validation boundaries.

## Submission contents

- **manifest.json** — agent configuration. The historical internal value **submission-1** is not the number of the official round; we preserved it to avoid unnecessary runtime changes.
- **skills/career-survival-core/SKILL.md**, **skills/event-decision/SKILL.md**, **skills/quarterly-planning/SKILL.md** — runnable agent instructions.
- **design/skills_design.md** and **design/decision_report.md** — updated supporting documentation.
- **presentation.mp4** — CURRENTLY EMPTY (0-byte placeholder in GitHub). A genuine English-language team recording must be supplied before final upload.

**Final cut-off: 2 November 2026 at 00:01 GMT.** Check the authenticated competition problem's exact archive layout, file constraints and video instructions. The public website requires a ZIP containing complete source code; the detailed requirements are in the challenge problem description. Ensure the real MP4 is nonempty and playable, test the exact files to be uploaded, and submit well ahead of the deadline. A later lower score does not replace the higher score from an earlier round.

Public competition information: https://techarena-uk.hydro.ac/
