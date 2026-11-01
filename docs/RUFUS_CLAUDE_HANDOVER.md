# Full project handover — Josh → Rufus (and Claude)

> **Status update (1 November 2026):** This strategy is identified by Josh as the **second official TechArena submission (Round 2)**. Its frozen archive branch is `josh/OFFICIAL-SUBMISSION-2-FROZEN`, copied from `josh/FINAL-RECOMMENDED` without changing agent files. The references below to a "final recommendation" describe the 30 October handover, not permission to overwrite this submitted baseline. Future efficiency work requires a new branch.
> **Current experiment (1 November 2026):** This branch, `josh/experiment-network-efficiency-v1`, changes one quarterly reporting instruction after the frozen Round 2 baseline. It is **untested**. The current `solution/README.md`, `solution/design/` reports, and `docs/RUN_AND_SUBMISSION.md` supersede this historical handover for final-round candidate selection and packaging. Do not change the frozen submission.

**Date:** 30 October 2026  
**Repository:** `rufusgsmith/techarena2026` (private)  
**Recommended branch:** **`josh/FINAL-RECOMMENDED`**  
**Source of tested strategy:** `josh/final-evidence-backed-v4-1`, based on `josh/strategy-v4-1`  
**Status:** Josh's **final candidate for now**. Rufus can take over review, submission and any future experiments. **Do not interpret this handover as permission to silently replace the strategy.**

## 0. Read this before editing anything

This was an intensive, iterative project with many turns, branches, partial simulations, completed evaluations and genuine disappointments. Josh and the assistant spent roughly two days iterating, with Josh estimating about **$25 in testing credits** spent over the process. The objective finally changed from "squeeze out the highest possible single score" to **"retain near-70 quality while avoiding a catastrophic run"**, because one catastrophic evaluation would be undesirable. **Important official-rule clarification (checked 30 October 2026): TechArena has three SUBMISSION ROUNDS, and the highest officially awarded score across those rounds counts. This does not establish that any individual submission is scored by averaging three simulator runs.** Josh's risk-conscious preference remains valid as a design choice, but should not be mistaken for a verified competition scoring formula.

**What is established:** one complete **68.87/100** run of the final policy reached **L5**, completed all 48 months, ended at **Health 10, Dignity 10, Skill 108, Network 37, Output 30, Wealth 36.8 and final hidden risk 0**, and recorded **no old-landmines explosions**. The agent's logged decisions included **Apply for a key project in all 16 quarters**, **no High-intensity work**, **5 Defuse legacy risk** choices, **6 Health recovery**, **11 Network maintenance**, and **21 Prepare report materials**. This result is excellent evidence that the policy *can* succeed.

**What is not established:** we have **not** observed multiple independent complete runs of this precise final version, nor established a failure rate or expected score. Treat "probably most consistent" and "realistically near 70" as **Josh's reasoned preference**, supported by its balanced behaviour, **not a guaranteed statistical property**. Early Health *did* reach **2** and later recover; HR *did* issue severe warnings at times. This is a *resilient*, not invulnerable, run.

**Non-negotiable preservation rule:** Keep the tested `solution/` tree unchanged on the FINAL branch. Historical `solution/README.md` and `solution/design/` reports document the earlier moment when V4.1 was untested. They are retained as provenance; this `docs/` handover is the current overview. Do not put lengthy background material into any agent SKILL.md.

## 1. What we built and what the challenge tests

This is Huawei TechArena's **Career Survival Agent** submission, team **fins house**, originally built by Josh with collaborator Rufus. It uses **one agent**, not a swarm of simultaneous decision-makers, implemented using the approved JiuwenSwarm environment and the organiser-designated DeepSeek-family model during local simulations. The game follows **48 simulated months** of a product-engineering career. Monthly story choices impact visible stats and future consequences. **Every three months**, there are **up to three Energy points** and a **separate** main career action; **every six months**, the manager conducts a review that can award a bonus and promotion.

