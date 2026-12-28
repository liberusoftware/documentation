# Liberu Health Full-Stack Laravel Go: Audit, Provenance & Record Signing

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/audit-provenance.md) · [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/audit` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `audit_events, provenance_records, record_signatures, amendment_history, retention_policies` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Provenance, AuditEvent`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
