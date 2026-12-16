# Laravel Rust technology reference

Laravel Rust is Liberu's full-stack Rust runtime for modular applications, combining a compiled Axum/Tokio backend with Liberu's existing **Inertia 3** React 19.2 or Vue 3 frontend architecture.

## Typical module boundary

```text
Axum route / extractor / middleware (Session, CSRF, TeamContext, Inertia)
        ↓
Policy trait + typed application action/query
        ↓
liberu-{capability} crate (module-{capability}-laravel-rust)
        ↓
SQLx/SeaORM persistence, migrations, transactional outbox, async jobs
        ↓
Inertia 3 JSON/HTML response -> Reused @liberusoftware/module-*-{react|vue}-inertia UI
```

## Inertia handler example

```rust
pub async fn index(
    ctx: AuthenticatedTeamContext,
    State(app): State<AppState>,
    inertia: Inertia,
) -> Result<impl IntoResponse, AppError> {
    let records = app
        .records_query
        .list_for_team(&ctx.actor, ctx.team_id, PageCursor::default())
        .await?;

    Ok(inertia.render(
        "Records/Index",
        serde_json::json!({
            "records": records.items,
            "storeUrl": "/records",
        }),
    ))
}
```

Keep handlers thin, authorize through domain policy traits before reading or mutating `team_id`-scoped data, serialize only allowlisted DTOs as Inertia props, and share the exact React/Vue page contracts and Vite build from [Inertia](INERTIA.md).

Official references: [Rust documentation](https://doc.rust-lang.org/), [Cargo Book](https://doc.rust-lang.org/cargo/), [Tokio](https://tokio.rs/), [Axum](https://docs.rs/axum/latest/axum/), [SQLx](https://docs.rs/sqlx/latest/sqlx/), and [Inertia 3](https://inertiajs.com/docs/v3/getting-started). Related local guides: [Laravel Rust standard](../standards/LARAVEL-RUST.md), [Laravel Rust runbook](../guides/presentation/LARAVEL-RUST.md), [Inertia standard](../standards/INERTIA.md), [API architecture](../architecture/API.md), and [wayfinder spec](../projects/wayfinders/laravel-rust.md).
