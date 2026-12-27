# Liberu Health Laravel Go: Practitioner Registry & Registrations

- **Go Module:** `github.com/liberusoftware/module-healthcare-practitioner-registry-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md) · [Inertia React](../react/practitioner-registry.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `practitioners, practitioner_registrations, qualifications, practitioner_affiliations`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-practitioner-registry-react-inertia`, plus optional `/api/v1/healthcare/practitioners` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
