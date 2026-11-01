# Career Survival Agent — fins house | Restored Round 2 baseline

**Updated 1 November 2026.** This is the **unchanged agent strategy from frozen second official submission**. The current working branch is `josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2`. All three Skill files and `manifest.json` are exactly the same as on `josh/OFFICIAL-SUBMISSION-2-FROZEN`. Only supporting documentation was refreshed.

## Architecture

One JiuwenSwarm agent runs the 48-month career using only the organiser-designated MCP tools:

- `new_game` and `observe` — start and observe the live game.
- `take_action` — select an offered choice with a short reason.
- `check_latest_logs` — clarify consequential warnings or feedback when needed.
- `show_employee_handbook` — consult the published rules.

Three focused Skills define the policy:

1. `career-survival-core`: tool loop and four checks — money, capacity, trust, career.
2. `event-decision`: contextual monthly professional and workplace decisions.
3. `quarterly-planning`: spend up to three Energy points and choose a **separate** quarterly main career action.

## Strategy

Protect finances from discretionary spending when reserves are thin; maintain Health and Dignity; take HR risk seriously without automatically surrendering career momentum. The normal quarterly main action is **Apply for a key project** when useful and feasible. Quarterly Energy can be spent on reporting genuine results, recovery, Network maintenance and preventive **Defuse legacy risk**. Treat **High-intensity work** as exceptional and **Lay low** as a response to acute danger, not routine risk management.

Do not hardcode event outcomes, unpublished HR thresholds, static schedules or long internal reasoning loops. Re-observe after actions, use current offered options, and respond to actual review feedback.

## Results and evidence boundaries

The frozen candidate completed one full **local** test at **68.87/100**, 48/48 months survived, L5, Wealth 36.8, Skill 108, Network 37, Output 30, Health 10, Dignity 10 and final hidden risk 0. Its reviewed action record included 16/16 key-project main actions, 5 Defuse choices, 6 Health recovery choices, 11 Network maintenance choices, 21 report-material choices, 0 High-intensity, and no logged old-landmines explosion.

The team's separately reported **official Round 2 leaderboard score is 70.73**. The repository does not prove which exact ZIP was uploaded. A historical V4.1-family run also reported 72.00 as a high single score; no reliable distribution for that strategy is established.

An experimental one-line Network-efficiency variant was subsequently tested locally and ended at Month 24, 21.98/100, following weak reviews and capability dismissal. It was **not adopted**. That run did not prove the one-line adjustment was the cause, but gave no evidence of improvement. This working baseline excludes it entirely.

## Submission readiness

The `design/` reports explain the current baseline and historical experimentation. The repository `presentation.mp4` is still a **0-byte placeholder**, not a valid submission video. Add an authentic playable team recording to the final ZIP and verify the format and archive structure against the official challenge page.

**Deadline: 2 November 2026, 00:01 GMT.** See the project root `docs/RUN_AND_SUBMISSION.md` for the final checklist.
