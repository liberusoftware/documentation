# Liberu Music Label Laravel Go: Royalties, Recoupment & Statements

- **Go Module:** `github.com/liberusoftware/module-music-label-royalties-statements-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/royalties-statements.md) · [API](../api/royalties-statements.md) · [Inertia React](../react/royalties-statements.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/royalties` parity.
