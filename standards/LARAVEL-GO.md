# Liberu Laravel Go Architecture

## Canonical Full-Stack Implementation Specification

**Status:** Source of truth<br>
**Applies to:** All Liberu `project-{product}-laravel-go` full-stack applications and `module-{capability}-laravel-go` Go capability modules<br>
**Target stack:** Go 1.24+ (pinned via `go.mod` `go` + `toolchain` directives), `net/http` / Chi middleware kernel, `pgx` + `sqlc` (or approved repository layer) + versioned SQL migrations, Inertia.js 3 server protocol, reusing Liberu's existing React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`) + Vite 7 frontend standards<br>
**Related specifications:** [INERTIA.md](INERTIA.md) · [REACT.md](REACT.md) · [VUE.md](VUE.md) · [THEMES.md](THEMES.md) · [MODULES.md](../architecture/MODULES.md) · [API.md](../architecture/API.md) · [TENANCY.md](../architecture/TENANCY.md) · [POLICY.md](../architecture/POLICY.md) · [SETTINGS.md](../architecture/SETTINGS.md) · [TESTING.md](TESTING.md)

## 1. Purpose

**Laravel Go** is Liberu's full-stack Go implementation of the Liberu modular application architecture. It brings Laravel's clear application structure, modular service composition, database migrations, durable worker queues, policies, tenancy (`teams.id`), encrypted settings, OpenAPI 3.1 REST APIs, and **Inertia 3 full-stack web delivery** to a fast, simple, statically compiled Go backend—while **directly reusing Liberu's existing Inertia React 19.2 and Vue 3 frontend specifications, components, Vite asset pipeline, and semantic theme tokens**.

A `project-{product}-laravel-go` host is a **self-contained full-stack application** (not an API-only client of `project-{product}-laravel-api`). Its Go backend owns domain rules, persistence, authentication, tenancy, authorization, background jobs, optional `/api/v1` endpoints, and Inertia 3 responses.

The governing rule is:

> Go owns domain capabilities, persistence, authorization, tenancy, jobs, and Inertia 3 / `/api/v1` transport; the frontend reuses Liberu's existing Inertia React/Vue specifications and packages without duplicating frontend architecture.

## 2. Naming and repository conventions

| Concern | GitHub repository (`liberusoftware/*`) | Go module path (`go.mod`) | Local / workspace path |
| --- | --- | --- | --- |
| Boilerplate application | `project-boilerplate-laravel-go` | `github.com/liberusoftware/project-boilerplate-laravel-go` | Repository root |
| Product application | `project-{product}-laravel-go` | `github.com/liberusoftware/project-{product}-laravel-go` | Repository root |
| Reusable module foundation | `module-boilerplate-laravel-go` | `github.com/liberusoftware/module-boilerplate-laravel-go` | `modules/boilerplate/` |
| Capability module | `module-{capability}-laravel-go` | `github.com/liberusoftware/module-{capability}-laravel-go` | `modules/{capability}/` |
| Reused React Inertia UI | `module-{capability}-react-inertia` | `@liberusoftware/module-{capability}-react-inertia` (npm) | `node_modules/` / host Vite build |
| Reused Vue Inertia UI | `module-{capability}-vue-inertia` | `@liberusoftware/module-{capability}-vue-inertia` (npm) | `node_modules/` / host Vite build |

- Pin the Go version and toolchain in `go.mod` and commit both `go.sum` and `package-lock.json`. Use `go.work` only for local multi-module development (never commit broken local-only `replace` paths in releases).
- Capability modules must **never** import packages from a consuming host's `cmd/` or `internal/` trees (Go's compiler enforces `internal/` boundaries alongside module dependency checks).

## 3. Canonical host and module layout

### Application host (`project-{product}-laravel-go`)

