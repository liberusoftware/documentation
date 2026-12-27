# Liberu Health Laravel Go: Laboratory Analytics, QC & Result Escalation

- **Go Module:** `github.com/liberusoftware/module-healthcare-laboratory-analytics-results-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md) · [Inertia React](../react/laboratory-analytics-results.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `lab_worklists, qc_runs, lab_results, result_components, critical_escalations, lab_reports`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-laboratory-analytics-results-react-inertia`, plus optional `/api/v1/laboratory/results` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
