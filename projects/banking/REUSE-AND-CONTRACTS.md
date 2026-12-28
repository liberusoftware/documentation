# Liberu Banking — Module Reuse & Contract Extensions

Liberu Banking reuses existing Liberu foundation modules directly and integrates with sibling Liberu products via explicit contracts.

## 1. Direct Drop-In Foundation Modules (from Boilerplate)
- `identity-core`, `organizations-teams` (personal/business/tenant scoping), `roles-permissions`, `files-media` (encrypted KYC docs & receipts), `audit` (extended with hash-chaining), `notifications`, `webhooks`, `settings`, `search`, `import-export`.

## 2. Reused via Contracts / Extensions (Do NOT Direct-Drop-In)
| Source Project | Module / Capability | Why Contract/Extension Is Required | Banking Adapter Contract |
| --- | --- | --- | --- |
| Accounting ERP | `accounting` GL & tax | Banking double-entry sub-ledger has real-time holds & multi-rail settlement semantics. | `AccountingJournalContract` bridging `double-entry-ledger` & `business-banking` -> Accounting GL |
| Billing | `billing` subscriptions & invoices | Metal/Ultra plans and merchant payment links require banking allowance & fee-tier sync. | `BillingSubscriptionContract` & `BillingInvoiceContract` in `subscriptions-perks` & `business-banking` |
| CRM | `crm` customer & support cases | Financial support & VIP/business relationship teams require masked PII & compliance hold visibility. | `CrmContactContract` in `customer-kyc-onboarding` |
