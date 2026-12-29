# SOCIAL NETWORK — Dart Desktop adapter

**Status:** Native-host planning index. This page does not assert that a product-specific Dart host or capability package has been implemented.

## Host boundary

The Dart Desktop application is a separate native client for Linux, macOS and Windows. It consumes the product's versioned Laravel API and does not duplicate server-side domain rules, authorization, tenant resolution, financial invariants or audit ownership. Keep its application identity, native plugins, storage and release process distinct from the general Flutter mobile host.

## Implementation references

- [Product scope](../SOCIAL-NETWORK.md)
- [Dart standard](../../../standards/DART.md)
- [Dart presentation runbook](../../../guides/presentation/DART.md)
- [Mobile and desktop architecture](../../../architecture/MOBILE.md)
- [API architecture](../../../architecture/API.md)
- [Dart desktop wayfinder](../../wayfinders/dart-desktop.md)

## Required delivery evidence

Record the actual repository and commit, supported Dart/Flutter versions, native platform targets, API contract version, typed DTO validation, secure credential storage, tenant-scoped cache behavior, offline/idempotent mutation recovery, permissions and deep links, accessibility, physical-device/OS test results, signing and release artifacts. Desktop acceptance also covers keyboard/focus navigation, resizing, file/print/export and multi-window concurrency. Mobile acceptance also covers safe areas, process death, background/resume and platform permissions.

A directory index is not evidence of a published host or implemented feature. Keep unavailable capabilities explicitly marked as planned until source and test evidence exist.
