# Liberu Health Laravel Inertia 3 + React 19.2: Observations, Vitals, Allergies & Procedures

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/observations-allergies.md) · [Core](../core/observations-allergies.md) · [API](../api/observations-allergies.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Props:** Consume server-allowlisted Inertia props (`snake_case` DTOs) for `observations, vital_sign_sets, allergies, adverse_reactions, procedures`; never duplicate clinical logic, ABAC, or tenant checks on the client.
- **Forms & Concurrency:** Inertia `useForm` / React 19.2 hooks with `Idempotency-Key`, inline `422` validation, and `409`/`412` stale-state conflict recovery banners.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA keyboard/ARIA support, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