Official interaction is restricted to five game MCP tools: `new_game`, `observe`, `take_action`, `check_latest_logs`, `show_employee_handbook`. The agent must take a choice *currently offered* by the game, observe again, and finish the full game. The outcome includes career level, Wealth, Health + Dignity, Skill, risk control, and workplace Network. **HiddenRisk is not simply another visible stat.** A seemingly strong L4 employee with Health 10 can still accumulate dangerous organisational risk.

Architecture retained in all strong recent versions:
- **`career-survival-core`**: start once, observe/action loop, financial and capacity protection, continuity of HR warnings, review feedback, long-term development.
- **`event-decision`**: pick among actual monthly workplace-event options with professional integrity, fairness, cost awareness, sustainable commitments and contextual judgment. No memorised event-to-answer table.
- **`quarterly-planning`**: choose useful Energy allocations, and separately choose the main career action.
- **`manifest.json`**: identify single-agent submission and initial instructions.

The official gameplay tool interface and public handbook—not reconstructed hidden rules—remain the source of truth. We did **not** rely on reading hidden simulation internals, unpublished thresholds or event databases.

## 2. How we got here: complete chronological development narrative

### Preliminary prototype and original V1 / main

The early proposal used two Skills (`career-strategy` for quarters and `event-decisions` for stories) plus a preliminary manifest and design notes. The initial three-Skill `main` version expanded into core/event/quarterly and introduced a clear loop, the idea of checking stats before acting, and `Act / Watch / Safe` categories. These were useful foundations but the rigid categorisation often made one falling stat dominate everything: refusing sensible opportunities, selecting a recovery or relationship-repair main action when a project would have advanced the career, and comparing Skill/Network/Output by raw numbers despite differing scales. Its "repair first" instinct was too absolute. Main remains historical and is **not** the final tested candidate.

### Josh's V1 branch (three-Skill V2 iteration)

`josh/strategy-v1` preserved the official-tool loop while replacing fixed repair triggers with contextual `Act / Watch / Stable` assessment and more proportional trade-offs. It considered affordability, continuing work obligations, reviews and HR warnings. An observed V2 test was **interrupted near Month 13**, L2 with C/C reviews and Health briefly 2. It was **not a completed 48-month score**. Lesson: move away from mechanical triggers, but keep enough health and career momentum.

### V3, V3.1, V3.2

- **V3:** improved the distinction between *actual delivered results* and merely reporting activity, and treated bad reviews as a career problem rather than automatically an HR disaster. An interrupted test reached **L4 around Month 24**, with C/B/B/B reviews, but serious Health/HR warnings. Lesson: early promotion could be rapid; unmanaged wear and accumulated risk were still hazards.
- **V3.1:** completed **48/48**, **51.95/100**, final **L4**, Wealth **21.3**, Skill **77**, Network **36**, Health/Dignity **10/10**. It kept surviving but lacked top-tier career progression. The historical report records eight report/showcase main actions and repeated High-intensity effort; output publicity didn't create enough new high-impact results. A **landmine explosion around Month 41** occurred without instant elimination. This is direct evidence that *one explosion can be survivable*—but costly.
- **V3.2** (`josh/strategy-v3-2`): reduced text and discouraged merely re-reporting old achievements. The short run was **eliminated around Month 8**, **21.68/100**, with an explicit **empty-wallet** failure after weak financial continuity. A seemingly minor optional expense while Wealth was fragile contributed to the vulnerability; the exact single-event cause is not established. **Lesson:** simplification alone is not success; essential solvency checks must survive condensation.

### V4, V4.1 — our first proven strong foundation

