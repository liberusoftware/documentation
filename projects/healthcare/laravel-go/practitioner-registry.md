# Liberu Health Full-Stack Laravel Go: Practitioner Registry & Registrations

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/practitioner-registry.md) · [Core](../core/practitioner-registry.md) · [API](../api/practitioner-registry.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/practitioners` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `practitioners, practitioner_registrations, qualifications, practitioner_affiliations` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Practitioner, PractitionerRole`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
