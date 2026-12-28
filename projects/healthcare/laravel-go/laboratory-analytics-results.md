# Liberu Health Full-Stack Laravel Go: Laboratory Analytics, QC & Result Escalation

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/laboratory-analytics-results.md) · [Core](../core/laboratory-analytics-results.md) · [API](../api/laboratory-analytics-results.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/laboratory/results` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `lab_worklists, qc_runs, lab_results, result_components, critical_escalations, lab_reports` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`DiagnosticReport, Observation`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
