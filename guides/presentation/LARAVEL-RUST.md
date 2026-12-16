# Implement a Full-Stack Application with Laravel Rust and Inertia 3

## Liberu boilerplate and skeleton repositories

Every product has a dedicated **Laravel Rust** full-stack host specification and matching capability module skeleton entries:

- **Application template:** [`project-boilerplate-laravel-rust`](https://github.com/liberusoftware/project-boilerplate-laravel-rust) (product hosts: `project-{product}-laravel-rust` in [REPOSITORIES.md](../../projects/REPOSITORIES.md#full-stack-laravel-applications)).
- **Reusable module foundation:** [`module-boilerplate-laravel-rust`](https://github.com/liberusoftware/module-boilerplate-laravel-rust) (`liberu-module-boilerplate`).
- **Capability module skeleton catalog:** [Laravel Rust (`laravel-rust.md`)](../../modules/skeletons/laravel-rust.md) (`module-{capability}-laravel-rust` / crate `liberu-{capability}`).
- **Wayfinder specification:** [laravel-rust.md](../../projects/wayfinders/laravel-rust.md).
- **Reused Inertia frontend runbook:** [INERTIA.md](INERTIA.md) (`@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia`).

Follow the [foundation steps](README.md) and [Laravel Rust standard](../../standards/LARAVEL-RUST.md) first. Laravel Rust is a self-contained full-stack host: Rust owns routing, sessions/CSRF, tenancy (`teams.id`), authorization, database migrations, jobs, optional `/api/v1` endpoints, and Inertia 3 responses, while the browser UI reuses Liberu's existing React 19.2 or Vue 3 Inertia specifications without duplicating frontend architecture.

## 1. Initialize the Rust full-stack host

```bash
git clone https://github.com/liberusoftware/project-boilerplate-laravel-rust.git
cd project-boilerplate-laravel-rust
cp .env.example .env
cargo test --workspace
npm ci
npm run typecheck
npm run build
```

1. Verify `rust-toolchain.toml` pins the supported Rust stable release with `rustfmt` and `clippy`.
2. Configure `DATABASE_URL`, `SESSION_SECRET`, `APP_ENCRYPTION_KEY`, and `APP_URL` in local `.env` (never commit secrets).
3. Run host migrations (`cargo run -- migrate`) before starting the web server (`cargo run -- serve`) and background worker (`cargo run -- queue:work`).

## 2. Configure the Inertia 3 server layer in Rust

Wire the Tower/Axum middleware stack once in `src/bootstrap.rs` in strict order:

1. `RequestIdLayer` — validate/generate `X-Correlation-ID` and `X-Request-ID`.
2. `SessionLayer` + `CsrfLayer` — `HttpOnly`, `Secure`, `SameSite=Lax` cookies and CSRF verification on all non-GET/HEAD/OPTIONS web routes.
3. `AuthenticatedTeamContext` extractor — resolve the verified actor and active `teams.id` membership (fail closed if missing/revoked).
4. `InertiaLayer` — read the hashed asset version from `public/build/manifest.json`, negotiate `X-Inertia: true` JSON vs. initial HTML shell (`resources/views/app.html`), enforce `409` + `X-Inertia-Location` on version mismatch, honor partial reloads (`X-Inertia-Partial-*`), and inject minimal allowlisted shared props (`auth.user`, `team`, `flash`, `errors`).

## 3. Reuse Liberu's Inertia React or Vue frontend verbatim

Do **not** create a Rust-specific frontend framework or fork UI components:

- Follow [INERTIA.md §2–§4](INERTIA.md#2-install-one-frontend-adapter) to install React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`), Vite 7, TypeScript strict config, and `resources/css/app.css` theme tokens.
- Install reusable capability UI packages (`@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia`) via npm and register their exported pages explicitly in `resources/js/app.tsx` or `resources/js/app.ts`.
- Read `public/build/manifest.json` in `resources/views/app.html` (or proxy to Vite's dev server when `APP_ENV=local` and a dev hot-file is present).
- If SSR is required, follow [INERTIA.md §8](INERTIA.md#8-add-ssr-deliberately-if-required) and forward SSR render requests from Rust to the supervised Node Inertia SSR process with a strict timeout and client-render fallback.

## 4. Implement a capability crate (`module-{capability}-laravel-rust`)

1. Read the capability's `features/{stem}.md`, `core/{stem}.md`, `api/{stem}.md`, and `react/{stem}.md` (or `vue/{stem}.md`) plans plus `SOURCE-MAPPING.md`.
2. Scaffold from `module-boilerplate-laravel-rust` as a library crate (`liberu-{capability}`) with zero dependency on the host binary crate.
3. Own SQL migrations (`team_id` indexed first, ULID PKs, integer minor-unit money), domain value objects/state machines, policy traits, transactional actions + outbox events, and authorized cursor-paginated queries.
4. Expose Axum Inertia handlers invoking public actions/queries directly (no loopback REST JSON) returning `Inertia::render(...)` or `303 See Other` redirects, plus optional `/api/v1` routes conforming 100% to [architecture/API.md](../../architecture/API.md).
5. Mount the capability's router, migrations, and job handlers in the host's composition root.

## 5. Verify and release

```bash
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
cargo llvm-cov --workspace --lcov --output-path lcov.info
cargo audit
npm ci && npm run typecheck && npm run build
```

Verify a full vertical journey (authenticated session → team-scoped read → CSRF-protected mutation → `303` redirect → updated props), two-team concealment (`404`), validation error bags (`422`), stale revision conflicts (`409`/`412`), clean locked builds (`Cargo.lock` + `package-lock.json`), and container/deployment smoke checks.
