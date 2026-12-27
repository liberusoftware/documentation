# Liberu Music Label Laravel Rust: Catalog, Releases, Tracks & Identifiers

- **Crate:** `module-music-label-catalog-releases-laravel-rust` (`liberu-label-catalog-releases`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/catalog-releases.md) · [API](../api/catalog-releases.md) · [Inertia React](../react/catalog-releases.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/catalog` parity.
