# Liberu Health API: Patient Wellness, Heart Rate & Wearable Telemetry

- **Package identifier:** `module-healthcare-patient-wellness-wearables-api`
- **Route namespace:** `/api/v1/patient/wellness`
- **FHIR R4 / Exchange:** `Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan`
- **Core domain:** [core/patient-wellness-wearables.md](../core/patient-wellness-wearables.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/patient/wellness` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/patient/wellness` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/patient/wellness/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/patient/wellness/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Observation (heart-rate, exercise-session, vital-signs), Device, CarePlan` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Tag all wearable/patient-logged data with patient-reported/device provenance (never conflate with clinician-verified vitals); prompts/reminders must never autonomously alter doses or diagnose; no PHI in push notifications or crash telemetry.
