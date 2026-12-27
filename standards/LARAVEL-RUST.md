# Liberu Laravel Rust Architecture

## Canonical Full-Stack Implementation Specification

**Status:** Source of truth<br>
**Applies to:** All Liberu `project-{product}-laravel-rust` full-stack applications and `module-{capability}-laravel-rust` Rust capability crates<br>
**Target stack:** Rust stable (Edition 2024, pinned via `rust-toolchain.toml`), Tokio, Axum + Tower, SQLx / SeaORM, Inertia.js 3 server protocol, reusing Liberu's existing React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`) + Vite 7 frontend standards<br>
**Related specifications:** [INERTIA.md](INERTIA.md) · [REACT.md](REACT.md) · [VUE.md](VUE.md) · [THEMES.md](THEMES.md) · [MODULES.md](../architecture/MODULES.md) · [API.md](../architecture/API.md) · [TENANCY.md](../architecture/TENANCY.md) · [POLICY.md](../architecture/POLICY.md) · [SETTINGS.md](../architecture/SETTINGS.md) · [TESTING.md](TESTING.md)

## 1. Purpose

**Laravel Rust** is Liberu's full-stack Rust implementation of the Liberu modular application architecture. It brings Laravel's ergonomic developer experience, modular service composition, database migrations, queues, policies, tenancy (`teams.id`), encrypted settings, OpenAPI 3.1 REST APIs, and **Inertia 3 full-stack web delivery** to a memory-safe, compiled Rust backend—while **directly reusing Liberu's existing Inertia React 19.2 and Vue 3 frontend specifications, components, Vite asset pipeline, and semantic theme tokens**.

A `project-{product}-laravel-rust` host is a **self-contained full-stack application** (not an API-only client of `project-{product}-laravel-api`). Its Rust backend owns domain rules, persistence, authentication, tenancy, authorization, jobs, optional `/api/v1` endpoints, and Inertia 3 responses.

The governing rule is:

> Rust owns domain capabilities, persistence, authorization, tenancy, jobs, and Inertia 3 / `/api/v1` transport; the frontend reuses Liberu's existing Inertia React/Vue specifications and packages without duplicating frontend architecture.

## 2. Naming and repository conventions

| Concern | GitHub repository (`liberusoftware/*`) | Cargo package / crate name | Installed / workspace path |
| --- | --- | --- | --- |
| Boilerplate application | `project-boilerplate-laravel-rust` | `liberu-boilerplate` | Workspace root |
| Product application | `project-{product}-laravel-rust` | `liberu-{product}` | Workspace root |
| Reusable module foundation | `module-boilerplate-laravel-rust` | `liberu-module-boilerplate` | `modules/boilerplate/` |
| Capability module | `module-{capability}-laravel-rust` | `liberu-{capability}` (Rust identifier `liberu_{capability}`) | `modules/{capability}/` |
| Reused React Inertia UI | `module-{capability}-react-inertia` | `@liberusoftware/module-{capability}-react-inertia` (npm) | `node_modules/` / host Vite build |
| Reused Vue Inertia UI | `module-{capability}-vue-inertia` | `@liberusoftware/module-{capability}-vue-inertia` (npm) | `node_modules/` / host Vite build |

