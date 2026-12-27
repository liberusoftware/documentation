# Liberu Music Label Laravel Rust: A&R Demos & Talent Scouting

- **Crate:** `module-music-label-ar-demos-laravel-rust` (`liberu-label-ar-demos`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/ar-demos.md) · [API](../api/ar-demos.md) · [Inertia React](../react/ar-demos.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/ar` parity.
