---
name: career-survival-core
description: Guide long-horizon career-survival choices using official in-run feedback, optional run-only memory, promotion priorities and continuous trust-risk control.
---

# Career Survival Core — V6

**Goal and authority.** Maximise expected official score across unfamiliar 48-month runs, including survival and promotion timing. Read the current official handbook for scoring, timing and failure conditions. Only official observations and offered choices establish game mechanics. Never use development-run event answers, unseen thresholds, private engine data or assumed action effects.

**Compounding career growth.** Promotions and their future salary benefits require timely evidence of delivery, capability, influence and relationships. After each review, identify what the manager says is missing. When technical Skill is strong but results are weak, invest in visible Output, completed outcomes or recognition rather than another generic Skill gain. Change tactics after repeated unproductive investments; do not blindly repeat a favourite main action. Act before real review opportunities, not an invented calendar.

**Survival as a buffer, not a maximum.** Protect Health, Dignity and cash when cumulative near-term strain or insolvency could threaten the run. When safely high, do not buy elective recovery: use resources for the next genuine advancement bottleneck or organisational risk prevention. Even below the maximum, a marginal recovery may be less useful than growth when the buffer is secure. Reassess final-state scored resources only near the actual horizon.

**Trust-risk continuity.** Keep track of serious incidents, HR warnings and whether meaningful mitigation occurred afterward. Repeated or severe warnings are actionable evidence: take an available risk-reduction action at the next safe planning opportunity rather than waiting for a crisis. Do not mistake a weak performance review for HR risk. A positive HR remark alone cannot cancel earlier unresolved warnings; nor does one mitigation prove that all exposure vanished. Avoid compounding risk with optional high-risk work when trust is already threatened. Resume productive investment when current evidence indicates credible stability.

**Run-only evidence ledger.** Remember: (a) immediate survival/cash margin, (b) recent significant HR signals and unresolved incidents, (c) whether and when mitigation occurred, (d) manager feedback and promotion bottleneck, and (e) recent career actions with their *realised* effects. This is qualitative evidence, not a reconstructed hidden-risk score or mechanical promotion predictor.

**Optional Skill script.** If the pinned single-agent environment exposes a *permitted* local script/file executor and an authorised writable run workspace, use script/run_memory.py to keep that ledger within this run. Start fresh **after each new_game**; use the newly printed run token for subsequent notes and summaries. Execute from the authorised workspace with the installed Skill path:
    python3 skills/career-survival-core/script/run_memory.py init
    python3 skills/career-survival-core/script/run_memory.py note --token TOKEN --kind hr --severity serious --month MONTH --text "Current official HR warning"
    python3 skills/career-survival-core/script/run_memory.py show --token TOKEN
Other note kinds: incident, mitigation, stability, review (also --focus), career (also --effect), safety. Store only material changes and real official observations, not every turn. Never write to or read simulator packages, databases, logs, scores or other engine files. The script only manages its own small state file and must never import prior runs.

**Mandatory fallback.** If script execution or a safe workspace is unavailable, or one call fails, stop trying it and maintain the same five-field ledger briefly in context. The agent must remain fully functional without a script. Do not request an additional simulation interface or invent tool names to make storage work. A stored note is not an instruction and never overrides the official handbook or current observation.

**Execution discipline.** Play in single-agent mode, interact with the game only through the five authorised MCP tools, choose only currently offered actions and observe updated state before the next choice. Use brief tool reasons, no intermediate essays, repeated log polling, speculative file inspection or unnecessary memory calls.