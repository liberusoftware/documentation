# Liberu Music Label Nuxt 4 + Vue: Sync Licensing & PRO/CMO Publishing

- **Host repository:** [`project-music-label-nuxt-vue`](https://github.com/liberusoftware/project-music-label-nuxt-vue)
- **Specs:** [Feature](../features/sync-publishing.md) · [Core](../core/sync-publishing.md) · [API](../api/sync-publishing.md)

## Presentation & Boundary Contract
- **Scope:** Sync briefs, track pitching, cue sheets, sync quotes/licenses, and PRO/CMO registrations (PRS, PPL, MCPS, ASCAP, BMI).
- **Contract:** Consumes `/api/v1/label/sync` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
