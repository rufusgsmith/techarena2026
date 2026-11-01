# Development History Archive — fins house (TechArena UK 2026)

**Created: 1 November 2026. This is a historical archive, NOT a playable final-round candidate.**

This branch captures the team's iterative research: early prototypes, V3–V6 families, failed simplifications, tuned V4.1, selected Round 2 baseline and two unsuccessful post-submission trials. The working candidate remains [restored Round 2](https://github.com/rufusgsmith/techarena2026/tree/josh/FINAL-ROUND-RESTORED-FROM-SUBMISSION-2), while the [frozen Round 2](https://github.com/rufusgsmith/techarena2026/tree/josh/OFFICIAL-SUBMISSION-2-FROZEN) must not be modified. The ongoing Health-safety experiment is not included here because it is still being assessed.

**Read first:** [Full Josh-to-Rufus handover](RUFUS_CLAUDE_HANDOVER.md) and [experiment ledger](BRANCH_EXPERIMENT_LEDGER.md). These are inherited directly from the frozen submission and preserve original decisions, caveats, branch explanations and tests. Historical branches are indexed below by immutable Git commit SHA, not only by changeable branch name.

## The journey in six stages

1. **Prototypes / V1:** establish a usable JiuwenSwarm tool loop. Mechanical Act/Watch/Safe rules often overreacted; proportional choices improved flexibility.
2. **V3 / V3.2:** actual results versus superficial reporting became an important distinction. Over-simplification removed vital financial safeguards; V3.2 was eliminated around Month 8 for financial exhaustion (21.68).
3. **V4 / V4.1:** restore cash, capacity and trust protections while prioritising productive career action. V4 completed 48 months at 66.02 and L5; one V4.1-family run reached a reported 72.00 and L5. Single runs are not reliability estimates.
4. **V5 and V6:** experiments in hidden HR-risk handling, recovery, network, more elaborate state tracking and marginal-value optimisation. Some complete runs scored 70.33 (V5.3) and 70.50 (V6); others ended early or scored much lower. More elaborate rules did not consistently improve results.
5. **Simplification and final evidence-backed V4.1:** discovered that **Defuse legacy risk consumes quarterly Energy but must not automatically replace the independent quarterly main career action**. The selected strategy chose key projects consistently, avoided habitual High-intensity work, and survived a full local 48-month run at **68.87**, L5, Health/Dignity 10/10, final hidden risk 0.
6. **Official Round 2 and later tests:** team reported **70.73 official leaderboard score** from second submission, which is separate from the 68.87 local run. Later **Network efficiency** failed at Month 24 (21.98, capability dismissal) and **Wealth efficiency** failed at Month 3 (22.40, Health 0); each was a **single** variable-event local test, **not proof** the one-line edit caused the result. Both experiments were abandoned. The restored Round 2 working branch has no such changes.

**Key design principles:** retain short, understandable agent Skills; manage money and early Health, do not automatically chase risk-free appearance, pursue real projects without unwarranted escalation, be honest about HR warnings and reviews, avoid turning one bad simulation into a complicated stack of patches.

## How historical code is preserved

Each entry below records the historical branch **at the time this archive was made**. Its commit links are immutable snapshots. This branch's history additionally joins these old commit tips as explicit merge parents, so their original Git ancestry remains reachable from this archive even if redundant branch names are eventually pruned. **No originals were deleted when the archive was built.**

Browse a snapshot by clicking its linked commit, then browsing its files. Locally, after fetching this archive: `git show <commit-sha>:solution/skills/event-decision/SKILL.md`. For an entire old version, `git switch --detach <commit-sha>` (read-only review; return to a working branch afterwards). Avoid merging old experiments into submission branches.

### Complete historical branch snapshot index (41 refs, 40 unique tips)

#### Prototype / V1

