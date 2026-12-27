# Liberu Health Laravel Go: Pharmacy Dispensing & Clinical Screening

- **Go Module:** `github.com/liberusoftware/module-healthcare-pharmacy-dispensing-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md) · [Inertia React](../react/pharmacy-dispensing.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `dispense_orders, clinical_checks, dispenses, substitutions, counselling_records, claims`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-pharmacy-dispensing-react-inertia`, plus optional `/api/v1/pharmacy/dispensing` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
