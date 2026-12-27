# Liberu Health Laravel + Inertia 3 + React 19.2: Pharma QMS, Deviations, CAPA & Submissions

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/pharma-quality-regulatory.md) · [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md)

## Presentation & Boundary Contract
- **Scope:** In-process controls, deviations, CAPA, change control, QP quality release, stability studies, and regulatory submissions.
- **Entities / API:** Consumes `/api/v1/pharma/quality` (FHIR: `RegulatedAuthorization, Task`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
