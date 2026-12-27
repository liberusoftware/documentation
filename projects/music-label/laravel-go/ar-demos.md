# Liberu Music Label Laravel Go: A&R Demos & Talent Scouting

- **Go Module:** `github.com/liberusoftware/module-music-label-ar-demos-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/ar-demos.md) · [API](../api/ar-demos.md) · [Inertia React](../react/ar-demos.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/ar` parity.
