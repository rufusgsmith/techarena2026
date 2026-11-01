# Skills Design — Career Survival Agent | fins house

**Updated 1 November 2026.** This document covers the current final-round candidate, **josh/experiment-network-efficiency-v1**. It is a one-line experiment based on the **frozen second official submission**, not a newly validated scoring result.

## Architecture and tool interaction

We use **one agent**, three phase-specific Skills, and the organiser-specified MCP tools: **new_game**, **observe**, **take_action**, **check_latest_logs**, **show_employee_handbook**. The agent reads the handbook when useful, starts one game, observes the live state, chooses an *offered* action, acts with a short reason, re-observes, and continues through the 48-month career. Logs are queried only to resolve consequential uncertainty rather than for repetitive narration.

The three Skills are:

| Skill | Responsibility | Deliberate boundary |
| --- | --- | --- |
| career-survival-core | Own tool loop and maintain cash, capacity, trust and career context | Does not memorize individual event answers |
| event-decision | Choose proportionate responses to monthly workplace stories | Does not prescribe a quarterly schedule |
| quarterly-planning | Spend up to 3 Energy and choose the separate main action | Does not automatically trade the main career action for risk mitigation |

Keeping the instructions compact helps the agent attend to the observed choices without an elaborate policy tree or optional scripts it may not be able to run.

## Practical policy

**Financial safety:** Weigh immediate and ongoing costs; when reserves are fragile, avoid optional spending merely to buy goodwill. Quarterly Energy has no published direct Wealth repair.

**Capacity:** Consider current Health/Dignity *and* workload or commitments already accepted. Recover when genuinely strained; do not waste actions filling already healthy or capped stats.

**Workplace risk:** Treat repeated or serious HR warnings as relevant even when visible stats look good. **Defuse legacy risk** spends quarterly Energy; it does not consume the separate main career action. Avoid reflexively choosing **Lay low** for ordinary warnings, while retaining it for genuine acute danger.

**Career progress:** Prefer feasible key projects where they create real Output, Skill and Network; reconsider after specific review feedback, delivery blockers or changing needs. Reporting completed results matters but cannot replace doing the work. High-intensity work is a rare exception because it may increase hidden risk and strain wellbeing.

## Energy choice and the single experimental adjustment

Quarterly Energy is limited and unused Energy expires, but using points merely to use them is not beneficial. Available choices can include Health or Mental recovery, Defuse, Skill learning, Network maintenance and Prepare report materials. The main career action remains distinct.

The **only agent edit from frozen Round 2** is one sentence in **quarterly-planning/SKILL.md**:

> **Prepare report materials (1):** Document meaningful results for reviews; once adequately documented, prefer Network maintenance if Health and HR are stable.

This replaces a less explicit warning against redundant reporting. It does **not** impose a fixed Network threshold, require networking every quarter, prohibit reporting, or overrule Health/HR safeguards. The purpose is to improve marginal Energy use without adding a complicated rule.

## Why this design emerged

Earlier versions sometimes over-favoured reporting, spending, or intense work; abbreviated versions could lose financial safeguards. More elaborate risk taxonomies, memory rules and rigid promotion targets added overhead and sometimes caused the agent to abandon opportunities or mis-handle dangerous scenarios. The strong completed runs commonly selected key projects in 15–16 of 16 quarters while handling HR risk through separate Energy choices.

The team preserved a tested **68.87/100** Round 2 baseline local run (48 months, L5, final Health/Dignity 10/10 and hidden risk 0), and later received **70.73** on the competition scoreboard. These are **different observations**, not two evaluations of this new experimental branch.

## Validation scope and limitations

The current Network-efficiency change **has not yet been run**. It could reduce useful reporting and worsen review timing; higher Network or an improved overall score must be measured, not assumed. The game can produce different event sequences; one favourable run is not proof of robustness. We did not inspect or reverse-engineer private event datasets, internal game code or hidden evaluation thresholds. We deliberately avoid fixed choices for named events.

For detailed observations and the experiment's acceptance criteria, see **decision_report.md**. The actual runtime behaviour comes from **manifest.json** and the three Skills, not these explanatory documents.
