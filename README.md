# Simple Browser (`simple-browser`)

Canonical repository for Simple Browser (with Ego), combining the historical root example snapshot (`4d8394fcbc06c317b04c9242ba7de3abb49397d5`) with the `release/1.0.0` product tree under `src/app/browser/` (38 files from `ormastes/simple` @ `e4b3a8fa0fbc2dae61c081ce1db44860a0d17571`).

- **Package manifest:** `package.sdn` (`id: simple-browser`, `name: simple-browser`)
- **Phase 1 SDK verification (`rc-1.0.0-rc.74` `linux-aarch64`):** `compile src/app/browser/browser_types.spl --format=smf` PASS (`exit 0`, `sha256: 7abf723d679af9b091503034213e5158440e3abfdc21b8460816d081de641af2`); deliberate arity error -> `exit 1`.

## 10-Site Web Variety Rendering Parity vs Headless Chrome (`1280x800`)

![10-Site Variety Comparison Grid](doc/screenshots/web_variety/web_variety_compare_grid.png)

- **Suite:** `std.gc_async_mut.gpu.browser_engine.variety_web_quality_suite` (`doc/08_tracking/perf/web_variety_quality_perf.sdn`)
- **Host & Hardware Provenance (`windows` / `x86_64` / `avx2`):**
  - `cpu_scalar`: Engine2D `SoftwareBackend.create()` (`native_simd_spans: false`)
  - `cpu_simd`: Engine2D `CpuBackend.create_simd()` (`native_simd_spans: true`, host `avx2`)
  - `directx` probe: `ENVIRONMENT_BLOCKED_NO_D3D11_DEVICE` (`dx-sffi-init-failed`)
  - `vulkan` probe: `ENVIRONMENT_BLOCKED_NO_HOST_VK_ICD` (`vkEnumeratePhysicalDevices(count=0): VK_ERROR_INITIALIZATION_FAILED (-3)`) — no synthetic GPU fallback relabeling
  - Reference Chrome: Headless Chrome `159.0.8154.60` (`--headless=new --screenshot=... --window-size=1280,800 --hide-scrollbars`)
- **Renderer Fixes Verified in Corpus:**
  - `@media(...)` without whitespace + `:root` dark-mode custom property isolation (`simple_default.css`): raised `06_studio_media_showcase` from `13.30 dB` to `18.63 / 18.73 dB`
  - Multi-line `<pre>` (`white-space: pre`) `flex_item_min_content_w` line-break fix: restored `250px` sidebar in `02_docs_code_portal` (`14.38 dB` -> `21.38 dB`, exact `77.57%` -> `88.76%`)

| Fixture | Category | Scalar == SIMD | Exact % (SIMD vs Chrome) | Tol8 % | Mean Delta | RMSE | PSNR (dB) | Scalar Cold / Warm p50 (ms) | SIMD Cold / Warm p50 (ms) | Chrome (ms) | Strip |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `01_editorial_article` | editorial | 100.00% | 84.92% | 85.21% | 12.63 | 46.72 | 14.74 | 70845.13 / 6156.05 | 23666.07 / 7493.13 | 1454.21 | [compare](doc/screenshots/web_variety/01_editorial_article.compare.png) |
| `02_docs_code_portal` | documentation | 100.00% | 88.76% | 95.25% | 3.37 | 21.75 | 21.38 | 60872.31 / 9084.07 | 19775.04 / 9624.67 | 1333.54 | [compare](doc/screenshots/web_variety/02_docs_code_portal.compare.png) |
| `03_analytics_dashboard` | dashboard | 100.00% | 97.63% | 97.93% | 0.92 | 10.07 | 28.07 | 55640.15 / 9037.68 | 18778.85 / 9784.97 | 1517.98 | [compare](doc/screenshots/web_variety/03_analytics_dashboard.compare.png) |
| `04_ecommerce_cards` | commerce | 100.00% | 92.44% | 97.20% | 1.11 | 10.27 | 27.90 | 79458.15 / 26952.26 | 32810.35 / 22189.32 | 1355.45 | [compare](doc/screenshots/web_variety/04_ecommerce_cards.compare.png) |
| `05_forms_controls` | forms | 100.00% | 93.87% | 95.10% | 2.83 | 19.15 | 22.49 | 65288.59 / 15498.19 | 19402.76 / 14932.57 | 1705.79 | [compare](doc/screenshots/web_variety/05_forms_controls.compare.png) |
| `06_studio_media_showcase` | media | 97.47% | 89.35% (Scalar 88.84%) | 92.09% (Scalar 91.94%) | 5.93 (Scalar 6.06) | 29.52 (Scalar 29.87) | 18.73 (Scalar 18.63) | 99393.14 / 42216.43 | 38688.41 / 31712.40 | 1410.01 | [compare](doc/screenshots/web_variety/06_studio_media_showcase.compare.png) |
| `07_liquid_dark_devhub` | devhub | 100.00% | 97.18% | 97.58% | 1.01 | 9.97 | 28.16 | 64423.22 / 10942.59 | 22270.43 / 12867.14 | 2235.15 | [compare](doc/screenshots/web_variety/07_liquid_dark_devhub.compare.png) |
| `08_aqua_light_marketing` | marketing | 100.00% | 71.91% | 85.85% | 9.53 | 37.86 | 16.57 | 105153.86 / 46781.99 | 48834.49 / 34773.86 | 1427.44 | [compare](doc/screenshots/web_variety/08_aqua_light_marketing.compare.png) |
| `09_intl_bidi_ledger` | i18n_bidi | 100.00% | 82.79% | 91.10% | 6.59 | 30.83 | 18.35 | 320584.34 / 9472.46 | 22747.49 / 10562.04 | 1308.90 | [compare](doc/screenshots/web_variety/09_intl_bidi_ledger.compare.png) |
| `10_restaurant_menu_pos` | hospitality | 100.00% | 94.60% | 94.98% | 2.21 | 15.65 | 24.24 | 77082.01 / 10726.68 | 27109.17 / 9942.20 | 16282.75 | [compare](doc/screenshots/web_variety/10_restaurant_menu_pos.compare.png) |

