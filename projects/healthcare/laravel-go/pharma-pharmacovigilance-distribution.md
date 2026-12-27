# Liberu Health Laravel Go: Pharmacovigilance, Recalls & GDP Distribution

- **Go Module:** `github.com/liberusoftware/module-healthcare-pharma-pharmacovigilance-distribution-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md) · [Inertia React](../react/pharma-pharmacovigilance-distribution.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-pharma-pharmacovigilance-distribution-react-inertia`, plus optional `/api/v1/pharma/pharmacovigilance` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
