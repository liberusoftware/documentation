# Liberu Banking API: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Package identifier:** `module-banking-platform-tenancy-audit-api`
- **Route namespace:** `/api/v1/banking/governance`
- **Core domain:** [core/platform-tenancy-audit.md](../core/platform-tenancy-audit.md)

## OpenAPI 3.1 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/banking/governance/config` | Fetch tenant jurisdiction feature flags & active regulatory disclaimers |
| `GET` | `/api/v1/banking/governance/audit-logs` | Query hash-chained audit trail & verify chain integrity |

## HTTP & Security Contract
- **DTOs & Serialization:** Strict `snake_case` request/response DTOs; cursor pagination (`cursor`, `per_page`, `next_cursor`).
- **Concurrency & Idempotency:** `Idempotency-Key` required on all `POST`/`PATCH` financial mutations; `ETag` + `If-Match` for optimistic updates (`409`/`412` on conflict).
- **Error Format:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, and `429` (with IETF `RateLimit` headers).
- **Auth & SCA:** Sanctum / OAuth2 scoped bearer tokens; server-resolved `team_id`; step-up SCA/biometric challenge header on sensitive operations.
