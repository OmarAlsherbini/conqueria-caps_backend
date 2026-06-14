# Conqueria Caps Backend Guidance

This repository contains the authoritative backend for Conqueria Caps. Before making backend changes, read this file and the relevant docs under `docs/`.

## Canonical Context

- `docs/AI_CONTEXT.md` is the compact project memory for AI-assisted work.
- `docs/GAME_DESIGN.md` defines core gameplay rules and unresolved design questions.
- `docs/COMBAT_SIMULATION_SPEC.md` defines the intended combat simulation contract.
- `docs/BACKEND_ARCHITECTURE.md` defines backend conventions.
- `docs/F2P_FAIRNESS.md` defines monetization boundaries.
- `docs/ART_DIRECTION.md` defines visual identity that backend-owned metadata should preserve.

## Architecture Rules

- Follow the existing Model-Controller-Service style used by the app folders.
- Keep request handling in routes/controllers and business rules in services or domain modules.
- Use SQLAlchemy models for persistence and Pydantic schemas for validation and API contracts.
- Preserve the dev, test, and prod environment split, including each environment's env files, Docker Compose files, and Alembic configuration.
- Do not edit real `.env` files unless the user explicitly asks. Prefer `.env.example` updates for documented configuration changes.

## Gameplay Authority

The backend is authoritative for competitive state:

- turn order and turn timers
- money generation and spending
- construction progress
- building upgrades and selling
- attack validation and combat outcomes
- city health, territory ownership, capital elimination
- game-end ranking
- premium entitlements, tokens, gems, and purchases

The frontend may render state and submit intended actions, but it must not decide official competitive outcomes.

## Testing Expectations

- Add or update tests for game rules, ranking, combat simulation, permissions, premium boundaries, and auth-sensitive behavior.
- Prefer deterministic tests for random systems by injecting or storing seeds.
- For backend changes, run the narrowest relevant `pytest` command first, then broaden if the touched area is shared.

## AI Work Rules

- Do not invent missing gameplay rules silently. Add the ambiguity to `docs/OPEN_QUESTIONS.md` or ask the user when implementation would be risky.
- Keep changes scoped to the requested feature or fix.
- Do not refactor unrelated modules while implementing a feature.
- Report files changed and verification performed at the end of each task.
