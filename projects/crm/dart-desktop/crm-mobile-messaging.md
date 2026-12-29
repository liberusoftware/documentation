# Crm Mobile Messaging — Dart Desktop adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `crm-mobile-messaging`
**Host repository:** [`project-crm-dart-desktop`](https://github.com/liberusoftware/project-crm-dart-desktop)
**Capability module package:** [`module-crm-mobile-messaging-dart-desktop`](https://github.com/liberusoftware/module-crm-mobile-messaging-dart-desktop) (`module_crm_mobile_messaging_dart_desktop`)
**Host source status:** Host application scaffold exists; product-specific capability implementation remains unverified.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Consent-aware SMS/MMS/WhatsApp/push campaigns**
- **Templates**
- **Short links**
- **Keywords**
- **Opt-in/out**
- **Quiet hours**
- **Sender governance**
- **Delivery/reply handling**

### Adapter boundary

Linux/macOS/Windows native client; consume typed API contracts and keep platform storage, lifecycle, keyboard/focus, files and printing in the desktop host.

Do not infer routes, DTO fields, database tables, screens or state transitions from the capability label. Derive transport fields from the versioned API schema and map only to observed domain actions, queries, policies and invariants. Where the source mapping has no evidence, record a proposed design separately and label it as proposed.

### Required implementation and verification evidence

- Pin the host and capability-module repository commit SHAs and list concrete source entry points.
- Record request/response DTOs, validation, authorization, tenant context, idempotency, concurrency and error mappings.
- Link capability-specific handlers/screens, repositories/services and tests; a manifest, registration constant or generated README is not implementation evidence.
- Demonstrate contract, authorization, tenant-isolation, failure/retry, migration and end-to-end tests, with successful build/test logs.
- Document configuration, secrets, observability, deployment, rollback and supported platform/runtime versions.

### Observed domain and transport source evidence

| Observed core query | Public method signatures |
| --- | --- |
| [CampaignQuery.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Queries/CampaignQuery.php) | `public function forTeam(int $teamId)` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateCampaign.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Actions/CreateCampaign.php) | `public function __construct(private readonly MobileMessagingPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): MessagingCampaign` |
| [RecordMessage.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Actions/RecordMessage.php) | `public function __construct(private readonly MobileMessagingPolicy $policy)`<br>`public function execute(int $teamId, int $userId, MessagingCampaign $campaign, array $input): MessagingMessage` |
| [UpsertContactConsent.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Actions/UpsertContactConsent.php) | `public function __construct(private readonly MobileMessagingPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): MessagingContact` |
| [MobileMessagingPolicy.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Services/MobileMessagingPolicy.php) | `public function canManage(int $teamId, int $userId): bool` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [MessagingCampaign.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Models/MessagingCampaign.php) | No literal fillable array detected; inspect the model and API schema. |
| [MessagingContact.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Models/MessagingContact.php) | No literal fillable array detected; inspect the model and API schema. |
| [MessagingMessage.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Models/MessagingMessage.php) | No literal fillable array detected; inspect the model and API schema. |
| [MessagingTemplate.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-mobile-messaging/src/Models/MessagingTemplate.php) | No literal fillable array detected; inspect the model and API schema. |
<!-- layer-implementation-plan:end -->
