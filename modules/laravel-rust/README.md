# Laravel Rust full-stack module implementations

**Laravel Rust** delivers Liberu's full-stack modular architecture on a compiled **Rust (Axum / Tokio / SQLx)** backend while **directly reusing Liberu's existing Inertia 3 React 19.2 and Vue 3 frontend specifications and npm packages** (`@liberusoftware/module-{capability}-react-inertia` and `@liberusoftware/module-{capability}-vue-inertia`).

- **Standard:** [LARAVEL-RUST.md](../../standards/LARAVEL-RUST.md) · [INERTIA.md](../../standards/INERTIA.md) · [API.md](../../architecture/API.md)
- **Implementation runbook:** [LARAVEL-RUST.md](../../guides/presentation/LARAVEL-RUST.md) · [INERTIA.md](../../guides/presentation/INERTIA.md)
- **Wayfinder specification:** [laravel-rust.md](../../projects/wayfinders/laravel-rust.md)
- **Capability skeleton catalog:** [modules/skeletons/laravel-rust.md](../skeletons/laravel-rust.md) (`module-{capability}-laravel-rust` / Cargo crate `liberu-{capability}`)

## Project scopes and reused specifications

Each Laravel Rust capability crate implements the domain model, migrations, policies, actions, queries, jobs, Inertia 3 server handlers, and optional `/api/v1` parity from the project's `core/` and `api/` plans, paired with the reused Inertia frontend from `react/` or `vue/`:

| Project | Host repository | Core domain plans | API plans | Reused Inertia React plans | Reused Inertia Vue plans |
| --- | --- | --- | --- | --- | --- |
| Boilerplate | `project-boilerplate-laravel-rust` | [68 core](../../projects/boilerplate/core/README.md) | [68 API](../../projects/boilerplate/api/README.md) | [68 React](../../projects/boilerplate/react/README.md) | [68 Vue](../../projects/boilerplate/vue/README.md) |
| Accounting ERP | `project-accounting-erp-laravel-rust` | [241 core](../../projects/accounting/core/README.md) | [241 API](../../projects/accounting/api/README.md) | [241 React](../../projects/accounting/react/README.md) | [241 Vue](../../projects/accounting/vue/README.md) |
| Automation | `project-automation-laravel-rust` | [57 core](../../projects/automation/core/README.md) | [57 API](../../projects/automation/api/README.md) | [57 React](../../projects/automation/react/README.md) | [57 Vue](../../projects/automation/vue/README.md) |
| Billing | `project-billing-laravel-rust` | [82 core](../../projects/billing/core/README.md) | [82 API](../../projects/billing/api/README.md) | [82 React](../../projects/billing/react/README.md) | [82 Vue](../../projects/billing/vue/README.md) |
| Browser Game | `project-browser-game-laravel-rust` | [61 core](../../projects/browser-game/core/README.md) | [61 API](../../projects/browser-game/api/README.md) | [61 React](../../projects/browser-game/react/README.md) | [61 Vue](../../projects/browser-game/vue/README.md) |
| CMS | `project-cms-laravel-rust` | [249 core](../../projects/cms/core/README.md) | [249 API](../../projects/cms/api/README.md) | [249 React](../../projects/cms/react/README.md) | [249 Vue](../../projects/cms/vue/README.md) |
| Control Panel | `project-control-panel-laravel-rust` | [61 core](../../projects/control-panel/core/README.md) | [61 API](../../projects/control-panel/api/README.md) | [61 React](../../projects/control-panel/react/README.md) | [61 Vue](../../projects/control-panel/vue/README.md) |
| CRM | `project-crm-laravel-rust` | [218 core](../../projects/crm/core/README.md) | [218 API](../../projects/crm/api/README.md) | [218 React](../../projects/crm/react/README.md) | [218 Vue](../../projects/crm/vue/README.md) |
| Ecommerce | `project-ecommerce-laravel-rust` | [108 core](../../projects/ecommerce/core/README.md) | [108 API](../../projects/ecommerce/api/README.md) | [108 React](../../projects/ecommerce/react/README.md) | [108 Vue](../../projects/ecommerce/vue/README.md) |
| Enterprise SAP | `project-enterprise-sap-laravel-rust` | [16 core](../../projects/sap/core/README.md) | [16 API](../../projects/sap/api/README.md) | [16 React](../../projects/sap/react/README.md) | [16 Vue](../../projects/sap/vue/README.md) |
| Genealogy | `project-genealogy-laravel-rust` | [62 core](../../projects/genealogy/core/README.md) | [62 API](../../projects/genealogy/api/README.md) | [62 React](../../projects/genealogy/react/README.md) | [62 Vue](../../projects/genealogy/vue/README.md) |
| Healthcare | `project-healthcare-laravel-rust` | [Healthcare core](../../projects/healthcare/core/README.md) | [Healthcare API](../../projects/healthcare/api/README.md) | [Healthcare React](../../projects/healthcare/react/README.md) | [Healthcare Vue](../../projects/healthcare/vue/README.md) |
| Liberu Platform | `project-liberu-official-laravel-rust` | [4 core](../../projects/liberu/core/README.md) | [4 API](../../projects/liberu/api/README.md) | [4 React](../../projects/liberu/react/README.md) | [4 Vue](../../projects/liberu/vue/README.md) |
| Maintenance | `project-maintenance-laravel-rust` | [60 core](../../projects/maintenance/core/README.md) | [60 API](../../projects/maintenance/api/README.md) | [60 React](../../projects/maintenance/react/README.md) | [60 Vue](../../projects/maintenance/vue/README.md) |
| Music DAW | `project-music-daw-laravel-rust` | [22 core](../../projects/music/core/README.md) | [22 API](../../projects/music/api/README.md) | [22 React](../../projects/music/react/README.md) | [22 Vue](../../projects/music/vue/README.md) |
| Music Label | `project-music-label-laravel-rust` | [14 core](../../projects/music-label/core/README.md) | [14 API](../../projects/music-label/api/README.md) | [14 React](../../projects/music-label/react/README.md) | [14 Vue](../../projects/music-label/vue/README.md) |
| Real Estate | `project-real-estate-laravel-rust` | [65 core](../../projects/real-estate/core/README.md) | [65 API](../../projects/real-estate/api/README.md) | [65 React](../../projects/real-estate/react/README.md) | [65 Vue](../../projects/real-estate/vue/README.md) |
| Social Network | `project-social-network-laravel-rust` | [59 core](../../projects/social-network/core/README.md) | [59 API](../../projects/social-network/api/README.md) | [59 React](../../projects/social-network/react/README.md) | [59 Vue](../../projects/social-network/vue/README.md) |
