# Skills design

## Goal and operating environment

We use one JiuwenSwarm 0.2.4b3 agent, with the competition's designated model and official five-tool MCP game interface, to complete a 48-month simulated career. Choices have immediate and potentially delayed effects. Our design therefore prioritises sustained survival and career development over maximising any single short-term statistic.

The participation runner provides the game loop and makes the installed Skills available to the agent. The manifest provides a short common instruction; the two Skills provide phase-specific decision guidance. We do not introduce an external game-playing process, multi-agent coordination, or custom access to the simulation state.

## Responsibilities of the two Skills

### 1. event-decisions: monthly workplace story events

The event-decisions Skill is used whenever the current observation presents a workplace situation with selectable responses. It instructs the agent to read every offered option, assess current vulnerabilities, identify credible short- and long-term consequences, compare trade-offs, and choose one valid option.

This Skill considers current Health, Dignity, Wealth, Skill, Network, Output, career level, warnings, the narrative context and pending commitments. It gives priority to survival and serious professional risk while also evaluating opportunities to develop career capital. It does not rely on fixed answers to named events or assume that the best immediate numerical gain is always the best long-term choice.

### 2. career-strategy: quarterly actions and reviews

The career-strategy Skill handles quarterly Energy allocation and the single quarterly main action. Its first job is to recognise deteriorating resources or visible risk warnings before buying further growth through work or study. When stable, it chooses actions that improve career progress sustainably.

The Skill follows the public quarterly budget of three Energy points, considers action combinations, checks remaining Energy after each action, and avoids spending points on unavailable or unaffordable choices. It also uses six-month review feedback and promotion outcomes to revisit the balance between Output, Skill and Network, without presuming an unpublished promotion formula.

## How the components combine

At each turn, the single agent receives the current observation via the official MCP tool. It identifies whether the choice is a monthly story event, a quarterly Energy phase, or a quarterly main-action phase, and applies the corresponding Skill. The other Skill supplies a consistent long-term objective but does not replace the phase-specific procedure. The agent then submits one of the choices offered by the game, with a short justification, and observes the updated state.

If the observation or a review reports a new vulnerability, the next decision should adapt to it. Recent official logs may be consulted where relevant, especially after warnings or ambiguous outcomes. The agent should not request large, unchanged histories at every step.

## Why no custom scripts or reference files?

The game already supplies a structured state, discrete options, an official handbook, and a working JiuwenSwarm runner. Most decisions involve contextual judgement under uncertainty, not complicated arithmetic. We therefore keep the decision procedure in short, auditable Skills instead of introducing scripts that could duplicate the runner, consume development time, or risk accessing unsupported interfaces.

If a future version gains a genuine need for deterministic calculation, any supporting code must remain within the permitted interface and must not inspect packaged game data or internal state.

## Robustness, efficiency and limits

The design relies on published mechanics and observations from the current game, not development-event identifiers, hidden thresholds, or a lookup table of options. It distinguishes immediate survival risks from reversible setbacks and attempts to keep notes concise to limit model token use.

The principal uncertainty is the delayed consequence of a narrative choice. The agent cannot know those outcomes in advance, and the Skills do not claim otherwise. Their purpose is to apply a consistent, adaptable decision process that should remain useful when event wording, order, or evaluation scenarios change.
