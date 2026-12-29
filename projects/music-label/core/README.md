# Liberu Music Label — Core Domain Modules

Authoritative domain aggregates, value objects, migrations, policies, actions, queries, and outbox events. See the [independent module technical specifications](../MODULE-SPECIFICATIONS.md) for module ownership, lifecycle, rights/royalty invariants, dependencies and verification requirements.

| Module | Category | Scope |
| --- | --- | --- |
| [Roster, Artists & Collaborators](roster-artists.md) | Label Core | Artist profiles, bands, producers, songwriters, IPI/ISNI identifiers, tax/payout profiles, and collaborator split defaults. |
| [A&R Demos & Talent Scouting](ar-demos.md) | Label Core | Demo submission intake, A&R listening queues, scoring, feedback, clearance checks, and signing approval workflows. |
| [Catalog, Releases, Tracks & Identifiers](catalog-releases.md) | Label Core | Release lifecycle (albums, EPs, singles), tracklists, UPC/EAN, ISRC, ISWC, master/artwork metadata, and release versioning. |
| [Rights, Splits & Clearances](rights-licensing.md) | Rights & Legal | Master & publishing ownership splits, territory/term restrictions, sample clearances, and rights-conflict detection. |
| [DDEX Delivery & DSP Distribution](ddex-distribution.md) | Distribution | DDEX ERN/DSR generation, DSP delivery pipelines (Spotify, Apple Music, etc.), release scheduling, embargoes, and takedowns. |
| [Royalties, Recoupment & Statements](royalties-statements.md) | Finance & Royalties | DSP sales/streaming DSR ingestion, advance recoupment, split calculations, artist royalty statements, and payout approvals. |
| [Recording & Distribution Agreements](contracts-agreements.md) | Rights & Legal | Recording contracts, 360 deals, distribution-only deals, advance/recoupment terms, option periods, and e-signature tracking. |
| [Marketing, EPKs & Promo Campaigns](marketing-promo.md) | Marketing & Sync | Release campaign timelines, pre-save links, electronic press kits (EPKs), watermarked promo links, and press outreach. |
| [Sync Licensing & PRO/CMO Publishing](sync-publishing.md) | Marketing & Sync | Sync briefs, track pitching, cue sheets, sync quotes/licenses, and PRO/CMO registrations (PRS, PPL, MCPS, ASCAP, BMI). |
| [Touring, Settlements & Merchandising](live-touring-merch.md) | Commerce & Live | Tour routing, venue settlements, festival appearances, physical vinyl/CD pressing runs, and D2C merch coordination. |
| [Artist & Manager Self-Service Portal](artist-portal.md) | Portals | Artist/manager workspace for release status, pre-release previews, streaming analytics, royalty statements, and asset uploads. |
| [Label & DSP Performance Analytics](label-analytics.md) | Analytics | Cross-DSP streaming telemetry, territory heatmaps, playlist placement tracking, and release ROI attribution. |
| [DAW Master Handoff Bridge (Read-Only Contract)](daw-release-bridge.md) | Integrations | Optional decoupled bridge importing approved master audio, stems, BPM/key, and ISRC metadata from Liberu Music DAW without modifying DAW internals. |
| [Label Imprints, Tenancy & Audit Governance](label-governance-audit.md) | Governance | Multi-imprint tenant isolation, rights-change audit trails, financial payout approvals, and compliance exports. |
