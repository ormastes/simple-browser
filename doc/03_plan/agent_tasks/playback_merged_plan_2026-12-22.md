# Browser playback: merged plan

22 December 2026 KST. This repository's part of the Simple release 1.0.0 merged plan
(`ormastes/simple` PR #19513, `doc/03_plan/release/1.0.0/merged_session_plan_2026-12-22.md`;
SimpleOS part: `ormastes/simple-os` `doc/03_plan/os/display_scanout_merged_plan_2026-12-22.md`).

## State

- The browser product code lives here. `simple/src/app/browser` is `phase1_frozen`.
- Playback building blocks are still stdlib-side in `ormastes/simple` (`release/1.0.0`): fragmented MP4, HLS and DASH
  acquisition, AAC-LC and H.264 header parsing (#19471), ProRes BrowserSession first frames (#19461), and
  NVDEC AVC (#19500). None of these yet decodes full frames under qualification.

## Next

1. Wait for the Simple codec lane: AAC-LC spectral decoding and H.264 slice reconstruction and conformance.
2. Wait for SimpleOS clear-guest scanout (real-firmware QEMU, then a physical monitor).
3. Then qualify public YouTube in Simple Browser inside SimpleOS on Spark.
   Protected playback on native Spark Linux needs an approved provider and authentic output-protection observations.
