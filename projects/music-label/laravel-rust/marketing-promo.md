# Liberu Music Label Laravel Rust: Marketing, EPKs & Promo Campaigns

- **Crate:** `module-music-label-marketing-promo-laravel-rust` (`liberu-label-marketing-promo`)
- **Host:** [`project-music-label-laravel-rust`](https://github.com/liberusoftware/project-music-label-laravel-rust)
- **Specs:** [Core](../core/marketing-promo.md) · [API](../api/marketing-promo.md) · [Inertia React](../react/marketing-promo.md) · [LARAVEL-RUST.md](../../../standards/LARAVEL-RUST.md)

## Rust Implementation Specification
- SQLx migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit royalties/money), domain traits, Axum Inertia handlers + `filament-laravel` panel resources (`src/filament/`), and optional `/api/v1/label/marketing` parity.
