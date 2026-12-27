# Liberu Music Label Laravel Go: DAW Master Handoff Bridge (Read-Only Contract)

- **Go Module:** `github.com/liberusoftware/module-music-label-daw-release-bridge-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/daw-release-bridge.md) · [API](../api/daw-release-bridge.md) · [Inertia React](../react/daw-release-bridge.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/daw-bridge` parity.
