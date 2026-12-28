# Liberu Banking Flutter & Dart Mobile/Desktop: Fraud Detection, AML & Regulatory Hooks

- **Host repositories:** [`project-banking-mobile-flutter`](https://github.com/liberusoftware/project-banking-mobile-flutter) · [`project-banking-dart-mobile`](https://github.com/liberusoftware/project-banking-dart-mobile) · [`project-banking-dart-desktop`](https://github.com/liberusoftware/project-banking-dart-desktop)
- **Specs:** [Feature](../features/fraud-aml-compliance.md) · [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md)

## Flutter Mobile & Dart Desktop Specification
- **Adaptive UI:** Mobile uses bottom-tab/stack navigation; **Dart Desktop** provides multi-pane master-detail views, keyboard shortcuts, multi-window support, and statement PDF export/printing.
- **State & Networking:** Riverpod/Bloc controllers + `dio` client consuming `/api/v1/banking/compliance` with `Idempotency-Key` and `ETag`/`If-Match` interceptors; `flutter_secure_storage` + biometric/passkey SCA step-up.
- **Verification:** `flutter test` widget/unit tests covering loading, empty, `403`, `409`/`412`, `422`, and accessibility semantics.
