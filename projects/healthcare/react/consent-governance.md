# Liberu Health Laravel + Inertia 3 + React 19.2: Consent, Legal Basis & Disclosure

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/consent-governance.md) · [Core](../core/consent-governance.md) · [API](../api/consent-governance.md)

## Presentation & Boundary Contract
- **Scope:** Patient consent records, UK GDPR Article 6/9 legal bases, confidentiality flags, disclosure logs, and data-subject rights.
- **Entities / API:** Consumes `/api/v1/healthcare/consent` (FHIR: `Consent`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
