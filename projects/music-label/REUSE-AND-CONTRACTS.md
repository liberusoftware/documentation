# Liberu Music Label — Module Reuse & Contract Extensions

Music Label reuses existing Liberu modules where appropriate, distinguishing **direct drop-in foundation modules** from **domain modules that must be consumed via explicit extension contracts** rather than direct drop-in coupling.

## 1. Direct Drop-In Foundation Modules (from Boilerplate)
- `identity-core`, `organizations-teams` (imprints/labels), `roles-permissions`, `files-media` (masters/artwork), `audit`, `notifications`, `webhooks`, `settings`, `search`, `import-export`.

## 2. Reused via Contracts / Extensions (Do NOT Direct-Drop-In)
| Source Project | Module / Capability | Why Contract/Extension Is Required | Music Label Adapter Contract |
| --- | --- | --- | --- |
| Accounting ERP | `accounting` ledgers & payouts | Royalty recoupment, multi-party splits, and withholding tax rules differ from standard AP/AR journals. | `RoyaltyPayoutContract` bridging `royalties-statements` -> Accounting GL/payouts |
| Billing | `billing` invoicing & subscriptions | Label-as-a-service plans and sync license invoices require release/territory line-item metadata. | `BillingInvoiceContract` in `sync-publishing` & `ddex-distribution` |
| CRM | `crm` contacts & pipelines | Press, radio pluggers, sync supervisors, and venues need music-specific roles and pitch history. | `CrmContactContract` extended in `marketing-promo` & `sync-publishing` |
| Ecommerce | `ecommerce` catalog & fulfillment | D2C vinyl/CD/merch/digital bundles tie directly to `catalog-releases` UPC/ISRC and pressing runs. | `CatalogProductContract` + `FulfillmentContract` in `live-touring-merch` |
| CMS | `cms` pages & media | Artist/label microsites & EPKs require controlled release-embargo visibility. | `PublishedPageContract` in `marketing-promo` |
| Music DAW | `music` DAW project | **Must not modify Music DAW.** Optional one-way import of approved bounced masters, stems, and BPM/key/ISRC. | `DawMasterHandoffContract` in `daw-release-bridge` |
