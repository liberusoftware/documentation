# Liberu Music Label Laravel Rust: DDEX Delivery & DSP Distribution

- **Crate:** `module-music-label-ddex-distribution-laravel-rust` (`liberu-label-ddex-distribution`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/ddex-distribution.md) · [API](../api/ddex-distribution.md) · [Inertia React](../react/ddex-distribution.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/distribution` parity.