```text
project-{product}-laravel-go/
├── go.mod                     # Go version, toolchain, and locked module dependencies
├── go.sum                     # Committed cryptographic checksums
├── package.json               # private: true; Vite 7 + @inertiajs/{react|vue3}
├── package-lock.json          # Committed frontend lockfile
├── vite.config.ts             # Shared Liberu Inertia + Vite config
├── cmd/
│   └── app/main.go            # CLI entrypoint (serve, migrate, queue:work, schedule:run)
├── internal/
│   ├── bootstrap/             # Wiring, DB pool, session store, module registration
│   ├── http/                  # Host router, middleware chain, Inertia shared props, Problem Details
│   └── telemetry/             # slog structured JSON logging, request_id, OpenTelemetry
├── migrations/                # Host foundation migrations (users, teams, sessions, operations)
├── resources/
│   ├── css/app.css            # Theme tokens entry (per THEMES.md)
│   ├── js/
│   │   ├── app.tsx | app.ts   # Reused Inertia 3 boot (per guides/presentation/INERTIA.md)
│   │   ├── Pages/             # Application page map composing module Inertia pages
│   │   └── Components/        # Application-owned shell/navigation primitives
│   └── views/app.html         # Root HTML template embedding Inertia page JSON + Vite manifest
└── tests/                     # Cross-module host journey, tenancy, and Inertia contract tests
```

### Reusable capability module (`module-{capability}-laravel-go`)

```text
module-{capability}-laravel-go/
├── go.mod                     # github.com/liberusoftware/module-{capability}-laravel-go
├── go.sum
├── module.json                # Shared Liberu module manifest metadata
├── migrations/                # Embedded (go:embed) versioned SQL migrations
├── openapi/v1/{capability}.yaml # Validated OpenAPI 3.1 fragment when /api/v1 is exposed
├── module.go                  # Public Module registration (routes, migrations, jobs, policies)
├── domain/                    # Entities, value objects, invariants, state machines, sentinel errors
├── actions/                   # Explicit mutation use cases (context-aware, transactional, idempotent)
├── queries/                   # Authorized read projections & cursor pagination
├── policies/                  # Authorization interfaces (teams.id + RBAC permissions)
├── persistence/               # pgx/sqlc repositories & transactional outbox writes
├── jobs/                      # Background workers with context propagation
├── inertia/                   # http.Handler Inertia controllers returning allowlisted DTO props
├── api/                       # Optional /api/v1 handlers conforming to architecture/API.md
└── internal/                  # Module-private implementation hidden from consumers
```

## 4. Reusing Liberu's Inertia 3 frontend

Laravel Go **does not invent a separate frontend stack**. It implements the full **Inertia.js v3 server protocol** in Go (`http.Handler` middleware + responder) so that existing React 19.2 (`@inertiajs/react`) and Vue 3 (`@inertiajs/vue3`) module packages and runbooks work identically:

- **Protocol requirements on the Go server:**
  - Detect `X-Inertia: true` requests and respond with `200 OK`, `Content-Type: application/json`, `X-Inertia: true`, and `Vary: X-Inertia`.
  - Compute and compare the Vite asset version hash from `public/build/manifest.json` against `X-Inertia-Version`; respond `409 Conflict` with `X-Inertia-Location` when stale.
  - Support partial reloads (`X-Inertia-Partial-Component`, `X-Inertia-Partial-Data`, `X-Inertia-Partial-Except`) and deferred props so expensive queries run only when requested.
  - Issue `303 See Other` redirects after `PUT`, `PATCH`, and `DELETE` mutations.
  - Flash validation error bags into session state (`errors` prop, honoring `X-Inertia-Error-Bag`) and render allowlisted JSON-tagged Go DTO structs only—never raw database models, secrets, or sensitive credentials.
  - Support optional Node-based Inertia SSR via a bounded-timeout HTTP request to the Vite SSR process with safe client-rendering fallback.
- **Frontend reuse references:** Follow [standards/INERTIA.md](INERTIA.md), [standards/REACT.md](REACT.md), [standards/VUE.md](VUE.md), [standards/THEMES.md](THEMES.md), and [guides/presentation/INERTIA.md](../guides/presentation/INERTIA.md) verbatim for `resources/js/`, Vite, TypeScript strictness, accessibility, and npm package consumption (`@liberusoftware/module-{capability}-react-inertia` / `@liberusoftware/module-{capability}-vue-inertia`).

