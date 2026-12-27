# Liberu Music Label Laravel + Inertia 3 + React 19.2: Marketing, EPKs & Promo Campaigns

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/marketing-promo.md) · [Core](../core/marketing-promo.md) · [API](../api/marketing-promo.md)

## Presentation & Boundary Contract
- **Scope:** Release campaign timelines, pre-save links, electronic press kits (EPKs), watermarked promo links, and press outreach.
- **Contract:** Consumes `/api/v1/label/marketing` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