- Pin the Rust toolchain in `rust-toolchain.toml` and commit both `Cargo.lock` and `package-lock.json`.
- Keep host composition code under `src/` (application binary crate) and reusable domain/transport capabilities in independent Cargo crates (`module-{capability}-laravel-rust`).
- Capability crates must **never** depend on the host application crate (the Rust equivalent of Liberu's zero-`App\` coupling rule).

## 3. Canonical host and module layout

### Application host (`project-{product}-laravel-rust`)

```text
project-{product}-laravel-rust/
├── Cargo.toml                 # Cargo workspace + host binary crate
├── Cargo.lock                 # Committed deterministic lockfile
├── rust-toolchain.toml        # Pinned stable Rust version + clippy/rustfmt
├── package.json               # private: true; Vite 7 + @inertiajs/{react|vue3}
├── package-lock.json          # Committed frontend lockfile
├── vite.config.ts             # Shared Liberu Inertia + Vite config
├── modules/                   # Tracked workspace/vendored capability crates where applicable
├── migrations/                # Host composition migrations (users, teams, sessions, operations)
├── resources/
│   ├── css/app.css            # Theme tokens entry (per THEMES.md)
│   ├── js/
│   │   ├── app.tsx | app.ts   # Reused Inertia 3 boot (per guides/presentation/INERTIA.md)
│   │   ├── Pages/             # Application page map composing module Inertia pages
│   │   └── Components/        # Application-owned shell/navigation primitives
│   └── views/app.html         # Root HTML template embedding Inertia page JSON + Vite manifest
├── src/
│   ├── main.rs                # CLI entrypoint (serve, migrate, queue:work, schedule:run)
│   ├── bootstrap.rs           # Service registry, DB pool, session store, middleware stack
│   ├── http/                  # Host Inertia routes, shared props middleware, error renderer
│   └── telemetry.rs           # tracing subscriber, request_id, OpenTelemetry hooks
└── tests/                     # Cross-module host journey, tenancy, and Inertia contract tests
```

### Reusable capability module (`module-{capability}-laravel-rust`)

```text
module-{capability}-laravel-rust/
├── Cargo.toml                 # Library crate (liberu-{capability}); zero host dependency
├── module.json                # Shared Liberu module manifest metadata
├── migrations/                # Module-owned SQL migrations (prefixed, reversible)
├── openapi/v1/{capability}.yaml # Validated OpenAPI 3.1 fragment when /api/v1 is exposed
├── src/
│   ├── lib.rs                 # Public module registration (ModulePlugin / Router builder)
│   ├── domain/                # Entities, value objects, invariants, state machines, errors
│   ├── actions/               # Explicit mutation use cases (transactional, idempotent)
│   ├── queries/               # Authorized read projections & cursor pagination
│   ├── policies/              # Trait-based authorization (teams.id + RBAC permissions)
│   ├── persistence/           # SQLx/SeaORM repositories & transactional outbox writes
│   ├── jobs/                  # Async worker tasks with team/actor context propagation
│   ├── inertia/               # Axum Inertia handlers returning allowlisted DTO props/redirects
│   └── api/                   # Optional /api/v1 handlers conforming to architecture/API.md
└── tests/                     # Independent unit, SQLite/Postgres integration, policy, contract tests
```

## 4. Reusing Liberu's Inertia 3 frontend

Laravel Rust **does not invent a separate frontend stack**. It implements the full **Inertia.js v3 server protocol** in Rust so that existing React 19.2 (`@inertiajs/react`) and Vue 3 (`@inertiajs/vue3`) module packages and runbooks work without modification:

- **Protocol requirements on the Rust server:**
  - Detect `X-Inertia: true` requests and return `200 OK` with `Content-Type: application/json`, `X-Inertia: true`, and `Vary: X-Inertia`.
  - Compute and verify the Vite asset version hash from `public/build/manifest.json` against `X-Inertia-Version`; return `409 Conflict` with `X-Inertia-Location` on version mismatch.
  - Support partial reloads (`X-Inertia-Partial-Component`, `X-Inertia-Partial-Data`, `X-Inertia-Partial-Except`) and deferred props (`Inertia::defer(...)` equivalent) so expensive projections are evaluated lazily.
  - Return `303 See Other` after `PUT`, `PATCH`, and `DELETE` mutations so browsers follow redirects with `GET`.
  - Serialize validation failures into session-flashed error bags (`errors` prop, supporting `X-Inertia-Error-Bag`) and preserve safe form state.
  - Share only minimal allowlisted props (`auth.user` summary, `team` summary, flash messages, safe navigation flags)—never secrets, password hashes, or unfiltered database structs.
  - Support optional Node-based Inertia SSR via a bounded loopback HTTP call to the Vite SSR service with graceful client-side fallback when unavailable.
- **Frontend reuse references:** Follow [standards/INERTIA.md](INERTIA.md), [standards/REACT.md](REACT.md), [standards/VUE.md](VUE.md), [standards/THEMES.md](THEMES.md), and [guides/presentation/INERTIA.md](../guides/presentation/INERTIA.md) verbatim for `resources/js/`, Vite, TypeScript strictness, accessibility, and npm package consumption (`@liberusoftware/module-{capability}-react-inertia` / `@liberusoftware/module-{capability}-vue-inertia`).

## 5. Domain, persistence, tenancy, and security rules

- **Tenancy (`teams.id`):** Preserve the exact [TENANCY.md](../architecture/TENANCY.md) contract. Every tenant-owned table includes a non-null `team_id` foreign key to `teams(id)` indexed first. Axum request extractors (`AuthenticatedTeamContext`) resolve actor + active `team_id` from verified session or validated `X-Team-ID` header, failing closed on missing or unauthorized membership.
- **Authorization & policies:** Evaluate domain policies (`Policy` traits) inside every action, query, Inertia handler, `/api/v1` endpoint, and background job using both team membership/collaboration tier and module-namespaced permissions (`{module}.{resource}.{action}`). Conceal cross-tenant lookups with `404`.
- **Identifiers & money:** Use ULID primary keys (`ulid::Ulid` / `CHAR(26)`) and integer minor units (`i64` `amount_minor` + uppercase ISO-4217 `currency`)—never `f32`/`f64` for money.
- **Authentication & CSRF:** Use `HttpOnly`, `Secure`, `SameSite=Lax` signed/server-backed sessions with synchronizer/double-submit CSRF verification on Inertia web mutations, Argon2id password hashing, and OAuth 2 PKCE / hashed Bearer tokens for `/api/v1`.
- **Encrypted settings:** Implement [SETTINGS.md](../architecture/SETTINGS.md) with authenticated encryption (AES-256-GCM / XChaCha20-Poly1305) and key version metadata; never serialize plaintext secrets into Inertia props, logs, or caches.
- **Jobs, queues, and outbox:** Propagate immutable `(team_id, actor_id, correlation_id)` in every job payload; publish domain events transactionally through an outbox table; enforce idempotency and graceful SIGTERM shutdown.
- **Optional `/api/v1` parity:** Any HTTP API exposed by a Laravel Rust host must conform 100% to [architecture/API.md](../architecture/API.md) and [standards/API.md](API.md) (OpenAPI 3.1, RFC 9457 Problem Details, `Idempotency-Key`, `If-Match` ETags, cursor pagination, IETF `RateLimit` headers, Standard Webhooks).

## 6. Testing, coverage, and CI quality gates

Every Laravel Rust host and capability crate runs these required CI gates:

1. **Formatting & static analysis:** `cargo fmt --all -- --check` and `cargo clippy --workspace --all-targets -- -D warnings`.
2. **Unit, integration & boundary tests:** `cargo test --workspace` covering domain invariants, policy denials, two-team cross-tenant isolation, migrations/rollbacks, Inertia protocol headers/props/redirects, idempotency/concurrency, and OpenAPI parity.
3. **Architecture checks:** Verify no module crate depends on the host crate, no cross-module private table SQL access occurs, and no `unwrap()`/`expect()` exists in production request paths.
4. **Coverage gate:** Measure line coverage with `cargo llvm-cov --workspace --lcov` following [TESTING.md §13](TESTING.md#13-coverage-policy) (100% target for greenfield owned Rust code; approved ≥80% upward-ratcheting floor for extractions).
5. **Security & supply chain:** `cargo audit` and `cargo deny check`, plus `npm ci && npm run typecheck && npm run build` for the shared Inertia frontend.
6. **Release discipline:** Bare SemVer tags (`1.2.3`) with pinned GitHub Actions SHAs per [CI.md](CI.md).

## 7. Official Laravel Rust & Filament Rust Integration

Liberu's `project-boilerplate-laravel-rust` and `project-{product}-laravel-rust` hosts are built on the official **Laravel Rust** (`laravel/rust` / `laravel-rust` crate) skeleton combined with **Filament for Laravel Rust** (`filamentphp/filament` `5.x/laravel-rust` + `@filament-hq/ui` React/Inertia UI):

- **Application skeleton (`laravel/rust`):** Provides `laravel::Application::configure()`, `laravel::db::migrations!`, `laravel::db::schema!`, session/auth (`auth.session::<model::Users<User>>()`), routing (`routing.web(...)`, `routing.health("/up")`), queues (`queue:work`), and `Inertia` 3 protocol support (`@inertiajs/react` + `@inertiajs/vite` + `vite-plus`).
- **Filament Rust (`filament-laravel` + `@filament-hq/ui`):** Panels (`Panel::new("admin")`), Resources, Schemas, Forms, Infolists, Tables, Actions, Notifications, History tracking, Realtime (`reverb()`), and panel tenancy are defined in Rust under `src/filament/` and rendered via `@filament-hq/ui`'s `createPageResolver` in `resources/js/app.tsx` with `resources/css/filament/admin/theme.css` (`@import '@filament-hq/ui/theme.css';`) and `@filament-hq/ui-vite-plugin`.
- **Module & plugin composition:** Reusable Liberu capability crates (`module-{capability}-laravel-rust` / `liberu-{capability}`) register service providers, migrations, policies, Inertia handlers, optional `/api/v1` routes, and Filament panel plugins/resources in `src/app.rs` without coupling back to the host crate.

## 8. Implementation guide

See [guides/presentation/LARAVEL-RUST.md](../guides/presentation/LARAVEL-RUST.md) and [projects/wayfinders/laravel-rust.md](../projects/wayfinders/laravel-rust.md).

Follow the step-by-step runbook in [guides/presentation/LARAVEL-RUST.md](../guides/presentation/LARAVEL-RUST.md), the durable wayfinder specification in [projects/wayfinders/laravel-rust.md](../projects/wayfinders/laravel-rust.md), and the shared frontend runbook in [guides/presentation/INERTIA.md](../guides/presentation/INERTIA.md).
