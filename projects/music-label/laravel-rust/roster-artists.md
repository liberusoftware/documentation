# Liberu Music Label Laravel Rust: Roster, Artists & Collaborators

- **Crate:** `module-music-label-roster-artists-laravel-rust` (`liberu-label-roster-artists`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/roster-artists.md) · [API](../api/roster-artists.md) · [Inertia React](../react/roster-artists.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/artists` parity.