*Note: Windows CPU/Chrome timings measured under the Windows bootstrap interpreter (`seed-head-3c097fbc`); `warm_p50_ms == warm_p95_ms` (`warm_iters=1`, `chrome_iters=1`).*

### Linux/WSL2 Mesa Lavapipe Vulkan 1.3 Device Readback Parity (`1280x800`)

![Web Vulkan Mesa Lavapipe Readback Strip](doc/screenshots/web_variety/web_vulkan_lavapipe_readback.png)

- **Provenance (`linux` / `x86_64` WSL2 Mesa Lavapipe `lvp_icd.json`):**
  - `vulkan_device_name`: `"llvmpipe (LLVM 20.1.2, 256 bits)"`
  - `vulkan_device_kind`: `"lavapipe_software_vulkan_icd"` (`hardware_vulkan_claimed: false`)
  - `readback_source`: `"device_readback"` (`fallback_required: false`, `device_identity: 1`)
  - **Report:** [web_vulkan_lavapipe_report.sdn](doc/08_tracking/perf/web_vulkan_lavapipe_report.sdn)
  - Windows native host (`GT 705`) remains `ENVIRONMENT_BLOCKED_NO_HOST_VK_ICD` (see above).

| Fixture | Category | Status | Readback Source | Vulkan == SIMD Exact % | Tol-8 % | Mean Delta | RMSE | PSNR (dB) | Diff Px | SIMD Warm (ms) | Vk Cold / Warm (ms) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `01_editorial_article` | editorial | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 7691.64 | 2460.54 / 446.82 |
| `02_docs_code_portal` | documentation | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 9556.89 | 3251.98 / 742.47 |
| `03_analytics_dashboard` | dashboard | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 5872.29 | 389.54 / 967.72 |
| `04_ecommerce_cards` | commerce | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 8155.81 | 2337.77 / 848.97 |
| `05_forms_controls` | forms | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 5998.60 | 2274.19 / 1573.92 |
| `06_studio_media_showcase` | media | `PASS_DEVICE_READBACK` | `device_readback` | 95.05% | 96.26% | 2.52 | 17.55 | 23.25 | 50731 | 7898.88 | 3250.44 / 1136.16 |
| `07_liquid_dark_devhub` | devhub | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 7886.53 | 2840.52 / 1039.21 |
| `08_aqua_light_marketing` | marketing | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 9889.40 | 2525.22 / 712.92 |
| `09_intl_bidi_ledger` | i18n_bidi | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 4109.46 | 6742.35 / 6752.35 |
| `10_restaurant_menu_pos` | hospitality | `PASS_BIT_EXACT` | `device_readback` | 100.00% | 100.00% | 0.00 | 0.00 | 99.99 | 0 | 18458.91 | 3867.70 / 1462.82 |
