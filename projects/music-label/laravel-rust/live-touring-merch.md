# Liberu Music Label Laravel Rust: Touring, Settlements & Merchandising

- **Crate:** `module-music-label-live-touring-merch-laravel-rust` (`liberu-label-live-touring-merch`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/live-touring-merch.md) · [API](../api/live-touring-merch.md) · [Inertia React](../react/live-touring-merch.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/live-merch` parity.
