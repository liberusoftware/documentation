# Liberu Health Laravel Inertia 3 + React 19.2: Consent, Legal Basis & Disclosure

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/consent-governance.md) · [Core](../core/consent-governance.md) · [API](../api/consent-governance.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Props:** Consume server-allowlisted Inertia props (`snake_case` DTOs) for `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests`; never duplicate clinical logic, ABAC, or tenant checks on the client.
- **Forms & Concurrency:** Inertia `useForm` / React 19.2 hooks with `Idempotency-Key`, inline `422` validation, and `409`/`412` stale-state conflict recovery banners.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA keyboard/ARIA support, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
