# Liberu Health Laravel + Inertia 3 + React 19.2: Identity & Access Governance

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/identity-access.md) · [Core](../core/identity-access.md) · [API](../api/identity-access.md)

## Presentation & Boundary Contract
- **Scope:** Workforce & patient authentication, MFA, OIDC/OAuth2, RBAC+ABAC policy evaluation, step-up auth, and time-limited break-glass access.
- **Entities / API:** Consumes `/api/v1/healthcare/identity` (FHIR: `N/A (OIDC/OAuth2 + SMART on FHIR scopes)`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
