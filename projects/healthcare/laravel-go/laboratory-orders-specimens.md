# Liberu Health Laravel Go: Laboratory Orders & Specimen Chain of Custody

- **Go Module:** `github.com/liberusoftware/module-healthcare-laboratory-orders-specimens-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md) · [Inertia React](../react/laboratory-orders-specimens.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `lab_orders, specimens, specimen_containers, custody_events, accession_records`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-laboratory-orders-specimens-react-inertia`, plus optional `/api/v1/laboratory/orders` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