- **V4** (`josh/strategy-v4`) restored money, capacity and trust safeguards but retained outcome-oriented career planning. **48/48, 66.02/100, L5, Health/Dignity 10/10, Wealth 33.4, Skill 108, Network 37.** It used **Apply for a key project in 15/16 quarters** and High-intensity work **10 times**. Early optional spending exposed cash vulnerability; Network was relatively modest.
- **V4.1** (`josh/strategy-v4-1`) refined spending, professional relationships, less mindless repetition, and comparison of options. A later fully completed run reached **72.00/100**, L5 by **Month 42**, Health/Dignity 10/10, Skill about **119**, Network about **51**, Wealth about **34.5**, and a **10/10 risk-control contribution** per the team's run audit. This remains our *highest reported single-run score* from these experiments. The full raw transcript is not preserved here for every detailed action claim; do not invent additional counts.
- `josh/strategy-v4-2`, `v4-3`, `v4-4`: experimented with turning manager criticism into more verifiable results, comparing choices and tightening phrasing. `v4-5`: introduced a more explicit HR risk gate, distinguishing Health/Dignity from organisational risk. These were useful research branches, **not** established replacements for the proven V4.1. Don't infer a run score from a branch name.

### V5 family — extensive risk management, safety and optimization experiments

This was the broadest exploratory family. The recurring question was: *How do we prevent the invisible HR risk counter from ruining an otherwise strong run?*

- `v5` and `v5-1`: detailed multi-stage risk classifications (serious/developing/stable), an internal four-field ledger, rules about reserving 2 Energy for Defuse, and comparisons of career actions. The reasoning was comprehensive but long and often caused confusion or competing priorities. One insight was valuable: **Defuse consumes Energy, NOT the main career action**.
- `v5-2-recovery`: responded to stagnation and poor reviews with more explicit urgency; cautioned against repeating project actions without results. This made conceptual sense, but across experiments could overcorrect into abandoning the productive main action.
- **`v5-3`**: an important independently successful full run, reported **70.33/100**, reached **L5** and ended with very low risk. Its Skills added Health safety thresholds, early Defuse for warning patterns, and a key-project default when safe. Historical comparison counted **15/16 key-project main actions** and no logged landmine explosion. This success did not imply all Health-threshold policies were safe in every sequence.
- `v5-4`: marginal-return checks and promotion timing, to avoid repeatedly boosting capped stats.
- `v5-5-minimal`, `v5-6-minimal-growth`: deliberately extremely short instructions (one quarterly file only ~47 words on one branch, another ~122). **Shorter does not mean better**; removing the important trade-off and decision continuity risked losing the basis of prior success.
- `v5-7-adaptive`, `v5-8-marginal-value`: focused on actual realised marginal gains, not nominal effects. Useful caution: the last Energy point on an action that no longer improves a visible stat can be wasted; but excessive audits and special cases can distract the smaller model from the essential loop.

**Important:** Not every V5 branch received a verified 48-month test. Many experimental failures were *run-specific*, not isolated causal proof about a single sentence.

### V6 family — attempt to make the agent smarter, often made it too busy

- `v6-adaptive-memory`: added a compact risk/review/result memory ledger and an *optional* local `run_memory.py` helper for authorised environments. In practice the official runner did not guarantee an accessible local executor for this helper; the instructions correctly required fallback to in-context memory, but the optional pathway added complexity and tokens. **This is not a required part of the final strategy.**
- **Completed V6 run: 70.50/100**, L5 by **Month 42**, Health/Dignity 10/10, Skill **111**, Network **54**, Wealth **38.5**, risk-control **8/10** (final raw risk 2). Its full available transcript contained **zero "old landmines" explosions** despite serious HR warnings, **16/16 key-project main actions**, **2 Defuse** and **6 High-intensity work** choices. This proves high scores can arise from a different Energy pattern while keeping the main project lever consistent.
- Experimental V6 branches `v6-1-surgical-tuning`, `v6-2-health-runway`, `v6-3-explicit-health-warning`, `v6-4-event-health-guard`, `v6-5-hr-warning-guard`, `v6-6-direct-risk-mitigation`, `v6-7-promotion-visibility` and `v6-baseline-risk-*` each addressed one perceived weakness. Parallel `v6-career-stagnation-switch` and `v6-minor-low-health-choices` also explored response behaviour. They were useful explorations but produced mixed outcomes and should **not** be presented as a validated better successor.
- Some actual runs were catastrophically eliminated **at Month 9 or 15 with Health 0**, e.g. observed scores **23.99**, **26.99** and **22.34**. Other runs finished but with weaker scores, including **52.87** and **58.08**. One 52.87 run survived a landmine explosion at Month 8 and ultimately reached L5, demonstrating that a single explosion is not an automatic game-over. The 58.08 run completed with L4, showing survival alone is not enough.
- **Core lesson:** instructing the model to "recover if prudent", "remember each warning", "audit marginal values", "switch career action on stagnation", "track an internal ledger", and "maintain ideal stats" simultaneously can cause conflicting interpretations. **Do not add more complexity simply because a run failed.**

