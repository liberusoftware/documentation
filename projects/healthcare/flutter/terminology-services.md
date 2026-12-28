# Liberu Health Flutter & Dart Mobile/Desktop: Terminology & Code Systems

- **Host repositories:** [`project-healthcare-mobile-flutter`](https://github.com/liberusoftware/project-healthcare-mobile-flutter) · [`project-healthcare-dart-mobile`](https://github.com/liberusoftware/project-healthcare-dart-mobile) · [`project-healthcare-dart-desktop`](https://github.com/liberusoftware/project-healthcare-dart-desktop)
- **Authoritative specs:** [Feature](../features/terminology-services.md) · [Core](../core/terminology-services.md) · [API](../api/terminology-services.md)

## Flutter Mobile & Dart Desktop Specification
- **Adaptive UI:** Mobile uses bottom-tab/stack navigation; **Dart Desktop** provides multi-pane clinical/operational layouts, keyboard shortcuts, and governed PDF/label printing.
- **State & Networking:** Riverpod/Bloc controllers + `dio` client consuming `/api/v1/healthcare/terminology` (`CodeSystem, ValueSet, ConceptMap`) with `Idempotency-Key` & `If-Match` interceptors; `flutter_secure_storage` + biometric/step-up auth; zero PHI in crash/analytics logs.
- **Verification & Safety:** `flutter test` widget/unit tests covering loading, empty, `403`, `409`/`412`, `422`, WCAG 2.2 AA / native accessibility, and `Pin terminology release versions per record; preserve original code, system version, and display text.`
