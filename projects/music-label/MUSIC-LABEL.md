# Liberu Music Label — Product & Functional Scope

## Purpose
Provide independent record labels, imprints, distributors, and artist managers with end-to-end A&R intake, catalog/ISRC/UPC management, master & publishing split governance, DDEX distribution, royalty accounting & recoupment, sync licensing, touring/merch operations, and an artist self-service portal.

## Relationship to Liberu Music DAW
Liberu Music Label is **strictly independent** from [Liberu Music DAW](../music/MUSIC.md). Artists may produce audio in any DAW (including Liberu Music DAW). Integration with Liberu Music DAW occurs solely through the optional, read-only [`daw-release-bridge`](features/daw-release-bridge.md) contract (`DawMasterHandoffContract`), never by coupling label tables or workflows into the DAW codebase.

## Actors
Label executives & imprint admins; A&R managers; catalog & release managers; business & legal affairs; royalty accountants; sync & marketing managers; artists, songwriters & managers; external DSP/PRO partners.

## Technical specification authority

The authoritative module-by-module design is maintained in [Independent Module Technical Specifications](MODULE-SPECIFICATIONS.md), alongside this product scope and the [cross-project module ownership and duplication analysis](../../architecture/CROSS-PROJECT-MODULE-REUSE.md). Use those documents when implementing package boundaries, data ownership, public contracts, invariants, dependencies and acceptance tests. A specification is not proof that a package is implemented or released.
