# Liberu Banking Livewire 4: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/platform-tenancy-audit.md) · [Core](../core/platform-tenancy-audit.md) · [API](../api/platform-tenancy-audit.md)

## Livewire 4 Component Contract
- **State & Locking:** Server-authoritative state with `#[Locked]` on IDs/tenant keys and `#[Computed]` for derived read projections; zero sensitive PII/PAN in public snapshot properties.
- **Actions & Validation:** Livewire Form Objects delegating directly to `module-banking-platform-tenancy-audit` core actions; every public action calls `$this->authorize(...)`.
- **Real-Time & UX:** Laravel Reverb listeners for live status updates (`immutable_audit_logs: append-only hash chain; jurisdiction_configs: versioned`), `wire:loading` skeletons, `wire:confirm` on destructive/financial actions, and WCAG 2.2 AA markup.
