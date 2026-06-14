# Conqueria Caps AI Context

This file is the compact project memory for AI-assisted work. Keep it short and update it after major design decisions.

## Project Premise

Conqueria Caps is a free-to-play online strategy board game for 2-6 players. Players take turns on a map of continents and territories, spend money to generate income, fortify territories, or launch attacks, and compete to capture capitals, hold territories, and rank well when the timer ends.

## Current Technology

- Backend: Python, FastAPI, PostgreSQL, Redis, SQLAlchemy, Pydantic, Alembic, Docker.
- Backend architecture: Model-Controller-Service.
- Backend environments: dev, test, and prod, each with separate env and Docker Compose files.
- Frontend: React, Vite, TypeScript, Pixi.js for game rendering.
- Repositories in this workspace:
  - `conqueria-caps_backend`
  - `conqueria-caps_frontend`
  - `conqueria_caps` virtual environment
  - `Art` reference assets

## Non-Negotiables

- No pay-to-win ranked advantages.
- Backend is authoritative for competitive gameplay state and outcomes.
- Premium content may add cosmetics, convenience, hosting options, speaking privileges, and strategic variety, but must not create inherent ranked power.
- Combat simulation must be deterministic when given the same game state, action payload, and random seed.
- Do not rely on AI chat memory as a source of truth. Update versioned docs when rules change.

## Canonical Docs

- `GAME_DESIGN.md`: gameplay rules and open questions.
- `COMBAT_SIMULATION_SPEC.md`: combat algorithm contract.
- `BACKEND_ARCHITECTURE.md`: backend structure and service boundaries.
- `F2P_FAIRNESS.md`: monetization and competitive integrity.
- `ART_DIRECTION.md`: visual identity.
- `BALANCE_TABLES.md`: unit, building, and economy balance placeholders.
- `OPEN_QUESTIONS.md`: unresolved decisions that should not be invented in code.

## Recommended First Milestone

Build a local vertical slice:

1. A fixed test map with territories, cities, outposts, paths, and building slots.
2. Two players assigned starting territories and capitals.
3. Turn advancement with basic income.
4. A single backend-authoritative attack action.
5. A deterministic combat result that can capture a city.
6. Frontend rendering that displays the state and submits the action.

## Current Open Direction

The next work should prefer foundations over breadth: data model clarity, deterministic rules, tests, and one playable local loop before leaderboard, payments, cosmetics, or broad map variety.
