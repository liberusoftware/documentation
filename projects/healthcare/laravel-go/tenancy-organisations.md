# Liberu Health Laravel Go: Tenancy, Organisations & Locations

- **Go Module:** `github.com/liberusoftware/module-healthcare-tenancy-organisations-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md) · [Inertia React](../react/tenancy-organisations.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `tenants, organisations, sites, departments, locations, care_teams, memberships`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-tenancy-organisations-react-inertia`, plus optional `/api/v1/healthcare/organisations` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
