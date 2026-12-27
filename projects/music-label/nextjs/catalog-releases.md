# Liberu Music Label Next.js + React: Catalog, Releases, Tracks & Identifiers

- **Host repository:** [`project-music-label-next-react`](https://github.com/liberusoftware/project-music-label-next-react)
- **Specs:** [Feature](../features/catalog-releases.md) · [Core](../core/catalog-releases.md) · [API](../api/catalog-releases.md)

## Presentation & Boundary Contract
- **Scope:** Release lifecycle (albums, EPs, singles), tracklists, UPC/EAN, ISRC, ISWC, master/artwork metadata, and release versioning.
- **Contract:** Consumes `/api/v1/label/catalog` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
