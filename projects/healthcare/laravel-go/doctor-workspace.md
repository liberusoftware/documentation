# Liberu Health Full-Stack Laravel Go: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/doctor-workspace` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Task, Communication, DiagnosticReport`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
