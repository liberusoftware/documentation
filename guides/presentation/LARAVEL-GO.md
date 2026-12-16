# Implement a Full-Stack Application with Laravel Go and Inertia 3

## Liberu boilerplate and skeleton repositories

Every product has a dedicated **Laravel Go** full-stack host specification and matching capability module skeleton entries:

- **Application template:** [`project-boilerplate-laravel-go`](https://github.com/liberusoftware/project-boilerplate-laravel-go) (product hosts: `project-{product}-laravel-go` in [REPOSITORIES.md](../../projects/REPOSITORIES.md#full-stack-laravel-applications)).
- **Reusable module foundation:** [`module-boilerplate-laravel-go`](https://github.com/liberusoftware/module-boilerplate-laravel-go) (`github.com/liberusoftware/module-boilerplate-laravel-go`).
- **Capability module skeleton catalog:** [Laravel Go (`laravel-go.md`)](../../modules/skeletons/laravel-go.md) (`module-{capability}-laravel-go`).
- **Wayfinder specification:** [laravel-go.md](../../projects/wayfinders/laravel-go.md).
- **Reused Inertia frontend runbook:** [INERTIA.md](INERTIA.md) (`@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia`).

Follow the [foundation steps](README.md) and [Laravel Go standard](../../standards/LARAVEL-GO.md) first. Laravel Go is a self-contained full-stack host: Go owns routing, sessions/CSRF, tenancy (`teams.id`), authorization, embedded SQL migrations, worker queues, optional `/api/v1` endpoints, and Inertia 3 responses, while the browser UI reuses Liberu's existing React 19.2 or Vue 3 Inertia specifications without duplicating frontend architecture.

## 1. Initialize the Go full-stack host

```bash
git clone https://github.com/liberusoftware/project-boilerplate-laravel-go.git
cd project-boilerplate-laravel-go
cp .env.example .env
go test -race ./...
npm ci
npm run typecheck
npm run build
```

1. Confirm `go.mod` pins the supported Go `go` and `toolchain` versions and `go.sum` is committed.
2. Configure `DATABASE_URL`, `SESSION_SECRET`, `APP_ENCRYPTION_KEY`, and `APP_URL` in local `.env` (never commit secrets).
3. Run host migrations (`go run ./cmd/app migrate`) before launching the HTTP server (`go run ./cmd/app serve`) and background worker (`go run ./cmd/app queue:work`).

## 2. Configure the Inertia 3 server middleware in Go

Assemble the `http.Handler` middleware chain once in `internal/http/router.go` in strict order:

1. `RequestID` — validate/generate `X-Correlation-ID` and `X-Request-ID`, injecting them into `r.Context()` and `slog` structured logs.
2. `Session` + `CSRF` — `HttpOnly`, `Secure`, `SameSite=Lax` cookies and CSRF verification on state-changing web routes.
3. `TeamContext` — verify active `team_user` membership for the authenticated actor and attach an immutable `TeamContext` to `r.Context()` (fail closed on invalid/missing membership).
4. `Inertia` — compute the asset version hash from `public/build/manifest.json`, negotiate `X-Inertia: true` JSON vs. initial HTML shell (`resources/views/app.html`), return `409` + `X-Inertia-Location` on stale assets, filter partial reloads (`X-Inertia-Partial-*`), and populate minimal allowlisted shared props (`auth.user`, `team`, `flash`, `errors`).

## 3. Reuse Liberu's Inertia React or Vue frontend verbatim

Do **not** create a Go-specific frontend framework or duplicate UI components:

- Follow [INERTIA.md §2–§4](INERTIA.md#2-install-one-frontend-adapter) to install React 19.2 (`@inertiajs/react`) or Vue 3 (`@inertiajs/vue3`), Vite 7, TypeScript strict config, and `resources/css/app.css` theme tokens.
- Install reusable capability UI packages (`@liberusoftware/module-{capability}-react-inertia` or `@liberusoftware/module-{capability}-vue-inertia`) via npm and register their exported pages explicitly in `resources/js/app.tsx` or `resources/js/app.ts`.
- Parse `public/build/manifest.json` when rendering `resources/views/app.html` in production (and connect to Vite's dev server only in local development).
- If SSR is required, follow [INERTIA.md §8](INERTIA.md#8-add-ssr-deliberately-if-required) and forward SSR requests from Go to the supervised Node Inertia SSR service with a strict `context.WithTimeout` and graceful CSR fallback.

## 4. Implement a capability module (`module-{capability}-laravel-go`)

1. Read the capability's `features/{stem}.md`, `core/{stem}.md`, `api/{stem}.md`, and `react/{stem}.md` (or `vue/{stem}.md`) plans plus `SOURCE-MAPPING.md`.
2. Scaffold from `module-boilerplate-laravel-go` with module path `github.com/liberusoftware/module-{capability}-laravel-go` and zero imports from any host `cmd/` or `internal/` package.
3. Own embedded SQL migrations (`team_id` indexed first, ULID PKs, `int64` minor-unit money), domain value objects/state machines, policy interfaces, transactional actions + outbox events, and authorized cursor-paginated queries.
4. Expose `http.Handler` Inertia handlers calling public actions/queries directly (no loopback REST JSON) returning `inertia.Render(...)` or `303 See Other` redirects, plus optional `/api/v1` handlers conforming 100% to [architecture/API.md](../../architecture/API.md).
5. Wire the module's routes, migrations, and worker handlers in `internal/bootstrap/`.

## 5. Verify and release

```bash
test -z "$(gofmt -l .)"
go vet ./...
golangci-lint run
go test -race -count=1 -coverprofile=coverage.out ./...
govulncheck ./...
npm ci && npm run typecheck && npm run build
```

Verify a full vertical journey (authenticated session → team-scoped read → CSRF-protected mutation → `303` redirect → updated props), two-team concealment (`404`), validation error bags (`422`), stale revision conflicts (`409`/`412`), clean locked builds (`go.sum` + `package-lock.json`), and container/deployment smoke checks.
