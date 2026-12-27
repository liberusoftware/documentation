# Liberu Health Laravel Go: Pharma Product Master & Batch Genealogy

- **Go Module:** `github.com/liberusoftware/module-healthcare-pharma-manufacturing-batch-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md) · [Inertia React](../react/pharma-manufacturing-batch.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-pharma-manufacturing-batch-react-inertia`, plus optional `/api/v1/pharma/manufacturing` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
