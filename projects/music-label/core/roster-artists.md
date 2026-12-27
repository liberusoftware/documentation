# Liberu Music Label Core: Roster, Artists & Collaborators

- **Package identifier:** `module-music-label-roster-artists`
- **Category:** Label Core
- **Feature spec:** [features/roster-artists.md](../features/roster-artists.md)

## Domain & Persistence Contract
- **Owns:** Artist profiles, bands, producers, songwriters, IPI/ISNI identifiers, tax/payout profiles, and collaborator split defaults.
- **Entities / Tables:** `artists, artist_members, collaborators, ipi_isni_identifiers, artist_tax_profiles` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `imprint_id` indexed first, integer minor-unit money `i64`/`int64` + ISO-4217 currency, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; idempotency keys on financial/delivery mutations.
- **Authorization:** Server-side RBAC + imprint/artist-scope policies; cross-tenant lookups return `404`.
