# Liberu Music Label Laravel Go: Label Imprints, Tenancy & Audit Governance

- **Go Module:** `github.com/liberusoftware/module-music-label-label-governance-audit-laravel-go`
- **Host:** [`project-music-label-laravel-go`](https://github.com/liberusoftware/project-music-label-laravel-go)
- **Specs:** [Core](../core/label-governance-audit.md) · [API](../api/label-governance-audit.md) · [Inertia React](../react/label-governance-audit.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- Embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit royalties/money), context-aware actions/outbox, Chi `http.Handler` Inertia controllers + `filament-laravel-go` panel resources, and optional `/api/v1/label/governance` parity.
