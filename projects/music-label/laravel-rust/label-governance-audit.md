# Liberu Music Label Laravel Rust: Label Imprints, Tenancy & Audit Governance

- **Crate:** `module-music-label-label-governance-audit-laravel-rust` (`liberu-label-label-governance-audit`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/label-governance-audit.md) · [API](../api/label-governance-audit.md) · [Inertia React](../react/label-governance-audit.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/governance` parity.
