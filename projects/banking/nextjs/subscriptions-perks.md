# Liberu Banking Next.js + React: Membership Plans, Cashback & Rewards

- **Host repository:** [`project-banking-next-react`](https://github.com/liberusoftware/project-banking-next-react)
- **Specs:** [Feature](../features/subscriptions-perks.md) · [Core](../core/subscriptions-perks.md) · [API](../api/subscriptions-perks.md)

## Next.js App Router & BFF Specification
- **Server/Client Boundary:** Server Components fetch initial read views via BFF proxy; Client Components handle interactive forms/modals against `/api/v1/banking/plans` with `Idempotency-Key`.
- **Session & Security:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store bearer tokens in `localStorage`); strict CSP and PII redaction in error boundaries.
- **UX States:** Loading Suspense fallbacks, empty states, `422` validation, `403` denied, and `409`/`412` conflict recovery.
