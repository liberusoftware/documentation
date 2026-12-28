# Liberu Health Flutter & Dart Mobile/Desktop: Audit, Provenance & Record Signing

- **Host repositories:** [`project-healthcare-mobile-flutter`](https://github.com/liberusoftware/project-healthcare-mobile-flutter) · [`project-healthcare-dart-mobile`](https://github.com/liberusoftware/project-healthcare-dart-mobile) · [`project-healthcare-dart-desktop`](https://github.com/liberusoftware/project-healthcare-dart-desktop)
- **Authoritative specs:** [Feature](../features/audit-provenance.md) · [Core](../core/audit-provenance.md) · [API](../api/audit-provenance.md)

## Flutter Mobile & Dart Desktop Specification
- **Adaptive UI:** Mobile uses bottom-tab/stack navigation; **Dart Desktop** provides multi-pane clinical/operational layouts, keyboard shortcuts, and governed PDF/label printing.
- **State & Networking:** Riverpod/Bloc controllers + `dio` client consuming `/api/v1/healthcare/audit` (`Provenance, AuditEvent`) with `Idempotency-Key` & `If-Match` interceptors; `flutter_secure_storage` + biometric/step-up auth; zero PHI in crash/analytics logs.
- **Verification & Safety:** `flutter test` widget/unit tests covering loading, empty, `403`, `409`/`412`, `422`, WCAG 2.2 AA / native accessibility, and `Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.`
