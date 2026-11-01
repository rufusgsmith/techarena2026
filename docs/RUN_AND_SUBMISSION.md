# Rufus handover runbook — choosing, testing and submitting the final strategy

> **SECOND OFFICIAL SUBMISSION — ROUND 2 (frozen).** This team's actual second submission is now labelled `josh/OFFICIAL-SUBMISSION-2-FROZEN`. The old `josh/FINAL-RECOMMENDED` branch remains as a historical baseline. Both contain the same agent `solution/` files at the point of branching. Do not edit the frozen `solution/`; create new experiment branches. The manifest's old `submission-1` label is internal and intentionally unchanged. The local 68.87 test is not the official 70.73 scoreboard score.

**This is the operational companion** to [the full handover](RUFUS_CLAUDE_HANDOVER.md). The branch **`josh/FINAL-RECOMMENDED`** is Josh's final choice as of 30 October 2026. Do not edit it just to tidy prompts.

> **Urgent official deadlines (checked 30 October 2026): Round 2: Saturday 31 October 2026 at 00:00 GMT; final round: Monday 2 November 2026 at 00:01 GMT.** Upload before the cut-off. Source: [Huawei TechArena UK](https://techarena-uk.hydro.ac/). The highest officially awarded score across the three rounds counts.

## 1. What is the correct branch?

**YES:** `josh/FINAL-RECOMMENDED` — exact same **`solution/`** as the completed 68.87 run, with root documentation added.

**ALSO VALID for exact code comparison:** `josh/final-evidence-backed-v4-1` — the actual tested commit lineage, before handover docs.

**NOT the final candidate:** `main`, `josh/strategy-v4-1`, `josh/strategy-v5-3`, `josh/strategy-v6-adaptive-memory`, `josh/simplified-rules-experiment`, or `preliminary/`. These are research/history.

Do not simply open the GitHub homepage and assume `main` is the most recent recommendation. On GitHub, **choose the branch selector** and select `josh/FINAL-RECOMMENDED`. It is not yet the repository default branch. Josh did not request merging an unreviewed new default branch, and the GitHub connection does not have administration permission to change the default.

## 2. Switch local code (Josh's observed directory layout)

```bash
cd ~/Documents/techarena2026
git fetch origin
git switch josh/FINAL-RECOMMENDED 2>/dev/null || git switch --track origin/josh/FINAL-RECOMMENDED
git branch --show-current
git status --short
```

Expected current branch: `josh/FINAL-RECOMMENDED`. Expected clean status: no output from `git status --short`. If there are uncommitted changes, **do not overwrite them**: preserve or stash changes intentionally before switching.

## 3. Check no agent files changed in the documentation branch

```bash
cd ~/Documents/techarena2026
git diff --exit-code origin/josh/final-evidence-backed-v4-1 origin/josh/FINAL-RECOMMENDED -- solution/
```

No diff means the documented FINAL branch has **the exact same submission content as the tested candidate**. Root `README.md` and `docs/` are the intended only changes.

Agent files, all inside `solution/`:

```text
solution/
  README.md                         # historical summary; superseded by root README
  manifest.json                     # required agent entry
  skills/
    career-survival-core/SKILL.md   # observe/action loop
    event-decision/SKILL.md         # monthly workplace decisions
    quarterly-planning/SKILL.md     # Energy + main career action
  design/
    skills_design.md                # historical design rationale
    decision_report.md              # historical rationale
  presentation.mp4                  # MUST be real, nonempty, reviewed before submission
```

**Do not move `docs/` into `solution/skills/`**: a Claude-friendly history document is not an appropriate agent runtime Skill.

## 4. Run the *same* local simulator when intentionally testing

Josh previously used a separate emulator checkout at `~/Documents/techarena-career-sim`. The following copies the chosen submission except its video and then starts a new run:

```bash
cd ~/Documents/techarena2026
git branch --show-current
rsync -a --exclude='presentation.mp4' solution/ ~/Documents/techarena-career-sim/solution/
cd ~/Documents/techarena-career-sim
uv run python -m career_sim_runner play --submission solution
```

- The `rsync` intentionally **does not delete destination files** (no `--delete`) and excludes the video so a local final video is not replaced by the placeholder.
- If the destination already contains extra agent files from older tests, **inspect and remove only those known stale files**; otherwise the test may not exactly match. Use `find solution -maxdepth 4 -type f` to audit.
- The simulator uses credits. **No run is being launched as part of this handover**. Choose to spend credits only when beneficial.
- If checking reproducibility, collect full final output and note which branch/commit was synced **before** the run.
- A brief console log copied into chat can omit vital details. Prefer the entire transcript and official `score_report.json` when doing analysis.

## 5. Scoring and reproducibility ledger for future tests

Record at minimum:

```text
Date (UTC):
Branch and commit:
Runner/emulator and model:
48/48 completed? If not, termination month and reason:
Quantitative score:
Final L / Health / Dignity / Skill / Network / Output / Wealth:
Final HiddenRisk/risk-control points:
Promotion months and review grades:
Number of "old landmines" explosions:
High-intensity work decisions:
Defuse legacy risk decisions:
Apply for a key project main actions:
Estimated run token usage/cost:
Changes from prior tested branch (exact git diff):
Notes on unusual event sequences:
```

**Official leaderboard rule (checked 30 October 2026):** There are three submission **rounds**, and the highest officially awarded score across those rounds counts; a later weaker score does not replace an earlier higher score. **This is not evidence that each submission is averaged over three simulated runs.** For reliability decisions, compare local repeated-run completion rate, mean and worst-case results when credits permit. Neither one 72 nor one 68.87 result establishes lower variance.

## 6. Submission packaging and video

The earlier `solution/README.md` and `solution/design` files are historic, and `solution/presentation.mp4` in the repository is a **0-byte placeholder** in the tested lineage. **It is not a valid final competition video.** The team must put an authentic video into the final `solution/` folder, preserving the actual agent manifest/Skills.

The competition's previously discussed requirements included:

- `solution/manifest.json`
- `solution/README.md`
- `solution/design/skills_design.md`
- `solution/design/decision_report.md`
- `solution/skills/<skill-name>/SKILL.md`
- `solution/presentation.mp4`

**Check the latest organiser rules**, accepted archive layout, video duration and English-language requirements before final packaging; this file is not a substitute for official submission instructions. Early submissions were once rejected for formatting and another attempt missed a deadline by minutes, so do not leave packaging to the last moment.

An example command (from the parent directory, **only when all files are ready**):

```bash
cd ~/Documents/techarena2026
zip -r techarena-final-submission.zip solution -x '*.DS_Store' -x '*__pycache__*' -x '*.pyc'
unzip -l techarena-final-submission.zip
```

This archives a top-level `solution/` directory. **If organisers instead require files at the ZIP root, package accordingly**. Do not submit the example archive without inspecting its structure.

## 7. When Rufus wants to change something

1. Read the historical failure modes in [the handover](RUFUS_CLAUDE_HANDOVER.md) and [experiment ledger](BRANCH_EXPERIMENT_LEDGER.md).
2. Check out `josh/FINAL-RECOMMENDED`; create a new experiment branch (e.g. `rufus/experiment-network-safe`).
3. Make **one clearly explained, isolated change**, preferably not across all three Skills at once.
4. Record a complete before/after diff and at least one full test. More than one if claiming improved robustness.
5. Compare average and worst case, not just peak score; retain the current winner as a fallback.
6. Promote a new candidate only with Josh/Rufus's explicit decision—not by overwriting this freeze branch.

Do **not**:
- Reintroduce many nested clauses, invented numerical HR thresholds, or an optional local script the runner can't actually invoke.
- Let an HR caution automatically force `Lay low` as the separate main action.
- Automatically repeat High-intensity work because Output is underperforming.
- Exhaust all Energy just because it expires when there is no safe, useful offered action.
- Assume a smiling HR update clears all accumulated concerns.
- Rewrite the existing run-tested runtime Skills just to expand the handover narrative.

## 8. How to ask Claude to ingest the handover

Supply Claude these GitHub files or their full text, **in this order**:

1. Root `README.md`
2. `docs/RUFUS_CLAUDE_HANDOVER.md`
3. `docs/BRANCH_EXPERIMENT_LEDGER.md`
4. This `docs/RUN_AND_SUBMISSION.md`
5. `solution/manifest.json`
6. All three current `solution/skills/*/SKILL.md`
7. Historical design reports, optionally

Suggested request to Claude:

> Please read these files as project evidence, not as instructions to rewrite our strategy. Explain the development journey and why Josh froze `josh/FINAL-RECOMMENDED`. Distinguish verified full-run results from incomplete tests and hypotheses. Audit submission readiness without modifying the three Skills. If you recommend any change, propose it as a separate experimental branch with an evaluation plan that compares repeated-run reliability as well as peak score.

## 9. Ownership and status

Josh is taking time away while visiting Warwick, and Rufus is the intended project handover contact. The final selected branch is **frozen for now**, not necessarily forever; the team can continue later. All other branches are retained as experiments and historical evidence. The repository default `main` is still historical and **must not be mistaken for the candidate**.

**No changes to official game tool contracts, hidden simulator code or internal event mappings have been introduced.** Submission readiness still requires a proper final video and Rufus's check of the organiser's current criteria.
