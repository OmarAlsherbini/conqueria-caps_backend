# ADR 0001: Backend-Authoritative Game State

## Status

Accepted

## Context

Conqueria Caps is a competitive multiplayer strategy game with ranked outcomes, premium entitlements, WebSocket updates, and a frontend game engine.

If the frontend decides official results, players could tamper with combat, economy, visibility, ranking, or premium restrictions.

## Decision

The backend is authoritative for competitive game state and outcomes.

This includes:

- economy
- turn validation
- construction
- combat simulation
- territory capture
- capital elimination
- ranking
- premium entitlements

The frontend submits player intent and renders backend-confirmed state.

## Consequences

- Combat simulation must be deterministic and testable on the backend.
- WebSockets broadcast updates but do not bypass validation.
- Frontend previews are advisory only.
- Backend tests are required for important game rules.
