# Liberu Music: Core

<!-- catalogue-status:start -->
This index preserves **22 module documents/spellings**. Counts are specifications, not released packages or deployed features. Exact source identities and aliases are in the [source map](../SOURCE-MAPPING.md); [shared ownership](../../../architecture/SHARED-MODULES.md) and [Next.js adapter homes](../../../modules/nextjs/OWNERSHIP.md) prevent alternate spellings from becoming competing implementations.
<!-- catalogue-status:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

Laravel packages own persisted project metadata and application policy. Native engine components own audio-thread execution; their source/runtime boundary must be specified separately.

See the [independent module technical specifications](../MODULE-SPECIFICATIONS.md) for module ownership, runtime boundaries, invariants, dependencies and verification gates. See [product scope](../MUSIC.md), [architecture](../ARCHITECTURE.md), [surface support](../PRESENTATION.md) and [foundation adoption](../FOUNDATION.md). All 22 capabilities have a plan here; a plan does not imply equal feature support on every surface.

| Module document | Source/target reference | Related plans |
| --- | --- | --- |
| [Arrangement and Audio Editing — Core](arrangement.md) | [Target/source map](../SOURCE-MAPPING.md#arrangement) | [api](../api/arrangement.md) · [nextjs](../nextjs/arrangement.md) |
| [Audio Devices and Monitoring — Core](audio-devices.md) | [Target/source map](../SOURCE-MAPPING.md#audio-devices) | [api](../api/audio-devices.md) · [nextjs](../nextjs/audio-devices.md) |
| [Audio Engine and Transport — Core](audio-engine.md) | [Target/source map](../SOURCE-MAPPING.md#audio-engine) | [api](../api/audio-engine.md) · [nextjs](../nextjs/audio-engine.md) |
| [Automation and Modulation — Core](automation-modulation.md) | [Target/source map](../SOURCE-MAPPING.md#automation-modulation) | [api](../api/automation-modulation.md) · [nextjs](../nextjs/automation-modulation.md) |
| [Clip Launcher and Scenes — Core](clip-launcher.md) | [Target/source map](../SOURCE-MAPPING.md#clip-launcher) | [api](../api/clip-launcher.md) · [nextjs](../nextjs/clip-launcher.md) |
| [Collaboration and Review — Core](collaboration.md) | [Target/source map](../SOURCE-MAPPING.md#collaboration) | [api](../api/collaboration.md) · [nextjs](../nextjs/collaboration.md) |
| [Composition, Chords and Score — Core](composition-score.md) | [Target/source map](../SOURCE-MAPPING.md#composition-score) | [api](../api/composition-score.md) · [nextjs](../nextjs/composition-score.md) |
| [Controllers and Hardware Integration — Core](controllers.md) | [Target/source map](../SOURCE-MAPPING.md#controllers) | [api](../api/controllers.md) · [nextjs](../nextjs/controllers.md) |
| [Audio Effects and Amp Processing — Core](effects.md) | [Target/source map](../SOURCE-MAPPING.md#effects) | [api](../api/effects.md) · [nextjs](../nextjs/effects.md) |
| [Export, Mastering and Delivery — Core](export-mastering.md) | [Target/source map](../SOURCE-MAPPING.md#export-mastering) | [api](../api/export-mastering.md) · [nextjs](../nextjs/export-mastering.md) |
| [Instruments and Samplers — Core](instruments.md) | [Target/source map](../SOURCE-MAPPING.md#instruments) | [api](../api/instruments.md) · [nextjs](../nextjs/instruments.md) |
| [Live Performance and Setlists — Core](live-performance.md) | [Target/source map](../SOURCE-MAPPING.md#live-performance) | [api](../api/live-performance.md) · [nextjs](../nextjs/live-performance.md) |
| [Media Library and Content — Core](media-library.md) | [Target/source map](../SOURCE-MAPPING.md#media-library) | [api](../api/media-library.md) · [nextjs](../nextjs/media-library.md) |
| [MIDI and Expressive Editing — Core](midi-sequencing.md) | [Target/source map](../SOURCE-MAPPING.md#midi-sequencing) | [api](../api/midi-sequencing.md) · [nextjs](../nextjs/midi-sequencing.md) |
| [Mixer and Routing — Core](mixer-routing.md) | [Target/source map](../SOURCE-MAPPING.md#mixer-routing) | [api](../api/mixer-routing.md) · [nextjs](../nextjs/mixer-routing.md) |
| [Plugin Hosting and Isolation — Core](plugin-hosting.md) | [Target/source map](../SOURCE-MAPPING.md#plugin-hosting) | [api](../api/plugin-hosting.md) · [nextjs](../nextjs/plugin-hosting.md) |
| [Presets, Racks and Templates — Core](presets.md) | [Target/source map](../SOURCE-MAPPING.md#presets) | [api](../api/presets.md) · [nextjs](../nextjs/presets.md) |
| [Projects and Sessions — Core](projects.md) | [Target/source map](../SOURCE-MAPPING.md#projects) | [api](../api/projects.md) · [nextjs](../nextjs/projects.md) |
| [Recording and Take Comping — Core](recording.md) | [Target/source map](../SOURCE-MAPPING.md#recording) | [api](../api/recording.md) · [nextjs](../nextjs/recording.md) |
| [Offline Storage and Synchronization — Core](sync-offline.md) | [Target/source map](../SOURCE-MAPPING.md#sync-offline) | [api](../api/sync-offline.md) · [nextjs](../nextjs/sync-offline.md) |
| [Tempo, Meter and Groove — Core](tempo-groove.md) | [Target/source map](../SOURCE-MAPPING.md#tempo-groove) | [api](../api/tempo-groove.md) · [nextjs](../nextjs/tempo-groove.md) |
| [Video and Timecode — Core](video-timecode.md) | [Target/source map](../SOURCE-MAPPING.md#video-timecode) | [api](../api/video-timecode.md) · [nextjs](../nextjs/video-timecode.md) |