### Career-focused V4.1 variants — the wrong sort of "fix"

- `josh/strategy-v4-1-career-l5-by-42`: explicit acceleration towards L5. A completed career-focused run served as a strong comparison (L3 at Month 18, B review, healthy promotion momentum); the overall 72 result belongs to the V4.1 family, but avoid conflating every branch/run without its log.
- `josh/strategy-v4-1-minimal-risk-guard`: small additive risk wording.
- `josh/strategy-v4-1-career-persistent-risk`: strengthened the instruction to treat accumulating HR warnings as unresolved even when visible stats look good. The model **still** chose High-intensity work under warnings, chose another key project through escalating danger, and triggered a landmine explosion **by Month 18**; at that point it was only **L2** with a C review. "Prioritise proportionate risk reduction" was too ambiguous for the model as written. The attempt was abandoned.

### Simplified-rules experiment: shorter instructions, but too defensive

Josh correctly challenged whether our long, multi-comma prompts had overcomplicated choices for the actual, relatively small agent model. We made `josh/simplified-rules-experiment` from the career-focused V4.1 family. Three Skill files went from approximately **1,128 words to 454**, and the manifest became more direct. It issued explicit rules: recover Health at low values, Defuse serious/repeated HR, avoid High-intensity work at low Health or high risk, and choose **Lay low** when danger remained serious.

The early result appeared promising: **L3 at Month 18, B review, Health 9, Dignity 9, HR positive**—matching our career-focused benchmark on promotion timing. But a Month 18 High-intensity action was followed by escalating HR at Months 19–21 and an **old-landmines explosion at Month 21**, dropping Output sharply (about **16 → 6**). The agent then appropriately spent Energy on **Defuse**, but **also chose Lay low and reduce risk for its *separate main action***. By Month 24 it had a **D review** and remained L3. It had reduced risk by giving up career progress.

**Key conceptual breakthrough:** the goal is not to make every adverse HR message disappear at all costs. An explosion is costly, but not automatic elimination; what matters is completing 48 months, securing promotion, protecting visible resources and preventing repeated catastrophic setbacks. Above all, **mitigating risk via Energy should not routinely replace the project's main action**.

### Final evidence-backed V4.1 — selected, validated once, frozen

We reset to **the actual `josh/strategy-v4-1` baseline**, leaving its tested core, event-decision Skill and manifest untouched. We changed **only six targeted lines** in the quarterly-planning Skill: 
1. Treat recurring HR warning/promotional friction as an opportunity for **preventive Defuse** with Energy.
2. Make **High-intensity work rare** because it drains Health/Dignity and raises hidden risk.
3. Explicitly say Defuse's invisible benefit may be worthwhile **without giving up the main action**.
4. Make **Apply for a key project the default main action when offered and feasible**.
5. Restrict **Lay low** to truly acute danger not adequately handled through Energy and normal professional judgement.
6. Rebuild Output after setbacks and pursue career advancement without giving up momentum.

The branch `josh/final-evidence-backed-v4-1` produced a completed **68.87/100** run. We then copied **that exact tested submission** into this unmistakably labelled documentation-only branch **`josh/FINAL-RECOMMENDED`**. We made no new tactical agent modifications or new simulator runs during the handover.

## 3. The scores and what they do / don't tell us

