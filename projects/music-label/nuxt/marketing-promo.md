# Liberu Music Label Nuxt 4 + Vue: Marketing, EPKs & Promo Campaigns

- **Host repository:** [`project-music-label-nuxt-vue`](https://github.com/liberusoftware/project-music-label-nuxt-vue)
- **Specs:** [Feature](../features/marketing-promo.md) · [Core](../core/marketing-promo.md) · [API](../api/marketing-promo.md)

## Presentation & Boundary Contract
- **Scope:** Release campaign timelines, pre-save links, electronic press kits (EPKs), watermarked promo links, and press outreach.
- **Contract:** Consumes `/api/v1/label/marketing` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
