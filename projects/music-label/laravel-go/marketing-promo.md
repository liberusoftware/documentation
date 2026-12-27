# Liberu Music Label Laravel Go: Marketing, EPKs & Promo Campaigns

- **Go Module:** `github.com/liberusoftware/module-music-label-marketing-promo-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/marketing-promo.md) · [API](../api/marketing-promo.md) · [Inertia React](../react/marketing-promo.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/marketing` parity.
