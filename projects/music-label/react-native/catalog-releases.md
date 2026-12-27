# Liberu Music Label React Native + Expo: Catalog, Releases, Tracks & Identifiers

- **Host repository:** [`project-music-label-mobile-react`](https://github.com/liberusoftware/project-music-label-mobile-react)
- **Specs:** [Feature](../features/catalog-releases.md) · [Core](../core/catalog-releases.md) · [API](../api/catalog-releases.md)

## Presentation & Boundary Contract
- **Scope:** Release lifecycle (albums, EPs, singles), tracklists, UPC/EAN, ISRC, ISWC, master/artwork metadata, and release versioning.
- **Contract:** Consumes `/api/v1/label/catalog` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
