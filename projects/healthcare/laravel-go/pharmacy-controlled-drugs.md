# Liberu Health Laravel Go: Pharmacy Stock, Batches & Controlled Drugs

- **Go Module:** `github.com/liberusoftware/module-healthcare-pharmacy-controlled-drugs-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md) · [Inertia React](../react/pharmacy-controlled-drugs.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `pharmacy_stock_items, stock_batches, controlled_drug_registers, cd_reconciliations, cold_chain_logs`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-pharmacy-controlled-drugs-react-inertia`, plus optional `/api/v1/pharmacy/inventory` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
