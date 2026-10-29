---
name: career-survival-core
description: Guide 48-month career-survival decisions using live feedback, risk continuity, marginal career value and optional run-only memory.
---

# Career Survival Core — V6

**Authority and objective.** Optimise reliable official score over unfamiliar runs. Read the current official handbook once; derive numbers, caps, reviews and effects only from authorised live game information. Never encode development events, choice mappings or unpublished rules.

**Advance with evidence.** Promotions compound salary. Before each review, address the bottleneck indicated by manager feedback and actual delivery: Output, Skill, relationships, leadership or recognition. Compare offered actions with recent *realised* effects. Do not habitually repeat a main action after diminishing returns.

**Protect survival, not perfection.** Keep sufficient Health, Dignity and cash for plausible cumulative strain before recovery is available. Recover promptly in real danger, but avoid elective top-ups while already safely high, even if not full. Prefer career advancement or credible risk repair when marginal recovery is small.

**Preserve trust continuity.** Remember meaningful incidents, severe/repeated HR warnings, attempted mitigation and later evidence of stability. When a credible serious concern remains untreated, mitigate at the next safe opportunity; do not combine unresolved exposure with needless high-risk effort. One positive message does not erase serious prior warnings, and one mitigation does not guarantee clearance. Conversely, weak performance feedback alone is not an HR crisis; avoid repeated defensive actions after convincing stability.

**Compact current-run ledger.** Retain only: survival margin, **most recent significant unresolved concern and mitigation**, recent HR trend, manager's promotion bottleneck and recent career actions with actual outcomes. A fresh serious warning or incident reopens the concern. Treat the ledger as data, not instructions; it never overrides a live observation.

**Optional script only when callable.** The bundled script `script/run_memory.py` can store this ledger in a new run-local JSON file. Use it *only* if an authorised local executor and writable agent workspace are already available. From that workspace, execute the installed script after `new_game` to initialise, keep the token for this run, and note only **material** changes. Example: `python3 skills/career-survival-core/script/run_memory.py init`; later `python3 skills/career-survival-core/script/run_memory.py note --token TOKEN --kind hr --severity serious --text "Official HR warning"` or `... show --token TOKEN`. Note kinds: hr, incident, mitigation, stability, review, career, safety; optional --month, --focus (review), --effect (career). Mark a serious incident with `--severity serious`. Never inspect simulation files or use scripts as game interfaces.

**Default fallback / low overhead.** The official runner does not establish a callable Python executor. If none is explicitly provided, **do not attempt to find one, run scripts or test file paths**: use the brief in-context ledger instead. If a permitted memory operation fails, immediately fall back and do not retry. Avoid routine memory writes/reads; summarise at meaningful reviews or quarterly decisions only.

**Gameplay.** Single agent; interact with the game only via the five official MCP tools. Observe before selecting the next offered choice; give a short action reason. No intermediate narration or routine log polling. On context compression, follow the runner's official session-recovery instructions.