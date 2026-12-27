# Liberu Music Label Laravel + Inertia 3 + Vue 3: Roster, Artists & Collaborators

- **Host repository:** [`project-music-label-laravel-inertia-vue`](https://github.com/liberusoftware/project-music-label-laravel-inertia-vue)
- **Specs:** [Feature](../features/roster-artists.md) · [Core](../core/roster-artists.md) · [API](../api/roster-artists.md)

## Presentation & Boundary Contract
- **Scope:** Artist profiles, bands, producers, songwriters, IPI/ISNI identifiers, tax/payout profiles, and collaborator split defaults.
- **Contract:** Consumes `/api/v1/label/artists` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
