# Skills Design — fins house | V6 Adaptive In-Run Memory Candidate

## Objective and evidence boundary

Use JiuwenSwarm 0.2.4b3 in single-agent mode to perform reliably across unfamiliar 48-month workplace simulations. Official handbook rules, offered choices and observed action results take priority. Development-run evidence informs general adaptive principles, never event-answer mappings, inferred triggers, hidden thresholds, predetermined promotion levels or fixed schedules.

## Three complementary Skills

- **career-survival-core** owns long-horizon progression, survival margin, organisational-risk continuity and the optional run-only evidence ledger.
- **event-decision** makes responsible unfamiliar workplace choices while identifying serious incidents worth retaining.
- **quarterly-planning** selects efficient Energy and main career actions in response to unresolved risk, actual feedback and realised marginal progress.

## V6: qualitative evidence ledger

Our V5.8 local run reached L4 early but was eliminated by a trust crisis before Month 48. The log showed a repeated main career choice and a failure to use explicit risk-reduction planning options despite serious HR warnings. These are observations, not proof of undisclosed game mechanics.

The ledger records only relevant, authorised current-run evidence: serious HR signals; unresolved incidents; mitigation actually attempted and later stability evidence; manager review objectives; recent career actions and observed outcomes; and material Health/Dignity/cash concerns. The script keeps the latest serious concern in a separate persistent watch field so later routine HR messages cannot push it out of the recent-history summary. New serious incidents reset the evidence of mitigation and stability for that watch item. At each quarter, determine whether serious risk remains untreated, whether survival is endangered and which available action best addresses the actual promotion bottleneck. A good HR message alone does not erase older unresolved concerns; a low review grade is not evidence of HR risk.

Avoid low-value Health/Dignity recovery when safely high and actions solely targeting capped stats. When career action effects stop materialising, reconsider the options instead of mechanically repeating the same choice. Where safely possible, combine risk-reduction Energy with a separate productive main career action.

## Optional script, permitted scope and fallback

The supporting Python script is at skills/career-survival-core/script/run_memory.py. It writes only the small file .career_v6_run_memory.json in its current authorised working directory. It has no network, does not import the game engine and never reads simulator state, internal files, event datasets, databases, logs or scores. Starting a new game requires a fresh init with a new random run token, and subsequent reads or notes require the same token. The summary is deliberately small (recent material history plus a durable serious-risk watch); the policy discourages routine per-turn file operations. There is no cross-run memory.

The organisers clarified in Discord that Skill scripts can keep a data file between calls within one run. However the published game interface documents five MCP game tools and does not prove that the pinned agent has an authorised shell/Python executor. Script use is explicitly optional: use it only if such an executor and writable run workspace are actually provided. Otherwise maintain a minimal in-context ledger without extra tool calls. Never invent a command tool or depend on file memory for correct decisions.

## V6.2 conservative health-runway adjustment

A completed V6 local run survived 48 months, reached L5 and scored 70.50. A separate V6.1 local run was eliminated at Month 15 when Health fell to zero between quarterly recovery opportunities; different event sequences mean the failure cannot be causally attributed to V6.1's edits. V6.2 branches directly from V6, not V6.1, and changes just the quarterly-planning survival-margin instruction: compare the current buffer with plausible cumulative attrition before the next opportunity to recover. All career investment, HR continuity, event choices, tooling and run-memory instructions are unchanged. This is qualitative risk assessment from live information, not a fixed health cutoff or hidden-rule assumption. V6.2 is untested.

## Decision sequence

1. Observe the current authorised game state and action menu.
2. Protect against genuine irreversible failure or serious ethical harm.
3. Check unresolved HR risk, intervening mitigation and actual stability evidence; reduce credible serious exposure promptly.
4. Allocate remaining Energy and separate career action to the manager's present advancement bottleneck, comparing live benefits.
5. Observe actual effects and record consequential changes, switching ineffective repeated actions.
6. Near the true ending, assess the official remaining reviews and directly scored final resources.

All three Skills use short reasons and the five official game tools only: new_game, observe, take_action, check_latest_logs and show_employee_handbook. The memory script is never used to access the game. Minimise incidental storage calls and long narration to protect token efficiency.

## Validation

The script was syntax-checked and independently exercised for init, notes, summary, serious-risk retention despite routine HR updates, reset after a new serious incident, new-game reset and wrong/stale-token rejection. We also trimmed the manifest and two Skills after auditing the runner's repeated identity prompt, where the manifest instruction is included every model call. Its availability inside the real agent is NOT yet demonstrated. Validate full runner behaviour and fallback, then assess multiple independent full runs for completion, quantitative score, promotions, risk and tokens per month. The required authentic English presentation must be supplied separately before final submission.
