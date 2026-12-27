# Liberu Music Label Next.js + React: Artist & Manager Self-Service Portal

- **Host repository:** [`project-music-label-next-react`](https://github.com/liberusoftware/project-music-label-next-react)
- **Specs:** [Feature](../features/artist-portal.md) · [Core](../core/artist-portal.md) · [API](../api/artist-portal.md)

## Presentation & Boundary Contract
- **Scope:** Artist/manager workspace for release status, pre-release previews, streaming analytics, royalty statements, and asset uploads.
- **Contract:** Consumes `/api/v1/label/artist-portal` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
