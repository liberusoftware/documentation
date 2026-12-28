# Liberu Banking — Development Guide

## Local Environment
1. Provision the target host skeleton from its matching Boilerplate repository.
2. Configure PostgreSQL (with UUIDv7/ULID PKs and `team_id` RLS), Redis (cache/locks/queues only), and S3-compatible encrypted storage.
3. Run migrations and verify Pest 5 / unit / contract / cross-tenant `404` concealment test suites.

## Financial Safety Rules
- Never use `float` / `double` for money, FX amounts, crypto quantities, or fractional shares.
- Every state-changing endpoint must enforce `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Client apps (Next.js, Nuxt, React Native, Flutter, Dart Mobile/Desktop) must never compute authoritative balances, FX fees, or risk scores locally.
