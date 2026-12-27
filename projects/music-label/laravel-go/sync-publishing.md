# Liberu Music Label Laravel Go: Sync Licensing & PRO/CMO Publishing

- **Go Module:** `github.com/liberusoftware/module-music-label-sync-publishing-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/sync-publishing.md) · [API](../api/sync-publishing.md) · [Inertia React](../react/sync-publishing.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/sync` parity.
