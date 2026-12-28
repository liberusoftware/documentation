# Liberu Health Laravel Inertia 3 + React 19.2: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/interoperability-fhir.md) · [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Props:** Consume server-allowlisted Inertia props (`snake_case` DTOs) for `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters`; never duplicate clinical logic, ABAC, or tenant checks on the client.
- **Forms & Concurrency:** Inertia `useForm` / React 19.2 hooks with `Idempotency-Key`, inline `422` validation, and `409`/`412` stale-state conflict recovery banners.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA keyboard/ARIA support, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
