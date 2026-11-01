# Final-round runbook — fins house

**Updated 1 November 2026.** Use **`josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2`** as the current working branch. It is copied from **`josh/OFFICIAL-SUBMISSION-2-FROZEN`** and retains identical runtime Skills and manifest. The frozen branch must remain unmodified.

**Cross-check:** `josh/FINAL-RECOMMENDED` and `josh/OFFICIAL-SUBMISSION-2-FROZEN` contain identical `solution/` files. Their differences are root/handover documentation only.

The abandoned `josh/experiment-network-efficiency-v1` is **not** the final candidate. A local test ended at Month 24, score 21.98, after repeated weak reviews. Its one-line network tweak was discarded; the run alone does not establish causation.

## Select and copy the baseline

```bash
cd ~/Documents/techarena2026
git fetch origin
git status --short
git switch --track origin/josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2
# If branch already exists locally: git switch josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2
git branch --show-current
git diff origin/josh/OFFICIAL-SUBMISSION-2-FROZEN -- solution/manifest.json solution/skills/
```

Expect **no output from git diff**: no agent behaviour changes. Preserve or stash any uncommitted work before switching branches.

For the previously used simulator checkout:

```bash
rsync -a --exclude='presentation.mp4' solution/ ~/Documents/techarena-career-sim/solution/
cd ~/Documents/techarena-career-sim
find solution -maxdepth 4 -type f
uv run python -m career_sim_runner play --submission solution
```

Only start the emulator if you want to use credits. The copy does not delete old destination files; inspect for stale files before testing. Excluding presentation prevents the 0-byte GitHub placeholder from overwriting a real local video.

## Submission contents

```text
solution/
  manifest.json
  README.md
  design/skills_design.md
  design/decision_report.md
  skills/career-survival-core/SKILL.md
  skills/event-decision/SKILL.md
  skills/quarterly-planning/SKILL.md
  presentation.mp4
```

The video in GitHub is **0 bytes**. A real playable team presentation must be placed in the actual upload ZIP. The manifest's historical internal `"submission-1"` name was intentionally retained. Check the authenticated competition problem's exact ZIP root and video constraints; the root structure below is only an example.

```bash
cd ~/Documents/techarena2026
git branch --show-current
test -s solution/presentation.mp4 || { echo "MISSING REAL VIDEO"; exit 1; }
zip -r techarena-final-submission.zip solution -x '*.DS_Store' -x '*__pycache__*' -x '*.pyc'
unzip -l techarena-final-submission.zip
```

Verify all files, video playback, the correct selected branch, and official portal acceptance. **Deadline: 2 November 2026 at 00:01 GMT.** Upload early.

## Evidence

- **Official scoreboard:** team reported **70.73** from Round 2.
- **Frozen baseline local full run:** **68.87**, 48/48, L5, Health/Dignity 10/10 and hidden risk 0. This is *not* the official evaluation output.
- **Rejected experimental test:** **21.98**, 24/48, eliminated due to capability reviews. Do not describe this as proof that the small network wording adjustment caused failure.
- The precise code ZIP uploaded in Round 2 was not independently verified against GitHub; the branch represents the team's selected submission reference.

The highest officially awarded score across rounds counts. The number of submission rounds does not prove that each round is graded by a three-run average. See `solution/design/decision_report.md` and `docs/RUFUS_CLAUDE_HANDOVER.md` for the reasoning and complete development history.

Competition site: https://techarena-uk.hydro.ac/
