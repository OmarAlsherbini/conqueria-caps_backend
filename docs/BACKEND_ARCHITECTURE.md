# Backend Architecture

This document defines backend conventions for Conqueria Caps.

## Stack

- Python
- FastAPI
- PostgreSQL
- Redis
- SQLAlchemy
- Pydantic
- Alembic
- Docker and Docker Compose

## Environments

The backend supports dev, test, and prod environments. Preserve separation across:

- env files
- env examples
- Docker Compose files
- Alembic migration version paths
- test configuration

Do not commit secrets. Document new environment variables in the matching `.env.*.example` file.

## Application Shape

The project follows a Model-Controller-Service style. Existing app folders use this shape:

- `models.py`: persistence models
- `schemas.py`: request and response validation
- `controllers.py`: orchestration between routes and business logic
- `routes.py`: FastAPI route declarations

When adding a domain, follow this structure unless there is a clear local pattern that supersedes it.

## Domain Boundaries

Backend-owned domains include:

- authentication
- players and profiles
- maps and static map definitions
- games and game settings
- territories, cities, outposts, and slots
- generative and defensive buildings
- attack units and waves
- combat simulation
- lobby and matchmaking
- ranking and leaderboards
- premium entitlements, tokens, gems, purchases, and subscriptions

## REST API Rules

- Use nouns for resources where practical.
- Keep route behavior predictable and side effects explicit.
- Validate request bodies with Pydantic schemas.
- Return structured errors that the frontend can display or translate.
- Keep official game mutations behind authenticated and authorized endpoints.

## WebSocket Rules

WebSockets should broadcast state changes and lobby/game events, not bypass backend validation.

Use WebSockets for:

- lobby updates
- chat messages
- turn changes
- submitted action outcomes
- game state notifications

Use REST endpoints for:

- creating resources
- submitting official actions
- fetching current authoritative state
- account, shop, and leaderboard operations

This split can evolve, but the backend remains authoritative either way.

## Persistence Rules

- Store official game state required for audit, reconnection, and ranking.
- Store enough combat metadata to reproduce official attack outcomes.
- Avoid storing derived view-only data when it can be recalculated cheaply and safely.
- Use migrations for schema changes.

## Redis Rules

Redis may be used for caching, ephemeral timers, matchmaking queues, lobby presence, and real-time coordination. Do not let Redis-only data become the sole source for important ranked outcomes unless there is an explicit persistence strategy.

## Testing Rules

Prioritize tests for:

- authorization and ownership checks
- game settings validation
- economy and construction
- combat simulation
- ranking tie-breakers
- premium entitlements and no-pay-to-win boundaries
- environment-specific database behavior

Prefer deterministic unit tests for pure game rules before integration tests.
