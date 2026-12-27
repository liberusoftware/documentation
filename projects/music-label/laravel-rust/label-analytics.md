# Liberu Music Label Laravel Rust: Label & DSP Performance Analytics

- **Crate:** `module-music-label-label-analytics-laravel-rust` (`liberu-label-label-analytics`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/label-analytics.md) · [API](../api/label-analytics.md) · [Inertia React](../react/label-analytics.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/analytics` parity.
