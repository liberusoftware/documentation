# Liberu Health Laravel + Inertia 3 + React 19.2: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/interoperability-fhir.md) · [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md)

## Presentation & Boundary Contract
- **Scope:** External protocol adapters for FHIR R4/UK Core, HL7 v2 messaging, DICOM/PACS imaging references, and reconciliation.
- **Entities / API:** Consumes `/fhir/R4 & /api/v1/healthcare/interoperability` (FHIR: `Bundle, CapabilityStatement, ImagingStudy`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
