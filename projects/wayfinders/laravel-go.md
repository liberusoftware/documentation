# Wayfinder technical specification: Laravel Go

This is the technology-specific implementation specification for `laravel-go` project hosts. Product wayfinder issues embed the method and a condensed form of this specification, and link here for the durable reference.

- Boilerplate template: https://github.com/liberusoftware/project-boilerplate-laravel-go
- Reusable module foundation: https://github.com/liberusoftware/module-boilerplate-laravel-go
- Capability skeleton catalog: [`modules/skeletons/laravel-go.md`](../../modules/skeletons/laravel-go.md)
- Specification layer directories in product docs: `core/`, `api/`, and reused Inertia `react/` or `vue/`
- Adapter identity pattern: `module-{capability}-laravel-go`
- Consumes product `-laravel-api`: no (self-contained full-stack host with Inertia 3 + optional `/api/v1` parity)

## Delivery boundary

Self-contained full-stack Go (`net/http`/Chi/pgx) host owning domain rules, tenancy (`teams.id`), sessions/CSRF, embedded migrations, worker queues, optional `/api/v1` parity, and Inertia 3 server responses while reusing Liberu's existing React 19.2 / Vue 3 Inertia frontend specifications and packages.

## Authoritative documentation

- [Laravel Go standard](../../standards/LARAVEL-GO.md)
- [Inertia standard](../../standards/INERTIA.md)
- [React standard](../../standards/REACT.md)
- [Vue standard](../../standards/VUE.md)
- [API architecture](../../architecture/API.md)
- [Themes](../../standards/THEMES.md)
- [Foundation and presentation build](../../guides/presentation/README.md)
- [Laravel Go full-stack runbook](../../guides/presentation/LARAVEL-GO.md)
- [Inertia Vue/React frontend runbook (reused)](../../guides/presentation/INERTIA.md)
- [Module index](../../modules/laravel-go/README.md)
- [Implementation evidence](../../standards/IMPLEMENTATION-EVIDENCE.md)
- [Testing / coverage policy](../../standards/TESTING.md)

## Robust implementation method

1. Start from `project-boilerplate-laravel-go`; verify pinned Go toolchain in `go.mod`, `go.sum`, and `package-lock.json`; configure `.env`; run `go run ./cmd/app migrate`, `go test -race ./...`, and `npm ci && npm run typecheck && npm run build`.
2. Verify the `http.Handler` middleware chain registers RequestID, Session, CSRF, `TeamContext` (`teams.id`), and `Inertia` once in strict order; share only minimal allowlisted actor/team/flash props.
3. Reuse Liberu's existing Inertia 3 frontend verbatim (`guides/presentation/INERTIA.md` §2–§4): React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`), Vite 7 manifest asset versioning (`409` + `X-Inertia-Location`), and semantic theme tokens.
4. For each capability: read `features/`, `core/`, `api/`, and `react/` (or `vue/`) plans plus `SOURCE-MAPPING.md`; scaffold or require `github.com/liberusoftware/module-{capability}-laravel-go` with zero imports from host `cmd/` or `internal/`.
5. Implement embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit money), domain value objects/state machines, policy interfaces, context-aware transactional actions + outbox events, and cursor-paginated queries.
6. Expose `http.Handler` Inertia controllers invoking public actions/queries directly (no loopback REST JSON) returning `inertia.Render(...)` or `303 See Other` redirects, plus optional `/api/v1` endpoints conforming 100% to `architecture/API.md` (OpenAPI 3.1, RFC 9457 Problem Details, `Idempotency-Key`, `If-Match`).
7. Compose the reused `@liberusoftware/module-{capability}-react-inertia` (or `-vue-inertia`) npm pages explicitly under `resources/js/Pages`—never fork domain rules into browser TypeScript.
8. Deliver one vertical journey end-to-end (session + team context → authorized read → CSRF mutation → `303` redirect → updated props) with loading/empty/denied/validation/conflict states and accessibility.
9. Prove evidence: `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race -coverprofile=coverage.out ./...`, `govulncheck ./...`, two-team `404` concealment, clean locked builds, and frontend `npm run typecheck && npm run build`.

## Technical specification

### Host ownership
- This repository is a self-contained full-stack Go application host (`net/http`/Chi/pgx) with Inertia 3 web delivery and optional `/api/v1` parity. It does not proxy domain logic to `-laravel-api`.
- Reusable Go modules (`github.com/liberusoftware/module-{capability}-laravel-go`) own domain rules, embedded migrations, policies, actions, queries, workers, and HTTP handlers; the reused Inertia React/Vue frontend owns UI presentation only.
- Routes, middleware, authentication, tenancy (`teams.id`), validation, redirects, and shared props remain Go server-owned.

### Transport and session
- Web mutations use `HttpOnly`/`Secure`/`SameSite=Lax` session cookies + CSRF + Inertia 3 protocol (`X-Inertia`, `X-Inertia-Version`, partial reloads, deferred props, `303 See Other` redirects).
- Optional `/api/v1` routes conform strictly to `architecture/API.md` and `standards/API.md` (OpenAPI 3.1, RFC 9457 Problem Details, `X-Team-ID`, `Idempotency-Key`, `If-Match`, `RateLimit`, Standard Webhooks).
- Handlers invoke authorized public actions/queries in-process—never loopback REST calls for Inertia visits.

### Package and directory contracts
- Backend capability modules follow `github.com/liberusoftware/module-{capability}-laravel-go` with strict `internal/` encapsulation and zero imports of host packages.
- Frontend UI reuses existing `@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia` packages and `guides/presentation/INERTIA.md`.
- Themes supply semantic tokens via `THEMES.md`; do not invent a Go-specific design system.

### Security and tenancy
- Propagate verified `TeamContext` via `context.Context`; enforce policy interfaces on every query, mutation, background worker, cache, and export; conceal cross-tenant lookups with `404`.
- Allowlist JSON-tagged DTO structs for Inertia props; encrypt settings with AEAD (`crypto/cipher`) + key rotation; avoid request-scoped global state.
- Revision conflicts (`409`/`412`) and duplicate submits (`Idempotency-Key`) must be visible and recoverable without silent overwrite.

### Verification and release
- Enforce `gofmt`, `go vet`, `golangci-lint`, `go test -race -cover` (following `standards/TESTING.md` coverage policy), `govulncheck`, and frontend `npm run typecheck && npm run build`.
- Release from locked `go.sum` + `package-lock.json` with graceful shutdown and migration rollback notes.

## Related

- [Implementation wayfinders guide](../IMPLEMENTATION-WAYFINDERS.md)
- [Issue matrix](../IMPLEMENTATION-ISSUES.md)
- [Repository map](../REPOSITORIES.md)
