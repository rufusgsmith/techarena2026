# fins house — TechArena UK 2026 Career Survival Agent

**Final-round working baseline — restored from official Submission 2 on 1 November 2026.**

**Use this branch:** `josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2`

This is a safe working copy of **`josh/OFFICIAL-SUBMISSION-2-FROZEN`**. The three Skills and the manifest are **unchanged**. We abandoned the later Network-efficiency experiment following an unsuccessful local test; it is **not included** in this branch.

The team's reported official Round 2 leaderboard score was **70.73**. Our preserved baseline also completed a **separate local emulator run** at **68.87/100**, 48/48 months, L5, Health/Dignity 10/10, final hidden risk 0, with no observed old-landmines explosion. The exact official uploaded ZIP has not been independently compared with the repository, so do not claim byte-level identity with that upload.

## Agent and strategy

One JiuwenSwarm agent uses five designated game tools: `new_game`, `observe`, `take_action`, `check_latest_logs`, and `show_employee_handbook`. Three short Skills divide the tool loop, monthly workplace decisions and quarterly planning. The agent prioritises cash safety, capacity, workplace trust, and sustainable career progress.

The important design choice is to keep **quarterly Energy decisions separate from the quarterly main career action**. The agent can use Energy for preventive HR Defuse and recovery without giving up the main opportunity to deliver and progress. **Apply for a key project** is the productive default when feasible. We avoid routine High-intensity work and do not automatically choose Lay low for routine HR warnings. The goal is strong performance without catastrophic exhaustion or workplace risk.

## Key project files

- `solution/manifest.json` — agent configuration; its historical internal name `submission-1` was deliberately retained and does not identify the official round.
- `solution/skills/career-survival-core/SKILL.md`
- `solution/skills/event-decision/SKILL.md`
- `solution/skills/quarterly-planning/SKILL.md`
- `solution/README.md` — current baseline summary.
- `solution/design/skills_design.md` — architecture.
- `solution/design/decision_report.md` — experiments, evidence and trade-offs.
- `solution/presentation.mp4` — **0-byte repository placeholder, NOT a valid presentation**. Add the real team recording to the local final package.

## Version policy

- `josh/FINAL-RECOMMENDED` and `josh/OFFICIAL-SUBMISSION-2-FROZEN` have identical **solution/** files. The latter adds only root documentation and handover notes.
- This working branch restores **the exact frozen runtime agent** and updates explanatory documents only.
- `josh/experiment-network-efficiency-v1` was **abandoned** after a local run ended at Month 24, 21.98/100, dismissed for capability following weak reviews. Do not treat that experiment as the current candidate or infer that its one-line change alone caused the failure.
- Preserve `josh/OFFICIAL-SUBMISSION-2-FROZEN` unchanged as fallback. New experiments must start from a separate branch and prove a benefit.

## Final delivery

**Final-round cut-off: 2 November 2026 at 00:01 GMT.** Confirm the current authenticated competition problem's exact ZIP root, required contents and video instructions before uploading. Include a real, nonempty, playable presentation video, inspect the archive, and verify portal acceptance. The highest awarded score across the three submission rounds counts; a later lower score does not erase an earlier higher one.

For local commands and checking an archive, see `docs/RUN_AND_SUBMISSION.md`. Public competition site: https://techarena-uk.hydro.ac/
