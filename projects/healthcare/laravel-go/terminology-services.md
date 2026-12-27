# Liberu Health Laravel Go: Terminology & Code Systems

- **Go Module:** `github.com/liberusoftware/module-healthcare-terminology-services-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/terminology-services.md) · [API](../api/terminology-services.md) · [Inertia React](../react/terminology-services.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `code_systems, code_system_versions, concepts, value_sets, concept_maps`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-terminology-services-react-inertia`, plus optional `/api/v1/healthcare/terminology` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Pin terminology release versions per record; preserve original code, system version, and display text.
