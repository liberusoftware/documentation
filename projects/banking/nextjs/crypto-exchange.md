# Liberu Banking Next.js + React: Crypto Wallet, Spot Exchange & Staking

- **Host repository:** [`project-banking-next-react`](https://github.com/liberusoftware/project-banking-next-react)
- **Specs:** [Feature](../features/crypto-exchange.md) · [Core](../core/crypto-exchange.md) · [API](../api/crypto-exchange.md)

## Next.js App Router & BFF Specification
- **Server/Client Boundary:** Server Components fetch initial read views via BFF proxy; Client Components handle interactive forms/modals against `/api/v1/banking/crypto` with `Idempotency-Key`.
- **Session & Security:** `HttpOnly`, `Secure`, `SameSite=Lax` BFF cookies (never store bearer tokens in `localStorage`); strict CSP and PII redaction in error boundaries.
- **UX States:** Loading Suspense fallbacks, empty states, `422` validation, `403` denied, and `409`/`412` conflict recovery.
