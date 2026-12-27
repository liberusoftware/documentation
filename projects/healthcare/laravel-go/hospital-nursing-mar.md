# Liberu Health Laravel Go: Nursing Observations & eMAR

- **Go Module:** `github.com/liberusoftware/module-healthcare-hospital-nursing-mar-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md) · [Inertia React](../react/hospital-nursing-mar.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `nursing_observations, early_warning_scores, medication_administrations, mar_schedules`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-hospital-nursing-mar-react-inertia`, plus optional `/api/v1/hospital/nursing` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
