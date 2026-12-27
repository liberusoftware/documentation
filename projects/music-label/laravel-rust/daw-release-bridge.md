# Liberu Music Label Laravel Rust: DAW Master Handoff Bridge (Read-Only Contract)

- **Crate:** `module-music-label-daw-release-bridge-laravel-rust` (`liberu-label-daw-release-bridge`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/daw-release-bridge.md) · [API](../api/daw-release-bridge.md) · [Inertia React](../react/daw-release-bridge.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/daw-bridge` parity.