| Version / run | Completed? | Result | Interpretation |
|---|---|---:|---|
| V2 interrupted | Not complete | L2 at ~M13 | No legitimate 48-month score |
| V3 interrupted | Not complete | L4 at ~M24 | Promising progress, not final |
| V3.1 | Yes | **51.95**, L4 | Survived but lost progression; one landmine crisis was survived |
| V3.2 | No, eliminated M8 | **21.68** | Financial safety regression |
| Original V4 | Yes | **66.02**, L5 | Strong base; more High-intensity decisions |
| V4.1 earlier best | Yes (per historical audit) | **72.00**, L5 | Highest reported single run |
| V5.3 | Yes (per historical audit) | **70.33**, L5 | Validated another broad approach |
| V6 best | Yes, raw full log reviewed | **70.50**, L5 | Strong Network and Skill, risk 2 |
| Other completed V6 | Yes | **52.87** / **58.08** | Cost of bad risk/career trade-offs |
| Various short V6 tests | No | **22.34**, **23.99**, **26.99**, etc. | Health 0 elimination |
| Simplified-rules experiment | Continued to M24, no complete score supplied | L3, D review | Overly defensive after a bomb |
| **Final evidence-backed V4.1** | **Yes, raw full log** | **68.87**, L5 | **Recommended for now**; ending risk 0, no explosion |

Scores are emulator-run observations, **not official competition leaderboard results**. Different event sequences and state histories limit causal inference. Not every branch has a traceable, full score report preserved in the repo.

**Final result category contributions:** Career level **15/30**, Wealth **9.2/20**, Health+Dignity **15/15**, Skill **13.5/15**, risk control **10/10**, Network **6.17/10**. Wealth raw **36.8** (final printed visible Wealth rounds to 36), Skill **108**, Network **37**, Output **30**. Final Health/Dignity 10/10.

**Known weakness:** Network 37 earned 6.17/10; V6's Network 54 earned 9/10. Final candidate was not highest at raw Skill or Network. No reason to compromise survivability or the whole behaviour just to chase that extra 2–3 points without repeated evidence.

## 4. The exact behaviour to preserve

**Career and earnings**
- Reviews and promotion compound later salary and Wealth. The main career action is a separately allocated resource.
- Across top completed runs, **Apply for a key project** appeared in **15–16 of 16 quarters**. In the final run, **16/16**. This grows actual Skill, Network and Output. Take a different main action only for a concrete, better need.
- **Prepare report materials** (1 Energy) can make legitimate Output visible but must not be mistaken for creating a career main action.
- A C/D review is a **performance signal**, not by itself proof of HiddenRisk. Ask what outcome the manager wants; build tangible delivery.
- One A review does **not** guarantee promotion that same month. In the final run, L4 persisted through Month 42 despite an A review; **L5 arrived at Month 48**.

**Health, dignity, money**
- Health=0 ends a run; serious Health warnings can accumulate during ordinary story events **between quarterly recovery opportunities**. The final run experienced Health as low as 2 around Month 5, then recovered and finished at 10; do **not** write "never dangerously low".
- Recovery is a survival tool, not a default maximisation task when already healthy. A specific Health threshold was tested in some V5 experiments but is **not** a verified published threshold.
- Wealth can collapse from avoidable small personal expenses before promotion income arrives. Check affordability and future obligations when Wealth is 1–2.
- Dignity and Network matter separately; ethical choices can have unpleasant political consequences despite being the right professional response.

**HR and hidden risk**
- HR phrases such as "risks have piled up", "you're on your own", and "everything buried is about to go off" deserve attention; they do not disclose the exact HiddenRisk count.
- One smiling HR message is insufficient proof that unresolved risk vanished. But panic after every mild warning is counterproductive.
- **Defuse legacy risk** costs **2 Energy** and lowers hidden risk. It can be paired with a useful one-point action and **a separate key-project main action**.
- **High-intensity work** explicitly adds hidden risk and drains visible well-being; avoid it as a routine Output patch. Final run chose it **zero times**.
- **Lay low** can reduce danger, but making it the automatic response to serious warnings sacrifices a major career lever. Reserve it for exceptional acute danger where risk mitigation alone is not enough.
- An old-landmines explosion can cost roughly half a year's Output and degrade performance; *not automatically eliminated*, but costly. Prevent early where possible and manage the aftermath rationally.
- Final run had **severe warnings**, but ended at risk 0 and **without the explosion event**. That is the evidence for endorsing its risk posture.

