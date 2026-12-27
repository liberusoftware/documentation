# Liberu Health Laravel Go: Pharma QMS, Deviations, CAPA & Submissions

- **Go Module:** `github.com/liberusoftware/module-healthcare-pharma-quality-regulatory-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md) · [Inertia React](../react/pharma-quality-regulatory.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `in_process_controls, deviations, capas, change_controls, quality_releases, stability_studies`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-pharma-quality-regulatory-react-inertia`, plus optional `/api/v1/pharma/quality` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
