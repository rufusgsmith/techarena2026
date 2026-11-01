# TechArena Career Survival Agent — Final-Round Runbook

**Updated 1 November 2026 — fins house (Josh and Rufus).**

## 1. Select the correct branch

| GitHub branch | Status | Action |
| --- | --- | --- |
| `josh/OFFICIAL-SUBMISSION-2-FROZEN` | Team-confirmed second official submission reference, unmodified | **Safe fallback — never edit** |
| `josh/FINAL-RECOMMENDED` | Historical handover copy of the baseline | Preserve |
| `josh/final-evidence-backed-v4-1` | Completed 68.87 local-test lineage | Preserve |
| `josh/experiment-network-efficiency-v1` | **Current final-round experimental candidate, untested** | Test before selecting |

The team has **70.73** on the official scoreboard. The frozen baseline's **68.87** is one completed **local emulator run**, NOT the official submission score. The competition platform's uploaded ZIP is not independently available here, so code identity with that specific upload remains unverified.

The current experiment changes **exactly one agent instruction**, in `solution/skills/quarterly-planning/SKILL.md`: when completed results are sufficiently documented and Health/HR are stable, favour Network maintenance instead of redundant further report preparation. All other agent files are inherited from the frozen baseline. It has **not** earned a test score or a final-round score.

**Final submission deadline:** Monday **2 November 2026 at 00:01 GMT**. Check the current authenticated problem page for its exact upload, archive structure, video size/duration, and scoring requirements. Do not assume this document supersedes organiser instructions.

## 2. Work on the intended branch

On Josh's previously used Mac folder layout:

```bash
cd ~/Documents/techarena2026
git fetch origin
git status --short
git switch --track origin/josh/experiment-network-efficiency-v1
git branch --show-current
git status --short
```

If that local branch already exists, use `git switch josh/experiment-network-efficiency-v1` instead of `--track`. If any uncommitted work is present, preserve it before switching; do not overwrite it.

For the conservative fallback, switch to `josh/OFFICIAL-SUBMISSION-2-FROZEN` instead. **Confirm your branch before every copy, test, or upload.**

## 3. Audit the experiment before testing

```bash
cd ~/Documents/techarena2026
git diff origin/josh/OFFICIAL-SUBMISSION-2-FROZEN origin/josh/experiment-network-efficiency-v1 -- solution/manifest.json solution/skills/
```

**Expected:** a one-line replacement in `solution/skills/quarterly-planning/SKILL.md`, with no other changes to the manifest or runtime Skills. README/design documents will intentionally differ; they do not direct the agent's actions. No new simulator test is implied by documentation changes.

## 4. Run a local simulation only if you intend to use credits

The team previously used a separate simulator checkout at `~/Documents/techarena-career-sim`.

```bash
cd ~/Documents/techarena2026
git branch --show-current
rsync -a --exclude='presentation.mp4' solution/ ~/Documents/techarena-career-sim/solution/
cd ~/Documents/techarena-career-sim
find solution -maxdepth 4 -type f
uv run python -m career_sim_runner play --submission solution
```

The `rsync` does **not** delete stale destination files: inspect `find` output and carefully remove any leftovers that would change a reproducible test. It also deliberately excludes the GitHub 0-byte video placeholder.

Record per full run: tested branch/commit, 48-month survival (or failure cause and month), total score, Level and promotion months, Wealth, Health/Dignity, Skill, Network, Output, hidden risk, reviews, any HR explosions, Energy action counts, and approximate usage cost. Prefer a full score report and transcript to a brief screenshot.

**Important:** one good run does not establish reliability. If testing three times, compare mean, lowest score, and any elimination; do not claim the *official* final-round score is definitely a three-run average—the published three submission rounds are not the same claim.

## 5. Required deliverables inside `solution/`

```text
solution/
  manifest.json
  README.md
  design/
    skills_design.md
    decision_report.md
  skills/
    career-survival-core/SKILL.md
    event-decision/SKILL.md
    quarterly-planning/SKILL.md
  presentation.mp4
```

These are the files described in the team's existing submission guidance. The README and design reports on this experimental branch were refreshed on **1 November**. The historic internal manifest value `"submission-1"` was deliberately kept unchanged; it is **not** the number of official submissions.

**CRITICAL OPEN BLOCKER:** In GitHub, `solution/presentation.mp4` is **0 bytes**. It is **not a valid presentation**. Supply the authentic team-produced, playable English video from Josh and Rufus. A video stored only locally will not automatically appear in GitHub; check the actual ZIP contents rather than assuming the GitHub placeholder is real.

Do not add the long `docs/` handover/experiment ledger into the runtime Skills or rewrite their instructions to explain project history.

## 6. Package, inspect, and submit

First, select either the **tested and accepted experimental candidate** or the **frozen baseline**. If the experiment has not been tested sufficiently, prioritise the known baseline rather than risking avoidable scoring regressions.

In the chosen checkout, replace the local `solution/presentation.mp4` placeholder with the authentic recording, then verify it has a nonzero size and plays. Confirm the exact required ZIP layout in the **authenticated competition problem**; the example below assumes a top-level `solution/` folder, which must be verified:

```bash
cd ~/Documents/techarena2026
git branch --show-current
test -s solution/presentation.mp4 || { echo "MISSING REAL VIDEO"; exit 1; }
zip -r techarena-final-submission.zip solution -x '*.DS_Store' -x '*__pycache__*' -x '*.pyc'
unzip -l techarena-final-submission.zip
```

Ensure `unzip -l` shows every required document, all three Skills, the manifest, and a **nonzero-size** `presentation.mp4`. Adjust the ZIP root **only if the official problem page specifies a different layout**. Upload early, verify acceptance, and preserve the submission receipt or screenshot.

The competition's published cross-round rule preserves the team's **highest officially awarded score** among the three submission rounds. A lower final score does not erase the earlier 70.73; an invalid submission can still cost an opportunity, so packaging matters.

## 7. Documentation and continuity

- `solution/README.md`: current candidate overview and evidence status.
- `solution/design/skills_design.md`: architecture and exact one-line experiment.
- `solution/design/decision_report.md`: score evidence, trade-offs and proposed validation.
- `docs/RUFUS_CLAUDE_HANDOVER.md`: detailed development history, mostly describing the October handover.
- `docs/BRANCH_EXPERIMENT_LEDGER.md`: historical versions, successes and failed experiments.

**No real video was generated or uploaded by the documentation update. No simulator run was started. No final-round submission was made.**

Public competition page: https://techarena-uk.hydro.ac/