**Keep the agent cognitively light**
- One agent, three phase-specific Skills, one short decision reason, no repetitive narration.
- No event-answer memorisation, hidden-mechanics guessing, excessive nested conditions, giant decision ledger, or optional local-memory tool if the environment does not expose one.
- The **tested final quarterly Skill has ~612 words**, not the 189-word simplified-rules experiment version. The lesson is **clear prioritisation over sheer brevity**.
- Preserve the strategy that generated results rather than moving every time a run has a bad month.

## 5. Why Josh is handing this off

Josh is travelling to **Warwick** and stepping back from active iteration. Rufus will use Claude to understand the code, rationale and branch history and manage the remaining submission work. **Josh's final preference is the tested `josh/FINAL-RECOMMENDED` branch, even though it scored 68.87 rather than the highest one-off 72.00.** He prefers the observed combination of career progress, controlled risk, lack of HR explosions, and full survival. That preference reflects a risk-conscious approach to unseen scenarios, not a claim that official scoring averages three runs. **The actual published leaderboard uses each team's highest officially awarded score across the three submission rounds.** The project is not a claim that this agent is provably the most consistent.

## 6. What Rufus / Claude should do next — and what NOT to do

**First task:** Review this document and `docs/BRANCH_EXPERIMENT_LEDGER.md`; check out `josh/FINAL-RECOMMENDED`; inspect the actual three Skills and manifest; compare file hashes to the tested branch. **Do not edit immediately.**

**Second task:** Ensure `solution/presentation.mp4` is a *real*, authentic video satisfying current competition requirements. The repository placeholder or empty file is not the deliverable. Inspect the current official challenge instructions and exact submission structure before packaging. Historical submissions included an initial rejection for incorrect format and a later near-deadline resubmission; presentation/packaging details therefore deserve careful verification.

**Third task:** If budget and time permit, run the *same exact final version* 2–3 more times and record all endings: this would actually test the consistency hypothesis. Judge **mean and worst case**, elimination rate, grade/promotion timing, HR bombs, final risk, total token cost. **No extra tests are mandatory for Josh's freeze decision**, and do not start unapproved expensive experiments.

**Fourth task:** If improving anything, create an independent named experiment branch. Record exact changes and run comparisons, including failures. A new variant replaces the final choice only if it **demonstrably improves multi-run reliability or value**. Keep one immutable known-good checkpoint.

**Never:** silently change the final recommendation, merge unrelated research branches, equate all HR warnings with imminent firing, assume running an empty `presentation.mp4` is submission-ready, or rewrite the stable submission Skills to "explain" the history. The handover documents belong **outside** the agent's runtime Skills.

## 7. Provenance and reading order

- [Repository entry point](../README.md).
- [Experiment / branch ledger](BRANCH_EXPERIMENT_LEDGER.md): links and differences across versions; marks unverified results.
- [Run and submission guide](RUN_AND_SUBMISSION.md): exact handover commands and checklists.
- `solution/design/skills_design.md` and `solution/design/decision_report.md`: earlier V4.1-era historical reports, before final tests.
- Original baseline `josh/strategy-v4-1`.
- Tested exact strategy `josh/final-evidence-backed-v4-1`.
- Recommended documentation branch `josh/FINAL-RECOMMENDED`.

**Final message to Claude:** Your job is not to find a more complicated strategy. Your job is to understand the existing proven strategy, help Rufus submit it correctly, and preserve the option to evaluate *isolated* changes later. The selected version is Josh's final recommendation as of 30 October 2026, **not a new experiment to rewrite by default**.
