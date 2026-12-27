# Liberu Health — Development & Assurance Guide

## Overview
Liberu Health is structured as a modular platform across 26 healthcare capabilities and 12 application host technologies. Every capability is specified across domain (`core/`), HTTP/FHIR (`api/`), and presentation layers (`filament/`, `livewire/`, `react/`, `vue/`, `laravel-rust/`, `laravel-go/`, `nextjs/`, `nuxt/`, `react-native/`, `flutter/`).

## Mandatory Engineering & Clinical Safety Gates
1. **No production PHI in development/test:** Use synthetic data exclusively outside production.
2. **Server-owned authority:** Domain invariants, RBAC+ABAC, `tenant_id`/`organisation_id` isolation, and audit/provenance live exclusively in the backend (`laravel-api`, `laravel-filament`, `laravel-rust`, or `laravel-go`).
3. **Immutable signed records:** Corrections append a new version with author, timestamp, and reason.
4. **Release gates:** M0–M5 milestones in [IMPLEMENTATION-PLAN.md](IMPLEMENTATION-PLAN.md) and CSO/DPIA sign-off in [SAFETY-AND-REGULATORY.md](SAFETY-AND-REGULATORY.md).
