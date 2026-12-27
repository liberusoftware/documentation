# Liberu Music Label Laravel Rust: Recording & Distribution Agreements

- **Crate:** `module-music-label-contracts-agreements-laravel-rust` (`liberu-label-contracts-agreements`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/contracts-agreements.md) · [API](../api/contracts-agreements.md) · [Inertia React](../react/contracts-agreements.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/contracts` parity.
