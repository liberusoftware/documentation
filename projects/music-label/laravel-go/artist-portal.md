# Liberu Music Label Laravel Go: Artist & Manager Self-Service Portal

- **Go Module:** `github.com/liberusoftware/module-music-label-artist-portal-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/artist-portal.md) · [API](../api/artist-portal.md) · [Inertia React](../react/artist-portal.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/artist-portal` parity.
