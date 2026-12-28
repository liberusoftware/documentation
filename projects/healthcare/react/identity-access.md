# Liberu Health Laravel Inertia 3 + React 19.2: Identity & Access Governance

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/identity-access.md) · [Core](../core/identity-access.md) · [API](../api/identity-access.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Props:** Consume server-allowlisted Inertia props (`snake_case` DTOs) for `users, sessions, mfa_factors, abac_policies, break_glass_events, access_reviews`; never duplicate clinical logic, ABAC, or tenant checks on the client.
- **Forms & Concurrency:** Inertia `useForm` / React 19.2 hooks with `Idempotency-Key`, inline `422` validation, and `409`/`412` stale-state conflict recovery banners.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA keyboard/ARIA support, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
