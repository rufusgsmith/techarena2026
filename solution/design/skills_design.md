# V4.4 Skills design — fins house

## Objective and architecture

One JiuwenSwarm agent navigates 48 months using the five designated game MCP tools: `new_game`, `observe`, `take_action`, `check_latest_logs`, `show_employee_handbook`. The model makes contextual decisions based on the handbook, current observed options, visible statistics, work obligations and review feedback.

The solution keeps **three complementary Skills**, rather than one long instruction or multiple agents:

1. **Core:** owns the tool loop and carries four compact concerns between decisions: money, capacity, trust and career progression.
2. **Event decision:** applies professional judgement to specific workplace choices, including immediate affordability and continuing obligations.
3. **Quarterly planning:** uses up to 3 Energy and a separate main action to resolve the most consequential current constraints and develop meaningful work.

This separation reduces repeated rules: event choices do not need the quarterly menu, and quarterly plans do not repeat routine event etiquette.

## Lessons inherited from GitHub versions

The accessible original Rufus v1 three-Skill version established a clear loop, but some strategies treated consecutive declines, raw Skill/Network/Output magnitudes or calendar-based risk mitigation too mechanically. Josh's early two-Skill revisions and v2 three-Skill branch improved contextual trade-offs, especially financial vulnerability, dynamic Energy allocation and recovery without refusing all opportunities.

V3 separated **performance feedback** from safety: a healthy employee can still be underperforming. It reached L4 by month 24 in an interrupted local test, but needed better handling of workload and HR warnings. V3.1 strengthened those concerns and completed the entire game. V3.2 shortened the Skills and focused on new achievements rather than repeated reporting. Its early elimination showed that the concise core dropped too much emphasis on financial continuity.

V4 retains the compact structure and outcome-led thinking of v3.2 while restoring the full range of long-term viability checks and the performance-feedback continuity of v2/v3.

## How decisions are selected

For each offered choice, assess in order:

1. Is there a serious immediate or accumulated threat to employment, solvency, wellbeing or professional trust?
2. What are the expected continuing workload and expense consequences?
3. What tangible contribution, technical capability or relationship improvement can realistically follow?
4. Does this address actual current needs and formal manager feedback?

Urgent vulnerabilities warrant proportionate intervention; temporary manageable costs are acceptable where the professional benefit is compelling. Wealth is explicitly monitored because quarterly actions do not directly repair it. Skill, Network and Output are evaluated by their separate trajectories and feedback, not compared by raw value.

Quarterly decisions first identify the likely *bottleneck*: insufficient delivered results, lacking opportunity or capabilities, resource constraints, insufficient recognition, strained relationships or accumulated risk. Reporting actual achievements is different from creating them. High-intensity work has published Health and Dignity costs and is best reserved for situations where extra output serves a concrete delivery need.

## Token discipline and limitations

Only short decision notes are necessary for the game tool. The agent avoids repeated narration, reloading unchanged Skills, reproducing option menus and revisiting old events without a current need. The completed v3.1 test used 61.35M tokens, 99.76% of them input; the v3.2 short test used 3.29M over eight months; V4 used 48.93M over 48 months. A short run cannot establish full-horizon token efficiency, and the precise role of accumulated conversation context has not been isolated.

The Skills contain no fixed answers to named events or guessed failure thresholds. We consulted public-facing documentation, GitHub strategy revisions and **our own observed run outputs only**. We did not inspect or model internal simulator implementation or private game states. V4.1 is our strongest completed-run benchmark; V4.3 is an interrupted-run comparison and V4.4 is untested.

## Completed V4 evidence and V4.1 refinements

V4 completed 48 months at **L5** and scored **66.02/100**, with Wealth 33.4, Skill 108, Network 37, Health/Dignity 10/10, risk-control contribution 8/10 and **48,926,209 tokens**. Reviews were C/B/B/B/B/B/A/A. In this run it chose **Apply for a key project in 15/16 quarters** and High-intensity work in ten. Network earned 6.17/10 points while Skill earned 13.5/15. An early optional personal expense with Wealth 1 was followed by Wealth dropping to zero.

V4.1 does **not** replace the successful overall strategy. It improves the affordability check for small discretionary costs; recognises that advanced roles also need relationships and collaboration; and explicitly compares another career action before habitually adding a project. Network maintenance costs 1 Energy under the public rules and may usefully complement delivery. No fixed action frequency, score trigger or event-specific answer is prescribed.

V4.4 loads all three Skills before gameplay and keeps event and quarterly guidance phase-specific. It uses the completed V4.1 run as its main benchmark and the partial V4.3 run as evidence about startup reliability and verbosity, not as a source of fixed game responses.

## Completed-run evidence and V4.4 synthesis

V4.1 completed all 48 months at L5 with **72.00/100**, Wealth 34.5, Skill 119, Network 51, final Health/Dignity 10/10 and full risk-control credit. It used **42,277,925 tokens** (42,209,368 input; 68,557 output), or about **880,790 per month**. Under the published token-efficiency formula, that would earn approximately **84.77/100** for this individual completed run. Most consumption was input context, so a short Skill alone cannot guarantee savings.

V4.3 was interrupted in month 41 at L4, Health 9, Dignity 10, Skill 95, Network 36, Output 26 and Wealth 22. V4.1 at its month-41 snapshot was L4, Health 9, Dignity 10, Skill 98, Network 35, Output 26 and Wealth 24. Its three Skills were all loaded at startup and the partial run recorded no rejected game action. V4.3's transcript was approximately 234,646 characters / 37,963 words, whereas V4.1's *complete* transcript was about 142,914 characters / 23,182 words. The interrupted V4.3 ZIP has no official token-usage total, so its actual token spending and final score cannot be asserted.

The two runs had different circumstances and varied energy allocations; action counts do not prove optimal choices or causal effects. V4.4 therefore retains V4.1's contextual trade-offs rather than prescribing action quotas, while adopting V4.3's mandatory one-time Skill loading and universal published Energy-cost check. It turns specific review feedback into sustained delivered work and discourages unproductive narration. The three agent Skills remain compact and include no named-event answers, unpublished score thresholds, memorised outcomes or fixed action sequences.
