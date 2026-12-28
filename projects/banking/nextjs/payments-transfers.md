# Liberu Banking Next.js + React: Domestic, SEPA, SWIFT & P2P Payments

- **Host repository:** [`project-banking-next-react`](https://github.com/liberusoftware/project-banking-next-react)
- **Specs:** [Feature](../features/payments-transfers.md) · [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md)

## Next.js App Router & BFF Specification
- **Server/Client Boundary:** Server Components fetch initial read views via BFF proxy; Client Components handle interactive forms/modals against `/api/v1/banking/payments` with `Idempotency-Key`.
- **Session & Security:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store bearer tokens in `localStorage`); strict CSP and PII redaction in error boundaries.
- **UX States:** Loading Suspense fallbacks, empty states, `422` validation, `403` denied, and `409`/`412` conflict recovery.
