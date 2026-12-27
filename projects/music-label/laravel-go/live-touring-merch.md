# Liberu Music Label Laravel Go: Touring, Settlements & Merchandising

- **Go Module:** `github.com/liberusoftware/module-music-label-live-touring-merch-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/live-touring-merch.md) · [API](../api/live-touring-merch.md) · [Inertia React](../react/live-touring-merch.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/live-merch` parity.
