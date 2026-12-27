# Liberu Music Label Laravel Rust: Artist & Manager Self-Service Portal

- **Crate:** `module-music-label-artist-portal-laravel-rust` (`liberu-label-artist-portal`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/artist-portal.md) · [API](../api/artist-portal.md) · [Inertia React](../react/artist-portal.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/artist-portal` parity.
