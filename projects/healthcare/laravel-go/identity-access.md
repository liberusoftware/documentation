# Liberu Health Full-Stack Laravel Go: Identity & Access Governance

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/identity-access.md) · [Core](../core/identity-access.md) · [API](../api/identity-access.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/identity` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `users, sessions, mfa_factors, abac_policies, break_glass_events, access_reviews` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`N/A (OIDC/OAuth2 + SMART on FHIR scopes)`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
