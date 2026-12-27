# Liberu Music Label Laravel Go: Catalog, Releases, Tracks & Identifiers

- **Go Module:** `github.com/liberusoftware/module-music-label-catalog-releases-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/catalog-releases.md) · [API](../api/catalog-releases.md) · [Inertia React](../react/catalog-releases.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/catalog` parity.
