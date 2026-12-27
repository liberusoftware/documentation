# Liberu Music Label Laravel + Inertia 3 + Vue 3: DDEX Delivery & DSP Distribution

- **Host repository:** [`project-music-label-laravel-inertia-vue`](https://github.com/liberusoftware/project-music-label-laravel-inertia-vue)
- **Specs:** [Feature](../features/ddex-distribution.md) · [Core](../core/ddex-distribution.md) · [API](../api/ddex-distribution.md)

## Presentation & Boundary Contract
- **Scope:** DDEX ERN/DSR generation, DSP delivery pipelines (Spotify, Apple Music, etc.), release scheduling, embargoes, and takedowns.
- **Contract:** Consumes `/api/v1/label/distribution` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
