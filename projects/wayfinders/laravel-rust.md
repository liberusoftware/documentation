# Wayfinder technical specification: Laravel Rust

This is the technology-specific implementation specification for `laravel-rust` project hosts. Product wayfinder issues embed the method and a condensed form of this specification, and link here for the durable reference.

- Boilerplate template: https://github.com/liberusoftware/project-boilerplate-laravel-rust
- Reusable module foundation: https://github.com/liberusoftware/module-boilerplate-laravel-rust
- Capability skeleton catalog: [`modules/skeletons/laravel-rust.md`](../../modules/skeletons/laravel-rust.md)
- Specification layer directories in product docs: `core/`, `api/`, and reused Inertia `react/` or `vue/`
- Adapter identity pattern: `module-{capability}-laravel-rust`
- Consumes product `-laravel-api`: no (self-contained full-stack host with Inertia 3 + optional `/api/v1` parity)

## Delivery boundary

Self-contained full-stack Rust (Axum/Tokio/SQLx) host owning domain rules, tenancy (`teams.id`), sessions/CSRF, migrations, jobs, optional `/api/v1` parity, and Inertia 3 server responses while reusing Liberu's existing React 19.2 / Vue 3 Inertia frontend specifications and packages.

## Authoritative documentation

- [Laravel Rust standard](../../standards/LARAVEL-RUST.md)
- [Inertia standard](../../standards/INERTIA.md)
- [React standard](../../standards/REACT.md)
- [Vue standard](../../standards/VUE.md)
- [API architecture](../../architecture/API.md)
- [Themes](../../standards/THEMES.md)
- [Foundation and presentation build](../../guides/presentation/README.md)
- [Laravel Rust full-stack runbook](../../guides/presentation/LARAVEL-RUST.md)
- [Inertia Vue/React frontend runbook (reused)](../../guides/presentation/INERTIA.md)
- [Module index](../../modules/laravel-rust/README.md)
- [Implementation evidence](../../standards/IMPLEMENTATION-EVIDENCE.md)
- [Testing / coverage policy](../../standards/TESTING.md)

## Robust implementation method

1. Start from `project-boilerplate-laravel-rust`; verify `rust-toolchain.toml`, `Cargo.lock`, and `package-lock.json`; configure `.env`; run `cargo run -- migrate`, `cargo test --workspace`, and `npm ci && npm run typecheck && npm run build`.
2. Verify the Axum/Tower middleware pipeline registers RequestID, Session, CSRF, `AuthenticatedTeamContext` (`teams.id`), and `InertiaLayer` once in strict order; share only minimal allowlisted actor/team/flash props.
3. Reuse Liberu's existing Inertia 3 frontend verbatim (`guides/presentation/INERTIA.md` §2–§4): React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`), Vite 7 manifest asset versioning (`409` + `X-Inertia-Location`), and semantic theme tokens.
4. For each capability: read `features/`, `core/`, `api/`, and `react/` (or `vue/`) plans plus `SOURCE-MAPPING.md`; scaffold or require the matching `module-{capability}-laravel-rust` crate (`liberu-{capability}`) with zero dependency on the host binary crate.
5. Implement module-owned SQL migrations (`team_id` indexed first, ULID PKs, `i64` minor-unit money), domain invariants, policy traits, transactional actions + outbox events, and cursor-paginated queries.
6. Expose Axum Inertia handlers invoking public actions/queries directly (no loopback REST JSON) returning `Inertia::render(...)` or `303 See Other` redirects, plus optional `/api/v1` endpoints conforming 100% to `architecture/API.md` (OpenAPI 3.1, RFC 9457 Problem Details, `Idempotency-Key`, `If-Match`).
7. Compose the reused `@liberusoftware/module-{capability}-react-inertia` (or `-vue-inertia`) npm pages explicitly under `resources/js/Pages`—never fork domain rules into browser TypeScript.
8. Deliver one vertical journey end-to-end (session + team context → authorized read → CSRF mutation → `303` redirect → updated props) with loading/empty/denied/validation/conflict states and accessibility.
9. Prove evidence: `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, `cargo llvm-cov`, `cargo audit`, two-team `404` concealment, clean locked builds, and frontend `npm run typecheck && npm run build`.

## Technical specification

### Host ownership
- This repository is a self-contained full-stack Rust application host (Axum/Tokio/SQLx) with Inertia 3 web delivery and optional `/api/v1` parity. It does not proxy domain logic to `-laravel-api`.
- Reusable capability crates (`module-{capability}-laravel-rust` / `liberu-{capability}`) own domain rules, migrations, policies, actions, queries, jobs, and server handlers; the reused Inertia React/Vue frontend owns UI presentation only.
- Routes, middleware, authentication, tenancy (`teams.id`), validation, redirects, and shared props remain Rust server-owned.

### Transport and session
- Web mutations use `HttpOnly`/`Secure`/`SameSite=Lax` session cookies + CSRF + Inertia 3 protocol (`X-Inertia`, `X-Inertia-Version`, partial reloads, deferred props, `303 See Other` redirects).
- Optional `/api/v1` routes conform strictly to `architecture/API.md` and `standards/API.md` (OpenAPI 3.1, RFC 9457 Problem Details, `X-Team-ID`, `Idempotency-Key`, `If-Match`, `RateLimit`, Standard Webhooks).
- Handlers invoke authorized public actions/queries in-process—never loopback REST calls for Inertia visits.

### Package and directory contracts
- Backend capability crates follow `module-{capability}-laravel-rust` (`liberu-{capability}`) with zero dependency on the host binary crate.
- Frontend UI reuses existing `@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia` packages and `guides/presentation/INERTIA.md`.
- Themes supply semantic tokens via `THEMES.md`; do not invent a Rust-specific design system.

### Security and tenancy
- Enforce fail-closed `teams.id` isolation via `AuthenticatedTeamContext` extractors and policy traits on every query, mutation, job, cache, and export; conceal cross-tenant lookups with `404`.
- Allowlist `serde::Serialize` Inertia props; encrypt settings with AEAD + key rotation; forbid `unwrap()`/`expect()` in request paths.
- Revision conflicts (`409`/`412`) and duplicate submits (`Idempotency-Key`) must be visible and recoverable without silent overwrite.

### Verification and release
- Enforce `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --workspace`, `cargo llvm-cov` (following `standards/TESTING.md` coverage policy), `cargo audit`, and frontend `npm run typecheck && npm run build`.
- Release from locked `Cargo.lock` + `package-lock.json` with bare SemVer tags and container/migration rollback notes.

## Related

- [Implementation wayfinders guide](../IMPLEMENTATION-WAYFINDERS.md)
- [Issue matrix](../IMPLEMENTATION-ISSUES.md)
- [Repository map](../REPOSITORIES.md)
