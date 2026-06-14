# Balance Tables

This file is the human-readable balance ledger. Exact implementation may also use JSON, database seed data, or admin-managed tables, but the design intent should remain visible here.

## Current Sources To Review

Existing backend seed data is currently located under:

- `app/init_data/data/attack_units.json`
- `app/init_data/data/defensive_buildings.json`
- `app/init_data/data/generative_buildings.json`
- `app/init_data/data/heros.json`

Before changing balance, compare this document with those files and update both when needed.

## Economy Values

Open:

- starting money
- equal per-turn base income
- territory income contribution
- continent income contribution
- generator cap formula
- asset selling percentage

Current design default:

- buildings sell for half of their cost

## Defensive Building Roles

| Building | Intended Role | Targets | Notes |
| --- | --- | --- | --- |
| Gunner | Flexible basic defense | Ground and air | Should be reliable but not best-in-class against everything. |
| Flamethrower | Area ground control | Ground | Strong against clustered troops. |
| Anti-tank cannon | Heavy ground defense | Ground | Intended strength against tanks. |
| Anti-air cannon | Air denial | Air only | Must ignore ground units. |

## Attack Unit Roles

| Unit | Intended Role | Air? | Notes |
| --- | --- | --- | --- |
| Troop | Basic ground pressure | No | Should be cost-efficient but vulnerable to area defense. |
| Tank | Heavy ground attack | No | One tank per line. |
| Air unit | Aerial attack vector | Yes | Uses aerial outposts and aerial paths. |

## Upgrade Thresholds

Open:

- experience thresholds by building type
- upgrade costs
- upgrade stat changes
- whether upgrades persist beyond a single game

Current design direction:

- building experience is earned from kills within a game
- upgrades occur during a fortify turn

## Balance Rules

- Premium units and buildings must be sidegrades, not strict upgrades.
- Every strong strategy should have a practical counter available to free players.
- Ranked balance changes should be testable with deterministic simulation cases.
