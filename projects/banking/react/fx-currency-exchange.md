# Liberu Banking Laravel Inertia 3 + React 19.2: Real-Time FX & Multi-Currency Exchange

- **Host repository:** [`project-banking-laravel-inertia-react`](https://github.com/liberusoftware/project-banking-laravel-inertia-react)
- **Specs:** [Feature](../features/fx-currency-exchange.md) · [Core](../core/fx-currency-exchange.md) · [API](../api/fx-currency-exchange.md)

## Inertia 3 + React 19.2 Specification
- **Pages & Typed Props:** Server-allowlisted Inertia props only (`snake_case` DTOs); zero raw model serialization and zero client-side ledger/FX math.
- **Forms & Mutations:** Inertia `useForm` / React 19.2 `useActionState` with `Idempotency-Key` headers, inline `422` validation mapping, and `409`/`412` stale-state reload prompts.
- **States & Accessibility:** Explicit loading skeletons, empty states, `403` denied views, WCAG 2.2 AA keyboard/ARIA compliance, and no PII/tokens in URLs or `localStorage`.
