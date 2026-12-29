# Liberu technology and solution map

This is the root catalogue for the solutions Liberu offers, the technology used to deliver each solution, and the documentation/repository that owns it. Choose the solution scope first, then select the presentation adapter required by the application surface.

## Solution portfolio

These are documented application solutions and target scopes. Source availability varies by project; the [commit-pinned source inventory](architecture/SOURCE-INVENTORY.md) identifies the application repositories and observed source locations. Documentation coverage does not prove every package or adapter is released.

| Solution | What it provides | Application repository | Scope documentation |
| --- | --- | --- | --- |
| Boilerplate | Shared Laravel foundation, identity, teams, settings, tenancy, policies, queues and observability | [Laravel/Filament foundation](https://github.com/liberusoftware/project-boilerplate-laravel-filament) | [Boilerplate](projects/boilerplate/BOILERPLATE.md) |
| CMS | Structured content, publishing, media, multisite and headless delivery | [CMS application](https://github.com/liberusoftware/project-cms-laravel-filament) | [CMS](projects/cms/CMS.md) |
| CRM | Customer data, sales, marketing, service and relationship workspaces | [CRM application](https://github.com/liberusoftware/project-crm-laravel-filament) | [CRM](projects/crm/CRM.md) |
| Billing | Products, subscriptions, invoicing, payments, provisioning and portals | [Billing application](https://github.com/liberusoftware/project-billing-laravel-filament) | [Billing](projects/billing/BILLING.md) |
| Accounting | Ledgers, banking, tax, expenses, close management and reporting | [Accounting application](https://github.com/liberusoftware/project-accounting-erp-laravel-filament) | [Accounting](projects/accounting/ACCOUNTING.md) |
| Ecommerce | Catalog, checkout, orders, fulfillment, returns and omnichannel commerce | [Ecommerce application](https://github.com/liberusoftware/project-ecommerce-laravel-filament) | [Ecommerce](projects/ecommerce/ECOMMERCE.md) |
| Control Panel | Hosting, infrastructure, DNS, mail, databases, containers, backups and security | [Control Panel](https://github.com/liberusoftware/project-control-panel-laravel-filament) | [Control Panel](projects/control-panel/CONTROL-PANEL.md) |
| Automation | Governed workflows, provider-neutral AI, approvals, evaluation and connectors | [Automation](https://github.com/liberusoftware/project-automation-laravel-filament) | [Automation](projects/automation/AUTOMATION.md) |
| Browser Game | Accounts, worlds, quests, combat, economy and live operations | [Browser Game](https://github.com/liberusoftware/project-browser-game-laravel-filament) | [Browser Game](projects/browser-game/BROWSER-GAME.md) |
| Genealogy | People, relationships, evidence, DNA, places and research | [Genealogy](https://github.com/liberusoftware/project-genealogy-laravel-filament) | [Genealogy](projects/genealogy/GENEALOGY.md) |
| Maintenance | Assets, work orders, inspections, scheduling, inventory and compliance | [Maintenance](https://github.com/liberusoftware/project-maintenance-laravel-filament) | [Maintenance](projects/maintenance/MAINTENANCE.md) |
| Real Estate | Properties, parties, listings, viewings, valuations, offers and lettings | [Real Estate](https://github.com/liberusoftware/project-real-estate-laravel-filament) | [Real Estate](projects/real-estate/REAL-ESTATE.md) |
| SAP-style Enterprise Suite | Finance, procurement, inventory, projects, service, people, assets and governance | [Enterprise SAP](https://github.com/liberusoftware/project-enterprise-sap-laravel-filament) | [SAP](projects/sap/SAP.md) |
| Social Network | Profiles, graph, publishing, feeds, communities, messaging, moderation and analytics | [Social Network](https://github.com/liberusoftware/project-social-network-laravel-filament) | [Social Network](projects/social-network/SOCIAL-NETWORK.md) |
| Liberu Music DAW | Recording, composition, sound design, mixing, mastering and native audio | [Music DAW](https://github.com/liberusoftware/project-music-daw-laravel-filament) | [Music DAW](projects/music/MUSIC.md) |
| Liberu Platform | Cross-product orchestration, executive insights, workflow reconciliation and care | [Liberu Platform](https://github.com/liberusoftware/project-liberu-official-laravel-filament) | [Liberu Platform](projects/LIBERU.md) |
| **Liberu Health** | Shared healthcare and pharmaceutical platform for clinical, hospital, pharmacy, laboratory, pharma, patient, doctor and health ERP workflows | [Healthcare Filament](https://github.com/liberusoftware/project-healthcare-laravel-php-filament) | [Liberu Health](projects/healthcare/README.md) |
| **Liberu Music Label** | Independent record label, A&R, catalog/ISRC/UPC, rights/splits, DDEX distribution, sync publishing, and royalty management (complements Music DAW via explicit contracts) | [Music Label Filament](https://github.com/liberusoftware/project-music-label-laravel-php-filament) | [Liberu Music Label](projects/music-label/README.md) |
| **Liberu Banking** | Revolut/Wise-inspired online banking, multi-currency accounts & IBANs, real-time FX, payments, cards, crypto exchange, fractional shares, and business treasury across desktop, web, and mobile | [Banking Filament](https://github.com/liberusoftware/project-banking-laravel-php-filament) | [Liberu Banking](projects/banking/README.md) |

## Shared API backends

Each product can have a dedicated API composition root for independently deployed clients. Laravel API hosts compose domain packages and HTTP adapters; Next.js, Nuxt, Flutter, React Native and Dart clients consume versioned APIs while retaining independent UI builds/releases. Laravel remains authoritative for authorization, tenancy, business rules and persistence unless a separately approved Rust/Go host implements the same contract.

## Delivery technologies

| Technology solution | Best fit | Liberu specification |
| --- | --- | --- |
| Laravel + PHP | Application composition, domain integration, HTTP, queues, authorization, persistence and APIs | [Modules](architecture/MODULES.md), [API](architecture/API.md) |
| Laravel API | Shared backend for independent clients, OpenAPI 3.1 and FHIR adapters | [API wayfinder](projects/wayfinders/laravel-api.md) |
| Laravel + Filament 5 | Administrative panels, resources, pages, widgets, forms and operational dashboards | [Filament standard](standards/FILAMENT.md) |
| Livewire 4 | Server-driven interactive Laravel UI and presentation state | [Livewire standard](standards/LIVEWIRE.md) |
| React 19.2 + Inertia 3 | Rich Laravel-driven application shells with typed hooks, forms and SSR | [React standard](standards/REACT.md) |
| Vue 3 + Inertia 3 | Rich Laravel-driven shells with Vue SFCs and typed composables | [Vue standard](standards/VUE.md) |
| Next.js + React | Independently deployed React web applications consuming Liberu APIs | [Next.js standard](standards/NEXTJS.md) |
| Nuxt 4 + Vue | Vue SSR applications, public sites and deliberate BFF layers | [Nuxt standard](standards/NUXT.md) |
| React Native + Expo | iOS/Android clients consuming Liberu APIs | [Mobile architecture](architecture/MOBILE.md) |
| Flutter + Dart | iOS/Android and optional desktop/web clients | [Flutter/Dart wayfinder](projects/wayfinders/mobile-flutter.md) |
| Dart Mobile | Separately versioned mobile application/release | [Dart Mobile wayfinder](projects/wayfinders/dart-mobile.md) · [implementation status](architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md) |
| Dart Desktop | Desktop application with keyboard/focus, window and printing requirements | [Dart Desktop wayfinder](projects/wayfinders/dart-desktop.md) · [implementation status](architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md) |
| Full-stack Rust | Axum/Tokio/SQLx host with Inertia 3 React/Vue reuse and API parity | [Rust standard](standards/LARAVEL-RUST.md) |
| Full-stack Go | net/http/Chi/pgx host with Inertia 3 React/Vue reuse and API parity | [Go standard](standards/LARAVEL-GO.md) |
| Vite | Shared asset compilation for Laravel, React/Inertia, Vue/Inertia and themes | [Theme architecture](standards/THEMES.md) |

## Liberu Health technology plan

The initial application host matrix covers Laravel Filament, Laravel API, Laravel Inertia React/Vue, full-stack Rust and Go, Next.js, Nuxt, React Native/Expo, Flutter mobile, Dart mobile and Dart desktop. Livewire is used within the Laravel administrative host unless a separate application boundary is approved. Full details: [healthcare technology implementation](projects/healthcare/TECHNOLOGY-IMPLEMENTATION.md) and [repository plan](projects/healthcare/REPOSITORIES.md).

## Technology repository implementation status

The technology matrix identifies supported host families, not verified implementation completeness. See the [source-verified host inventory](architecture/TECHNOLOGY-IMPLEMENTATION-STATUS.md) and [machine-readable inventory](architecture/technology-implementation-status.json) for repository-by-repository evidence. README-only hosts, generated host scaffolds and registration-only module skeletons must not be described as implemented product capabilities.

## Shared design rules
- Domain modules own business rules, persistence, policies, contracts, events, jobs and recovery semantics.
- Presentation packages consume only public contracts; they do not access private models or another domain's internals.
- Laravel or the approved backend owns authorization, validation and tenant policy. Independently deployed clients also authorize entry points and protect session/cache integration.
- Themes own appearance and declared overrides; all hosts preserve permissions, tenancy, localization, loading/error/empty states and API semantics.
- External technology links identify upstream projects; Liberu documentation and repositories own Liberu-specific behavior.
