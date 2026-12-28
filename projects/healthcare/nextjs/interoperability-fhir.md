# Liberu Health Next.js + React: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Host repository:** [`project-healthcare-next-react`](https://github.com/liberusoftware/project-healthcare-next-react)
- **Authoritative specs:** [Feature](../features/interoperability-fhir.md) · [Core](../core/interoperability-fhir.md) · [API](../api/interoperability-fhir.md)

## Next.js App Router & BFF Specification
- **BFF & Rendering:** Server Components fetch initial views via BFF proxy against `/fhir/R4` (`Bundle, CapabilityStatement, ImagingStudy`); Client Components handle interactive forms with `Idempotency-Key` and `If-Match`.
- **Session & PHI Protection:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store tokens or PHI in `localStorage`/URLs); strict CSP and PHI-scrubbed error boundaries.
- **UX States:** Loading Suspense fallbacks, empty, `403`, `409`/`412`, `422`, and WCAG 2.2 AA accessibility.
- **Safety:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
