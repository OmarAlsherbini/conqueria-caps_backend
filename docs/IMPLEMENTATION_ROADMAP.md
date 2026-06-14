# Implementation Roadmap

This roadmap keeps development focused on a playable foundation before broad feature expansion.

## Phase 1: Durable Foundations

- Maintain the AI context and canonical design docs.
- Confirm existing backend and frontend structure.
- Identify already-implemented auth, data, simulation, and UI pieces.
- Create a short list of rules that must be settled before combat implementation.

## Phase 2: Local Vertical Slice

Goal: one playable local loop with two players on a fixed map.

Required:

- fixed test map
- territories, cities, outposts, paths, and building slots
- two players assigned starting territories
- each player chooses or receives a capital
- turn advancement
- basic income
- one attack action
- deterministic backend combat result
- territory capture when city HP reaches 0
- frontend displays map state and submits the action

## Phase 3: Economy And Construction

- generator construction
- generator caps
- defensive building construction
- build timers
- building selling
- income from territories and continents
- construction validation and tests

## Phase 4: Combat Depth

- target priorities
- path capacity
- ground and aerial outpost separation
- defensive building targeting
- building damage and destruction
- experience and upgrades
- combat event log
- replayable deterministic outcomes

## Phase 5: Multiplayer Session

- lobby lifecycle
- game settings
- WebSocket game updates
- reconnect support
- turn timer enforcement
- chat permission rules
- alliances and fog-of-war foundations

## Phase 6: Ranked And Monetization

- final ranking calculation
- skill point updates
- leaderboard
- tokens and gems
- battle pass or subscription checks
- premium cosmetics
- premium sidegrade validation
- payment provider integration

## Development Rule

Do not advance to broad monetization or ranked features before the local vertical slice is stable and tested.
