# Liberu Music Label Flutter & Dart Mobile/Desktop: Label Imprints, Tenancy & Audit Governance

- **Host repository:** [`project-music-label-mobile-flutter`](https://github.com/liberusoftware/project-music-label-mobile-flutter)
- **Specs:** [Feature](../features/label-governance-audit.md) · [Core](../core/label-governance-audit.md) · [API](../api/label-governance-audit.md)

## Presentation & Boundary Contract
- **Scope:** Multi-imprint tenant isolation, rights-change audit trails, financial payout approvals, and compliance exports.
- **Contract:** Consumes `/api/v1/label/governance` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
