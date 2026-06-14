# Game Design

This document defines the core rules for Conqueria Caps. If implementation details conflict with this document, pause and resolve the discrepancy before expanding the feature.

## Genre And Session

Conqueria Caps is a turn-based strategy board game played on a map by 2-6 players. It has real-time services, lobbies, timers, chat, and WebSocket updates, but player decisions are made in turns.

## Core Loop

On a player's turn, they receive income and may spend money on one or more action categories:

- Generate: build money-generating structures that cost money and take turns to complete.
- Fortify: build or upgrade defensive buildings on available slots.
- Attack: create an attacking wave from an owned outpost toward a valid target territory.

The backend must validate that the player can afford each action, owns the required origin territory or outpost, and is acting during their valid turn window.

## Map Structure

- A map contains continents.
- A continent contains territories.
- A territory has one city.
- A territory has building slots.
- A territory has paths from border outposts to the city.
- Outposts are located at borders and may be shared by adjacent territories.
- Ground outposts and aerial outposts are separate concepts.
- Scorched earth territories cannot be captured or attacked from.

## Ownership

Each game starts with every player owning a configured number of random territories. Unassigned territories remain unoccupied unless the selected map or game mode says otherwise.

Each player chooses one owned territory as their main capital. A player is eliminated when another player captures their capital.

## Economy

Money comes from:

- starting money
- equal per-turn income
- money generators
- territory ownership contribution
- continent ownership contribution

The number of money generators a player can build is limited. That limit can increase through territory or continent control.

## Cities

A city has health points. If enemy units reach the city and reduce its health to 0, the attacking player captures the territory, including its city and outposts.

Capital capture eliminates the defeated player from the game unless a future game mode explicitly changes this rule.

## Defensive Buildings

Defensive building categories:

- gunner
- flamethrower
- anti-tank cannon
- anti-air cannon

Defensive building stats:

- damage
- fire rate
- target mode: single-target or multi-target
- damage radius for multi-target buildings
- range
- health points
- cost
- turns to build
- experience

Buildings may be sold for half of their cost to free their building slot.

Buildings gain experience based on troops killed during a game. At defined experience thresholds, buildings may be upgraded during a fortify action.

Targeting constraints:

- Anti-air cannons can only target air units.
- Gunners can target air units and ground units unless a later balance spec narrows them.
- Flamethrowers and anti-tank cannons target ground units only unless explicitly revised.

## Attacking Units

Attack unit categories include troops, tanks, and air units.

Attack unit stats:

- damage
- speed
- health points
- whether the unit is air
- number of units in the attack wave

Tanks can attack as one tank per line. Ground path capacity limits how many units can be active per attacking line. Air units use aerial outposts and aerial paths.

## Target Priorities

When launching an attack, the player assigns target priorities as percentages totaling 100. Valid targets may include:

- city
- defensive buildings along the path
- generative buildings along the path

During simulation, each attacking unit probabilistically chooses from the target list according to the assigned weights. This system lets attackers choose between weakening a territory and trying to capture it.

## Combat Resolution

Combat is simulated immediately by the backend. No combat animation is required for the official result.

The simulation should return enough data for the frontend to show a readable summary, such as:

- units committed
- units destroyed
- buildings damaged or destroyed
- city damage
- whether the territory was captured
- money or asset changes caused by the result

## Win Conditions

Win conditions are ranked from highest to lowest importance:

1. Captures all capitals.
2. Captures the most capitals when the game timer runs out.
3. Captures the most territories when the game timer runs out.
4. Is richest when the game timer runs out.

Richest means money plus owned assets valued by their selling price.

The final ranking of all players follows the same priority order.

## Game Settings

Game settings include:

- turn time
- max game time
- number of starting territories per player
- number of scorched earth territories
- map
- premium players can speak
- all players can speak
- fog of war
- alliances

## Ranked Play

Ranked games translate final placement into skill points and leaderboard position. Ranked systems must avoid pay-to-win advantages.

## Open Design Notes

Unspecified values belong in `BALANCE_TABLES.md` or `OPEN_QUESTIONS.md`, not as hidden constants scattered through implementation.
