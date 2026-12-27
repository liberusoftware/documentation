# Liberu Health Laravel Go: Medication Catalogue & Prescribing

- **Go Module:** `github.com/liberusoftware/module-healthcare-medication-prescribing-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md) · [Inertia React](../react/medication-prescribing.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `medication_products, medication_requests, prescription_items, medication_statements, reconciliations`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-medication-prescribing-react-inertia`, plus optional `/api/v1/clinical/medications` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
