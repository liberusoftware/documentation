# Liberu Music Label Laravel + Inertia 3 + React 19.2: Label Imprints, Tenancy & Audit Governance

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/label-governance-audit.md) · [Core](../core/label-governance-audit.md) · [API](../api/label-governance-audit.md)

## Presentation & Boundary Contract
- **Scope:** Multi-imprint tenant isolation, rights-change audit trails, financial payout approvals, and compliance exports.
- **Contract:** Consumes `/api/v1/label/governance` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
