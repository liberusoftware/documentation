# Liberu Health Laravel + Inertia 3 + React 19.2: Clinical Documents & Attachments

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/clinical-documents.md) · [Core](../core/clinical-documents.md) · [API](../api/clinical-documents.md)

## Presentation & Boundary Contract
- **Scope:** Structured clinical documents, letters, PDF/CDA generation, scanned attachments, and encrypted object-storage metadata.
- **Entities / API:** Consumes `/api/v1/healthcare/documents` (FHIR: `DocumentReference, Binary`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
