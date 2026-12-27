# Liberu Music Label React Native + Expo: Roster, Artists & Collaborators

- **Host repository:** [`project-music-label-mobile-react`](https://github.com/liberusoftware/project-music-label-mobile-react)
- **Specs:** [Feature](../features/roster-artists.md) · [Core](../core/roster-artists.md) · [API](../api/roster-artists.md)

## Presentation & Boundary Contract
- **Scope:** Artist profiles, bands, producers, songwriters, IPI/ISNI identifiers, tax/payout profiles, and collaborator split defaults.
- **Contract:** Consumes `/api/v1/label/artists` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