## 5. Domain, persistence, tenancy, and security rules

- **Tenancy (`teams.id`):** Preserve the exact [TENANCY.md](../architecture/TENANCY.md) contract. Every tenant-owned table includes a non-null `team_id` foreign key to `teams(id)` indexed first. Middleware attaches a typed, immutable `TeamContext` to `r.Context()` only after verifying active `team_user` membership; missing or invalid context fails closed.
- **Authorization & policies:** Pass `ctx context.Context` and `Actor` explicitly into every action, query, handler, and background job; evaluate both team membership/collaboration tier and module-namespaced RBAC permissions (`{module}.{resource}.{action}`). Conceal cross-tenant lookups with `404`.
- **Identifiers & money:** Use ULID primary keys (`CHAR(26)`) and integer minor units (`int64` `AmountMinor` + uppercase ISO-4217 `Currency`)—never `float32`/`float64` for money.
- **Authentication & CSRF:** Use `HttpOnly`, `Secure`, `SameSite=Lax` sessions with CSRF protection on Inertia web mutations, Argon2id password hashing, and OAuth 2 PKCE / hashed Bearer tokens for `/api/v1`.
- **Encrypted settings:** Implement [SETTINGS.md](../architecture/SETTINGS.md) with authenticated encryption (`crypto/cipher` AEAD AES-256-GCM / XChaCha20-Poly1305) and key version metadata; never serialize plaintext secrets into Inertia props, logs, or caches.
- **Jobs, queues, and outbox:** Carry `(team_id, actor_id, correlation_id)` explicitly in job arguments; publish domain events transactionally through an outbox table; handle `ctx.Done()` and OS signals (`SIGINT`/`SIGTERM`) cleanly for zero-drop worker shutdown.
- **Optional `/api/v1` parity:** Any HTTP API exposed by a Laravel Go host must conform 100% to [architecture/API.md](../architecture/API.md) and [standards/API.md](API.md) (OpenAPI 3.1, RFC 9457 Problem Details, `Idempotency-Key`, `If-Match` ETags, cursor pagination, IETF `RateLimit` headers, Standard Webhooks).

## 6. Testing, coverage, and CI quality gates

Every Laravel Go host and capability module runs these required CI gates:

1. **Formatting & static analysis:** `gofmt -l .` (zero diff), `go vet ./...`, and `golangci-lint run`.
2. **Race-checked unit, integration & boundary tests:** `go test -race -count=1 ./...` covering domain invariants, policy denials, two-team cross-tenant isolation, migrations/rollbacks, Inertia protocol headers/props/redirects, idempotency/concurrency, and OpenAPI parity.
3. **Architecture checks:** Verify no module imports host packages, no cross-module private SQL table queries occur, and no unhandled errors or request-scoped global singletons exist.
4. **Coverage gate:** Measure coverage with `go test -race -coverprofile=coverage.out ./...` following [TESTING.md §13](TESTING.md#13-coverage-policy) (100% target for greenfield owned Go code; approved ≥80% upward-ratcheting floor for extractions).
5. **Security & supply chain:** `govulncheck ./...`, plus `npm ci && npm run typecheck && npm run build` for the shared Inertia frontend.
6. **Release discipline:** Bare SemVer tags (`v1.2.3` for Go module proxy compatibility when required by Go's toolchain, or bare `1.2.3` for application hosts—document the exact tag contract in the repository's `CI.md` / release workflow per [CI.md](CI.md) and Go module versioning rules).

## 7. Implementation guide

Follow the step-by-step runbook in [guides/presentation/LARAVEL-GO.md](../guides/presentation/LARAVEL-GO.md), the durable wayfinder specification in [projects/wayfinders/laravel-go.md](../projects/wayfinders/laravel-go.md), and the shared frontend runbook in [guides/presentation/INERTIA.md](../guides/presentation/INERTIA.md).
