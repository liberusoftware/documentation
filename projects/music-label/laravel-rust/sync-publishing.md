# Liberu Music Label Laravel Rust: Sync Licensing & PRO/CMO Publishing

- **Crate:** `module-music-label-sync-publishing-laravel-rust` (`liberu-label-sync-publishing`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/sync-publishing.md) · [API](../api/sync-publishing.md) · [Inertia React](../react/sync-publishing.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/sync` parity.
