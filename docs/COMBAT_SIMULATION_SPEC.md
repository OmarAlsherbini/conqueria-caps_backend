# Combat Simulation Spec

This document defines the intended backend contract for attack simulation. It is intentionally stricter than the high-level game design because combat must be testable and fair.

## Authority

The backend owns official combat simulation. The frontend may display previews, but the backend result is final.

## Determinism

Given the same:

- game state
- attack action payload
- unit and building balance data
- map/path data
- random seed

the simulation must produce the same result.

Persist or derive a seed for each official attack so disputed outcomes can be reproduced.

## Inputs

An attack simulation needs:

- game id
- attacking player id
- origin territory id
- target territory id
- origin outpost id
- path id
- wave composition
- target priorities totaling 100
- current city state
- buildings and slots along the path
- unit and building stat definitions
- random seed

## Validation Before Simulation

Before running combat, validate:

- It is the attacking player's turn.
- The origin territory is owned by the attacking player.
- The target territory is adjacent or otherwise reachable through the selected outpost/path.
- The selected outpost supports the selected unit types.
- Ground units do not use aerial paths.
- Air units do not use ground-only paths.
- The target is not scorched earth.
- The player can afford the wave.
- Target priorities are valid and total 100.

## Output

The simulation should return a structured result:

- attack id
- seed
- winner or neutral result
- territory captured boolean
- city hp before and after
- owner before and after
- units deployed, survived, and destroyed by type
- buildings damaged, destroyed, or surviving
- experience awarded to defensive buildings
- money spent and asset value changes
- event log suitable for replay or summary UI

## Target Selection

Each attacking unit selects an objective from valid targets using weighted random selection based on player priorities.

If a selected target becomes invalid during the simulation, the unit should reselect from remaining valid targets. If no valid non-city targets remain, city should be the fallback when reachable.

## Unit Movement

Paths have:

- length
- shape for rendering
- maximum troop capacity per line
- unit-type restrictions

Speed determines how quickly a unit reaches target engagement points or the city. The official simulation may use discrete ticks or another deterministic step model, but the chosen model must be documented before broad balance work.

## Defensive Fire

Defensive buildings attack valid units in range.

Building constraints:

- Gunners can target air and ground units unless later balance docs narrow them.
- Anti-air cannons can only target air units.
- Flamethrowers target ground units.
- Anti-tank cannons target ground units, with intended strength against tanks.

Multi-target buildings apply damage within their damage radius. Single-target buildings damage one selected target per attack cycle.

## Damage And Destruction

Open rules that must be resolved before full implementation:

- exact tick duration or event ordering
- whether damage is continuous or burst-based
- how overkill damage is handled
- how buildings choose among multiple valid targets
- whether attacking units can damage buildings before reaching them or only at engagement points
- whether captured buildings survive, are destroyed, or change owner after city capture

Until resolved, implementations should stay narrow and heavily tested.

## Experience

Defensive buildings gain experience from kills during a game. Experience thresholds and upgrade effects belong in `BALANCE_TABLES.md`.

## Recommended Test Cases

- invalid attack from non-owned territory is rejected
- ground unit cannot use aerial outpost
- air unit cannot use ground-only outpost
- target priority total other than 100 is rejected
- same seed produces same result
- different seed can produce different target choices
- city capture changes territory owner
- capital capture eliminates player
- anti-air cannon ignores ground units
- flamethrower ignores air units
- building experience increases after kills
