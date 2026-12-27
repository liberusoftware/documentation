# Liberu Music Label Laravel Rust: Royalties, Recoupment & Statements

- **Crate:** `module-music-label-royalties-statements-laravel-rust` (`liberu-label-royalties-statements`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/royalties-statements.md) · [API](../api/royalties-statements.md) · [Inertia React](../react/royalties-statements.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/royalties` parity.
