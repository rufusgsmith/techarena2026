# Career Survival Agent — OFFICIAL SUBMISSION #2 (FROZEN)

> **OFFICIAL SUBMISSION #2 — ROUND 2.** This is the team's **second officially submitted TechArena strategy**, identified by Josh on 1 November 2026. The frozen branch is **`josh/OFFICIAL-SUBMISSION-2-FROZEN`**. Preserve `solution/` exactly; use a *new branch* for future career-efficiency experiments.
>
> **History:** This branch was copied from `josh/FINAL-RECOMMENDED`, the version Josh selected on 30 October 2026 from `josh/final-evidence-backed-v4-1`. The earlier name remains available for historical links. All agent files were copied unchanged.
>
> **Score/provenance:** The **68.87/100** result below was obtained in a local test; do not confuse it with the team's **70.73 official scoreboard result**. The repository alone cannot verify the precise uploaded archive or video. `solution/manifest.json` retains its historical internal name `submission-1`; this is **not the official submission number**, and we deliberately leave runtime files unmodified.
>
> **Observed full-run result:** **68.87/100**, **48/48 months survived**, **L5**, final **Health 10, Dignity 10, hidden risk 0**, with **no recorded "old landmines" explosion** in that run. This is not the highest *single-run* score (an older V4.1 run scored 72.00), but Josh prefers it as a lower-risk, more dependable-looking candidate. **Consistency across multiple independent simulations has not been established**; this recommendation is an informed judgment, not a statistical guarantee.

**For Rufus or Claude:** Read [`docs/RUFUS_CLAUDE_HANDOVER.md`](docs/RUFUS_CLAUDE_HANDOVER.md) **first**, then [`docs/BRANCH_EXPERIMENT_LEDGER.md`](docs/BRANCH_EXPERIMENT_LEDGER.md) and [`docs/RUN_AND_SUBMISSION.md`](docs/RUN_AND_SUBMISSION.md). They explain the complete development journey, tests, discarded ideas, what worked, and how to hand the project over safely.

## Frozen submission code

All runnable content is in **`solution/`**:

- `solution/manifest.json`: single-agent entry point.
- `solution/skills/career-survival-core/SKILL.md`: official tool loop, cash/health/trust/career checks.
- `solution/skills/event-decision/SKILL.md`: contextual monthly event judgment.
- `solution/skills/quarterly-planning/SKILL.md`: **the only Skill modified** relative to the original `josh/strategy-v4-1` baseline; preventive HR mitigation **without surrendering the separate key-project main action**.
- `solution/design/`: historical design reports from before the final tests. **They are snapshots; they say "V4.1 is untested" because that was true when they were written. This root README and `docs/` supersede them for current status.**
- `solution/README.md`: also an original V4.1-era description. Read this root README and `docs/` for current recommendations instead.
- `solution/presentation.mp4`: **not a verified competition-ready presentation**. Replace/verify the genuine team video before final submission.

**Do not confuse these paths with the historical `preliminary/` prototype or `preliminary.zip`.**

## The central lesson, in one paragraph

At the end of each quarter the simulator offers **three Energy points and a separate main career action**. Our successful runs repeatedly chose **Apply for a key project**—often 15–16 of 16 quarters—because it grew Output, Skill and Network and supported promotions. Meanwhile Energy could be spent on **Defuse legacy risk** when warnings accumulated, plus **Prepare report materials**, **Network maintenance**, or **Health recovery**. Earlier aggressive policies sometimes caused Health=0 elimination or HR setbacks; later over-defensive policies protected HR by choosing **Lay low** at the expense of progression. The final policy separates the two decisions: *spend Energy on risk control when appropriate, but keep the main career action productive unless danger truly requires otherwise*. It also makes **High-intensity work an exception rather than a default**.

## Upcoming official competition deadlines (checked 30 October 2026)

- **Round 2 cut-off:** **Saturday 31 October 2026, 00:00 GMT** (midnight at the start of Saturday).
- **Final round cut-off:** **Monday 2 November 2026, 00:01 GMT**.
- **Leaderboard rule:** the highest officially awarded score across the three submission rounds counts; a lower score in a later round does not replace a higher earlier score. The official page does **not** establish that each individual submission score is an average of exactly three simulated runs.

Source: [Huawei TechArena UK official website](https://techarena-uk.hydro.ac/). Submit well before each cut-off. **The final video in the repository is still a placeholder.**

## Quick start

```bash
cd ~/Documents/techarena2026
git fetch origin
git switch josh/FINAL-RECOMMENDED 2>/dev/null || git switch --track origin/josh/FINAL-RECOMMENDED
git status --short
# Confirm which local files will actually be submitted/tested:
rsync -a --exclude='presentation.mp4' solution/ ~/Documents/techarena-career-sim/solution/
cd ~/Documents/techarena-career-sim
uv run python -m career_sim_runner play --submission solution
```

**Important:** the commands above assume the same local folder layout Josh used. Rufus should inspect paths before running, preserve any existing final video, and test the simulator only when he intends to spend a run's credits. See the full [runbook](docs/RUN_AND_SUBMISSION.md).

## Do not break what worked

1. **Keep this branch intact as a reproducible snapshot.** Experiment on a *new branch*, not by rewriting these Skills in place.
2. **Do not automatically interpret one HR "old landmines" event as elimination**, but do treat it as an expensive setback. **Do not confuse a friendly HR sentence with proof hidden risk has cleared.**
3. **Do not reintroduce elaborate multi-stage priority systems** unless several full tests demonstrate an improvement.
4. **Do not claim the 68.87 score guarantees 70 every run.** The official leaderboard keeps a team's highest awarded score across the three submission rounds; the score distribution across new simulations is not yet measured. Repeated evidence is needed to quantify reliability.
5. **Do not merge this branch to `main` or submit its placeholder video without Rufus checking.** We intentionally left the repository default branch unchanged.

**Owner/handover:** Josh's final recommended project state as of 2026-10-30; Rufus takes over subsequent decisions. Prior experimental branches and their full git history are retained.
