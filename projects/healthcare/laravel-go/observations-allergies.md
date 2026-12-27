# Liberu Health Laravel Go: Observations, Vitals, Allergies & Procedures

- **Go Module:** `github.com/liberusoftware/module-healthcare-observations-allergies-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md) · [Inertia React](../react/observations-allergies.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `observations, vital_sign_sets, allergies, adverse_reactions, procedures`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-observations-allergies-react-inertia`, plus optional `/api/v1/clinical/observations` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
