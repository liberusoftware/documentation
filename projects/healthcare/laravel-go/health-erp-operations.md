# Liberu Health Laravel Go: Liberu Health ERP (Finance, Workforce & Assets)

- **Go Module:** `github.com/liberusoftware/module-healthcare-health-erp-operations-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/health-erp-operations.md) · [API](../api/health-erp-operations.md) · [Inertia React](../react/health-erp-operations.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `health_invoices, insurer_claims, purchase_orders, rota_assignments, medical_assets, contracts`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-health-erp-operations-react-inertia`, plus optional `/api/v1/health-erp` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
