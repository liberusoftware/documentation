# Liberu Music Label Laravel Rust: Rights, Splits & Clearances

- **Crate:** `module-music-label-rights-licensing-laravel-rust` (`liberu-label-rights-licensing`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/rights-licensing.md) · [API](../api/rights-licensing.md) · [Inertia React](../react/rights-licensing.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/rights` parity.
