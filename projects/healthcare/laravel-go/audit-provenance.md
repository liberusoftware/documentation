# Liberu Health Laravel Go: Audit, Provenance & Record Signing

- **Go Module:** `github.com/liberusoftware/module-healthcare-audit-provenance-laravel-go`
- **Host:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md) · [Inertia React](../react/audit-provenance.md) · [LARAVEL-GO.md](../../../standards/LARAVEL-GO.md)

## Go Implementation Specification
- **Domain & pgx:** Implement embedded SQL migrations for `audit_events, provenance_records, record_signatures, amendment_history, retention_policies`, context-aware transactional actions + outbox events, and policy interfaces enforcing `TeamContext` + ABAC.
- **Chi + Filament Go + Inertia 3:** Expose `http.Handler` Inertia controllers and `filament-laravel-go` panel resources/actions paired with `@liberusoftware/module-healthcare-audit-provenance-react-inertia`, plus optional `/api/v1/healthcare/audit` parity.
- **Verification:** `gofmt`, `go vet ./...`, `golangci-lint`, `go test -race ./...`, two-team `404` concealment, and `npm run typecheck && npm run build`.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
