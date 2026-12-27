# Liberu Health Laravel + Inertia 3 + React 19.2: Audit, Provenance & Record Signing

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/audit-provenance.md) · [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md)

## Presentation & Boundary Contract
- **Scope:** Append-only tamper-evident clinical audit log, record provenance, digital signatures, version history, and amendment reasons.
- **Entities / API:** Consumes `/api/v1/healthcare/audit` (FHIR: `Provenance, AuditEvent`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
