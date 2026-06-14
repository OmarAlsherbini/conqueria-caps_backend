# Open Questions

Use this file for design decisions that are not yet settled. Do not hide unresolved game rules inside code constants.

## Combat

- What is the official simulation model: discrete ticks, event queue, or another deterministic model?
- What is the tick duration if ticks are used?
- How do defensive buildings choose targets among multiple valid units?
- Can attacking units damage buildings while moving, or only at engagement points?
- What happens to surviving defensive and generative buildings after territory capture?
- Does city health reset, remain damaged, or partially recover after capture?
- How is overkill damage handled?
- How are simultaneous lethal events ordered?

## Economy

- What are starting money and base income values?
- How much income does each territory provide?
- How much income does each continent provide?
- What formula determines generator cap increases?
- Are generator caps per territory, per player, or both?

## Map Rules

- Can unoccupied territories be attacked and captured?
- Can players attack through allied territory?
- How do scorched earth territories affect pathfinding and adjacency?
- Are aerial paths blocked by territory ownership or only by aerial outpost access?

## Turns And Timing

- Can players queue multiple builds in one turn if they can afford them?
- Can attacks and builds happen in the same turn?
- What happens when the turn timer expires with unsubmitted actions?
- Are turns strictly sequential or can some actions resolve concurrently?

## Ranking

- What skill rating system will be used?
- How are ties handled within each win condition tier?
- How much do eliminated players lose compared with surviving lower-ranked players?
- Are unranked games allowed to use premium combat sidegrades before ranked balance approval?

## Premium And Chat

- Can non-premium allies read messages in premium-only-speak games?
- Are emotes allowed when text chat is disabled?
- Are premium map settings allowed in ranked games?
