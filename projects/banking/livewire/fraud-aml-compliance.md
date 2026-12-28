# Liberu Banking Livewire 4: Fraud Detection, AML & Regulatory Hooks

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/fraud-aml-compliance.md) · [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md)

## Livewire 4 Component Contract
- **State & Locking:** Server-authoritative state with `#[Locked]` on IDs/tenant keys and `#[Computed]` for derived read projections; zero sensitive PII/PAN in public snapshot properties.
- **Actions & Validation:** Livewire Form Objects delegating directly to `module-banking-fraud-aml-compliance` core actions; every public action calls `$this->authorize(...)`.
- **Real-Time & UX:** Laravel Reverb listeners for live status updates (`alert: open -> escalated -> cleared | confirmed_fraud; case: open -> investigating -> sar_filed | closed`), `wire:loading` skeletons, `wire:confirm` on destructive/financial actions, and WCAG 2.2 AA markup.
