# Liberu Health Laravel Inertia 3 + Vue 3: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
