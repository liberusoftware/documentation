# Liberu Health Laravel Go: Emergency Department & Theatre Workflows

- **Go Module:** `github.com/liberusoftware/module-healthcare-hospital-emergency-theatre-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md) · [Inertia React](../react/hospital-emergency-theatre.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `ed_attendances, triage_assessments, theatre_sessions, surgical_cases, perioperative_checklists`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-hospital-emergency-theatre-react-inertia`, plus optional `/api/v1/hospital/acute` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
