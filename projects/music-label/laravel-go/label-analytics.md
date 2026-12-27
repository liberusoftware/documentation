# Liberu Music Label Laravel Go: Label & DSP Performance Analytics

- **Go Module:** `github.com/liberusoftware/module-music-label-label-analytics-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/label-analytics.md) · [API](../api/label-analytics.md) · [Inertia React](../react/label-analytics.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/analytics` parity.
