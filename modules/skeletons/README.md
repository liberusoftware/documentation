# Capability module repositories

Applications use `project-`; independent reusable packages use `module-`. This catalog maps **658 documented capability/source groups** across **11 presentations** (including full-stack **Laravel Rust** and **Laravel Go**, which reuse Liberu's Inertia 3 React/Vue frontend packages). Documented aliases share their canonical capability home; distinct source identities and naming conflicts remain explicit instead of being silently merged.

The complete matrix contains **7,238 module repository slots**: **5,220 published skeletons**, **454 verified existing source repositories**, **1,559 planned skeletons** (including newly aligned Boilerplate/payment/passkey/affiliate/referral/catering capabilities and the new Laravel Rust and Laravel Go layers), and **5 publish-error slots** requiring retry. A repository link appears only after remote publication or an existing-source check; planned and unverified names remain plain text.

| Presentation | Catalog | Published skeletons | Verified existing source | Planned skeletons | Publish errors |
| --- | --- | ---: | ---: | ---: | ---: |
| Laravel · Filament | [658 capabilities](laravel-filament.md) | 177 | 454 | 27 | 0 |
| Laravel · Inertia · Vue | [658 capabilities](laravel-inertia-vue.md) | 631 | 0 | 27 | 0 |
| Laravel · Inertia · React | [658 capabilities](laravel-inertia-react.md) | 630 | 0 | 27 | 1 |
| Laravel · Rust | [658 capabilities](laravel-rust.md) | 0 | 0 | 658 | 0 |
| Laravel · Go | [658 capabilities](laravel-go.md) | 0 | 0 | 658 | 0 |
| Nuxt · Vue | [658 capabilities](nuxt-vue.md) | 631 | 0 | 27 | 0 |
| Next.js · React | [658 capabilities](next-react.md) | 631 | 0 | 27 | 0 |
| React Native · Expo | [658 capabilities](mobile-react.md) | 630 | 0 | 27 | 1 |
| Flutter · Mobile | [658 capabilities](mobile-flutter.md) | 630 | 0 | 27 | 1 |
| Dart · Desktop | [658 capabilities](dart-desktop.md) | 630 | 0 | 27 | 1 |
| Dart · Mobile | [658 capabilities](dart-mobile.md) | 630 | 0 | 27 | 1 |

## Use and verify

Start a capability package from its matching [module foundation](../../projects/REPOSITORIES.md#reusable-module-foundations). Follow the package README, `AGENTS.md`, public owner contracts and the layer runbook. PHP packages use Composer; JavaScript/TypeScript libraries use npm; Dart/Flutter packages use pub metadata; Laravel Rust crates use Cargo; Laravel Go modules use Go modules. Keep application navigation, session integration, platform identity and deployment outside reusable capability code.

Each new package records its exact source/plan key and foundation commit in `module-skeleton.json`. Type/source checks and clean-consumer template checks cover the package setup; they do not establish authorization behavior, API compatibility, physical-device behavior or signed releases. Existing source repositories retain their implementations and actual package identities. Recheck current manifests and releases before adoption.

The [machine-readable snapshot](../../architecture/module-skeleton-repositories.json) records the same matrix and verified publication state. Regenerate these catalogs with `python3 tools/sync_skeleton_catalogs.py` after updating source mappings or Next.js ownership groups.
