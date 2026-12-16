# Liberu Music: React + Inertia

<!-- catalogue-status:start -->
This index preserves **22 module documents/spellings**. Counts are specifications, not released packages or deployed features. Exact source identities and aliases are in the [source map](../SOURCE-MAPPING.md); [shared ownership](../../../architecture/SHARED-MODULES.md) and [Next.js adapter homes](../../../modules/nextjs/OWNERSHIP.md) prevent alternate spellings from becoming competing implementations.
<!-- catalogue-status:end -->

Reused verbatim by Laravel PHP (`-laravel-inertia-react`), **Laravel Go** (`-laravel-go`, [standard](../../../standards/LARAVEL-GO.md)), and **Laravel Rust** (`-laravel-rust`, [standard](../../../standards/LARAVEL-RUST.md)) hosts.

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

Laravel-hosted Inertia workspace with client-side timeline components and a local engine bridge.

See [product scope](../MUSIC.md), [architecture](../ARCHITECTURE.md), [surface support](../PRESENTATION.md) and [foundation adoption](../FOUNDATION.md). All 22 capabilities have a plan here; a plan does not imply equal feature support on every surface.

| Module document | Source/target reference | Related plans |
| --- | --- | --- |
| [Arrangement and Audio Editing — React + Inertia](arrangement.md) | [Target/source map](../SOURCE-MAPPING.md#arrangement) | [core](../core/arrangement.md) · [api](../api/arrangement.md) · [nextjs](../nextjs/arrangement.md) |
| [Audio Devices and Monitoring — React + Inertia](audio-devices.md) | [Target/source map](../SOURCE-MAPPING.md#audio-devices) | [core](../core/audio-devices.md) · [api](../api/audio-devices.md) · [nextjs](../nextjs/audio-devices.md) |
| [Audio Engine and Transport — React + Inertia](audio-engine.md) | [Target/source map](../SOURCE-MAPPING.md#audio-engine) | [core](../core/audio-engine.md) · [api](../api/audio-engine.md) · [nextjs](../nextjs/audio-engine.md) |
| [Automation and Modulation — React + Inertia](automation-modulation.md) | [Target/source map](../SOURCE-MAPPING.md#automation-modulation) | [core](../core/automation-modulation.md) · [api](../api/automation-modulation.md) · [nextjs](../nextjs/automation-modulation.md) |
| [Clip Launcher and Scenes — React + Inertia](clip-launcher.md) | [Target/source map](../SOURCE-MAPPING.md#clip-launcher) | [core](../core/clip-launcher.md) · [api](../api/clip-launcher.md) · [nextjs](../nextjs/clip-launcher.md) |
| [Collaboration and Review — React + Inertia](collaboration.md) | [Target/source map](../SOURCE-MAPPING.md#collaboration) | [core](../core/collaboration.md) · [api](../api/collaboration.md) · [nextjs](../nextjs/collaboration.md) |
| [Composition, Chords and Score — React + Inertia](composition-score.md) | [Target/source map](../SOURCE-MAPPING.md#composition-score) | [core](../core/composition-score.md) · [api](../api/composition-score.md) · [nextjs](../nextjs/composition-score.md) |
| [Controllers and Hardware Integration — React + Inertia](controllers.md) | [Target/source map](../SOURCE-MAPPING.md#controllers) | [core](../core/controllers.md) · [api](../api/controllers.md) · [nextjs](../nextjs/controllers.md) |
| [Audio Effects and Amp Processing — React + Inertia](effects.md) | [Target/source map](../SOURCE-MAPPING.md#effects) | [core](../core/effects.md) · [api](../api/effects.md) · [nextjs](../nextjs/effects.md) |
| [Export, Mastering and Delivery — React + Inertia](export-mastering.md) | [Target/source map](../SOURCE-MAPPING.md#export-mastering) | [core](../core/export-mastering.md) · [api](../api/export-mastering.md) · [nextjs](../nextjs/export-mastering.md) |
| [Instruments and Samplers — React + Inertia](instruments.md) | [Target/source map](../SOURCE-MAPPING.md#instruments) | [core](../core/instruments.md) · [api](../api/instruments.md) · [nextjs](../nextjs/instruments.md) |
| [Live Performance and Setlists — React + Inertia](live-performance.md) | [Target/source map](../SOURCE-MAPPING.md#live-performance) | [core](../core/live-performance.md) · [api](../api/live-performance.md) · [nextjs](../nextjs/live-performance.md) |
| [Media Library and Content — React + Inertia](media-library.md) | [Target/source map](../SOURCE-MAPPING.md#media-library) | [core](../core/media-library.md) · [api](../api/media-library.md) · [nextjs](../nextjs/media-library.md) |
| [MIDI and Expressive Editing — React + Inertia](midi-sequencing.md) | [Target/source map](../SOURCE-MAPPING.md#midi-sequencing) | [core](../core/midi-sequencing.md) · [api](../api/midi-sequencing.md) · [nextjs](../nextjs/midi-sequencing.md) |
| [Mixer and Routing — React + Inertia](mixer-routing.md) | [Target/source map](../SOURCE-MAPPING.md#mixer-routing) | [core](../core/mixer-routing.md) · [api](../api/mixer-routing.md) · [nextjs](../nextjs/mixer-routing.md) |
| [Plugin Hosting and Isolation — React + Inertia](plugin-hosting.md) | [Target/source map](../SOURCE-MAPPING.md#plugin-hosting) | [core](../core/plugin-hosting.md) · [api](../api/plugin-hosting.md) · [nextjs](../nextjs/plugin-hosting.md) |
| [Presets, Racks and Templates — React + Inertia](presets.md) | [Target/source map](../SOURCE-MAPPING.md#presets) | [core](../core/presets.md) · [api](../api/presets.md) · [nextjs](../nextjs/presets.md) |
| [Projects and Sessions — React + Inertia](projects.md) | [Target/source map](../SOURCE-MAPPING.md#projects) | [core](../core/projects.md) · [api](../api/projects.md) · [nextjs](../nextjs/projects.md) |
| [Recording and Take Comping — React + Inertia](recording.md) | [Target/source map](../SOURCE-MAPPING.md#recording) | [core](../core/recording.md) · [api](../api/recording.md) · [nextjs](../nextjs/recording.md) |
| [Offline Storage and Synchronization — React + Inertia](sync-offline.md) | [Target/source map](../SOURCE-MAPPING.md#sync-offline) | [core](../core/sync-offline.md) · [api](../api/sync-offline.md) · [nextjs](../nextjs/sync-offline.md) |
| [Tempo, Meter and Groove — React + Inertia](tempo-groove.md) | [Target/source map](../SOURCE-MAPPING.md#tempo-groove) | [core](../core/tempo-groove.md) · [api](../api/tempo-groove.md) · [nextjs](../nextjs/tempo-groove.md) |
| [Video and Timecode — React + Inertia](video-timecode.md) | [Target/source map](../SOURCE-MAPPING.md#video-timecode) | [core](../core/video-timecode.md) · [api](../api/video-timecode.md) · [nextjs](../nextjs/video-timecode.md) |
