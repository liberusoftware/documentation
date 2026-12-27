# Liberu Music Label Laravel Go: Roster, Artists & Collaborators

- **Go Module:** `github.com/liberusoftware/module-music-label-roster-artists-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/roster-artists.md) · [API](../api/roster-artists.md) · [Inertia React](../react/roster-artists.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/artists` parity.