- [`josh/strategy-v1`](https://github.com/rufusgsmith/techarena2026/commit/f501803db9e56e792999a72c662ea0f80dcfa8fd) — `f501803db9e56e792999a72c662ea0f80dcfa8fd`
- [`main`](https://github.com/rufusgsmith/techarena2026/commit/64772cae38c96f77e2bf42242a37217758396aea) — `64772cae38c96f77e2bf42242a37217758396aea`

#### V3–V4

- [`josh/strategy-v3-2`](https://github.com/rufusgsmith/techarena2026/commit/02aa18d5e10207d46ad701650fd935abfa025be6) — `02aa18d5e10207d46ad701650fd935abfa025be6`
- [`josh/strategy-v3`](https://github.com/rufusgsmith/techarena2026/commit/cb44305a4dd0d312fb1ccc860f51aa36aad0a4b2) — `cb44305a4dd0d312fb1ccc860f51aa36aad0a4b2`
- [`josh/strategy-v4-1-career-l5-by-42`](https://github.com/rufusgsmith/techarena2026/commit/688a39c7052f0dab0b110ea6a8eb0f10caf325fa) — `688a39c7052f0dab0b110ea6a8eb0f10caf325fa`
- [`josh/strategy-v4-1-career-persistent-risk`](https://github.com/rufusgsmith/techarena2026/commit/2bb7a2c998adbb346d498de316d01ea1757fa1f7) — `2bb7a2c998adbb346d498de316d01ea1757fa1f7`
- [`josh/strategy-v4-1-minimal-risk-guard`](https://github.com/rufusgsmith/techarena2026/commit/9f3c3f5e1543df44ea552f2347c5d03ab02d85e3) — `9f3c3f5e1543df44ea552f2347c5d03ab02d85e3`
- [`josh/strategy-v4-1`](https://github.com/rufusgsmith/techarena2026/commit/af840cabc3d7b6fe09253a5b9df90a681704ecd0) — `af840cabc3d7b6fe09253a5b9df90a681704ecd0`
- [`josh/strategy-v4-2`](https://github.com/rufusgsmith/techarena2026/commit/ffe806524333a1b19c30473fbf4e3db2c8551bdf) — `ffe806524333a1b19c30473fbf4e3db2c8551bdf`
- [`josh/strategy-v4-3`](https://github.com/rufusgsmith/techarena2026/commit/006f08ba460d3aa249a4d248c8a3f36a7a8d94d3) — `006f08ba460d3aa249a4d248c8a3f36a7a8d94d3`
- [`josh/strategy-v4-4`](https://github.com/rufusgsmith/techarena2026/commit/2738af01dccc8451b2a945046fc4460b519f6cb3) — `2738af01dccc8451b2a945046fc4460b519f6cb3`
- [`josh/strategy-v4-5`](https://github.com/rufusgsmith/techarena2026/commit/4d2775a9b7942198be0cb6402125345c05fba193) — `4d2775a9b7942198be0cb6402125345c05fba193`
- [`josh/strategy-v4`](https://github.com/rufusgsmith/techarena2026/commit/630d670cb615d760c520308ced4fbd0f2d0eec4f) — `630d670cb615d760c520308ced4fbd0f2d0eec4f`

#### V5

- [`josh/strategy-v5-1`](https://github.com/rufusgsmith/techarena2026/commit/2c82fb998913962a3e73bde465e0c8affbafdf3f) — `2c82fb998913962a3e73bde465e0c8affbafdf3f`
- [`josh/strategy-v5-2-recovery`](https://github.com/rufusgsmith/techarena2026/commit/261b0cde2ae040bc1b58b4d782710373309de034) — `261b0cde2ae040bc1b58b4d782710373309de034`
- [`josh/strategy-v5-3`](https://github.com/rufusgsmith/techarena2026/commit/3eac8a52fd2c3317a95b267296660f74629549cf) — `3eac8a52fd2c3317a95b267296660f74629549cf`
- [`josh/strategy-v5-4`](https://github.com/rufusgsmith/techarena2026/commit/774bbc9adf7bd51ea061c79b9f08799bb62eb49d) — `774bbc9adf7bd51ea061c79b9f08799bb62eb49d`
- [`josh/strategy-v5-5-minimal`](https://github.com/rufusgsmith/techarena2026/commit/812ed237f91e6f9051855850daac99df1c1bf896) — `812ed237f91e6f9051855850daac99df1c1bf896`
- [`josh/strategy-v5-6-minimal-growth`](https://github.com/rufusgsmith/techarena2026/commit/3c3134935a26cc51c3af227c993412ea0d5d52ca) — `3c3134935a26cc51c3af227c993412ea0d5d52ca`
- [`josh/strategy-v5-7-adaptive`](https://github.com/rufusgsmith/techarena2026/commit/f19f66e9205246045f74bf172b1893367659fe53) — `f19f66e9205246045f74bf172b1893367659fe53`
- [`josh/strategy-v5-8-marginal-value`](https://github.com/rufusgsmith/techarena2026/commit/d3de1a0fd316920dec926568ecff84aec6f33ebd) — `d3de1a0fd316920dec926568ecff84aec6f33ebd`
- [`josh/strategy-v5`](https://github.com/rufusgsmith/techarena2026/commit/cfb55fc7352209df7b9fd3873bf83b1f5c18fb4d) — `cfb55fc7352209df7b9fd3873bf83b1f5c18fb4d`

#### V6 and later risk-tuning

- [`josh/strategy-v6-1-surgical-tuning`](https://github.com/rufusgsmith/techarena2026/commit/c83dd1d766cfab5a89012c98a952fa385754e93b) — `c83dd1d766cfab5a89012c98a952fa385754e93b`
- [`josh/strategy-v6-2-health-runway`](https://github.com/rufusgsmith/techarena2026/commit/5b28c889cc997e6ca04b826331b4f82181cfe199) — `5b28c889cc997e6ca04b826331b4f82181cfe199`
- [`josh/strategy-v6-3-explicit-health-warning`](https://github.com/rufusgsmith/techarena2026/commit/02ebcb61eef66cac56f93326d181e3316106b50c) — `02ebcb61eef66cac56f93326d181e3316106b50c`
- [`josh/strategy-v6-4-event-health-guard`](https://github.com/rufusgsmith/techarena2026/commit/153b843deb09c40a90dd7f6018094aae59754e56) — `153b843deb09c40a90dd7f6018094aae59754e56`
- [`josh/strategy-v6-5-hr-warning-guard`](https://github.com/rufusgsmith/techarena2026/commit/d04b1164a60626bbc9769cc1f8199b805ffcc2ca) — `d04b1164a60626bbc9769cc1f8199b805ffcc2ca`
- [`josh/strategy-v6-6-direct-risk-mitigation`](https://github.com/rufusgsmith/techarena2026/commit/0f6b9e38f2196e599ee05468f1db546eea38492b) — `0f6b9e38f2196e599ee05468f1db546eea38492b`
- [`josh/strategy-v6-7-promotion-visibility`](https://github.com/rufusgsmith/techarena2026/commit/9ef6cf468cb6e6f2b26d67df787d415f06d6b1d6) — `9ef6cf468cb6e6f2b26d67df787d415f06d6b1d6`
- [`josh/strategy-v6-adaptive-memory`](https://github.com/rufusgsmith/techarena2026/commit/78279d72b6e2e73e103b15b20422c23b85a2e628) — `78279d72b6e2e73e103b15b20422c23b85a2e628`
- [`josh/strategy-v6-baseline-risk-guard`](https://github.com/rufusgsmith/techarena2026/commit/e210893771ff2618ead7416aa7f92202243ac925) — `e210893771ff2618ead7416aa7f92202243ac925`
- [`josh/strategy-v6-baseline-risk-health-guard`](https://github.com/rufusgsmith/techarena2026/commit/117857a8831b842820179ed112983006ba6e1bff) — `117857a8831b842820179ed112983006ba6e1bff`
- [`josh/strategy-v6-baseline-risk-health-promotion-timing`](https://github.com/rufusgsmith/techarena2026/commit/b047b6336d7cd1737229327a15300c3e94aab0ff) — `b047b6336d7cd1737229327a15300c3e94aab0ff`
- [`josh/v6-career-stagnation-switch`](https://github.com/rufusgsmith/techarena2026/commit/220b928858614d95630ff61d77eae71fbfd2c5b3) — `220b928858614d95630ff61d77eae71fbfd2c5b3`
- [`josh/v6-minor-low-health-choices`](https://github.com/rufusgsmith/techarena2026/commit/53903838eef52ba460979a592ce652410da8d2c8) — `53903838eef52ba460979a592ce652410da8d2c8`

#### Submission lineage and recent experiments

- [`josh/FINAL-RECOMMENDED`](https://github.com/rufusgsmith/techarena2026/commit/792eee3a006586c96aaa5cca68c375a667b6080a) — `792eee3a006586c96aaa5cca68c375a667b6080a`
- [`josh/experiment-network-efficiency-v1`](https://github.com/rufusgsmith/techarena2026/commit/84cc2936dd7689d25186a0d9e92cc383a56440d4) — `84cc2936dd7689d25186a0d9e92cc383a56440d4`
- [`josh/experiment-wealth-efficiency-v1`](https://github.com/rufusgsmith/techarena2026/commit/2ea9c71f8558708a5c3dac39dbe5437ec261030e) — `2ea9c71f8558708a5c3dac39dbe5437ec261030e`
- [`josh/final-evidence-backed-v4-1`](https://github.com/rufusgsmith/techarena2026/commit/cb1c9ced024065623f3d1017d09c53483a0cb318) — `cb1c9ced024065623f3d1017d09c53483a0cb318`
- [`josh/hail-mary-simple-rules`](https://github.com/rufusgsmith/techarena2026/commit/12c0c9b31651bf0c4547c2dd9286d50cc3cd69ba) — `12c0c9b31651bf0c4547c2dd9286d50cc3cd69ba`
- [`josh/simplified-rules-experiment`](https://github.com/rufusgsmith/techarena2026/commit/12c0c9b31651bf0c4547c2dd9286d50cc3cd69ba) — `12c0c9b31651bf0c4547c2dd9286d50cc3cd69ba`

## Preservation and final-submission policy

- The GitHub repository had **44 branches before creating this archive**. The archive is organisational documentation and provenance, not the latest agent.
- No existing branches are removed as part of this creation. The user should wait until after the competition before pruning old branches; deleting names is separate from preserving their commits.
- Leave `main`, official frozen and final-round working branches alone during the deadline window.
- Do not claim test outcomes for untested branches. Different simulated event sequences cannot establish one-wording-change causation.
- The repository video file is a **zero-byte placeholder**. A real playable presentation is required in the actual final upload archive.
