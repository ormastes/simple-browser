<p align="center"><img src="https://raw.githubusercontent.com/ormastes/simple/release/1.0.0/assets/brand/simple-iceman.svg" width="72" alt="Simple"></p>

# Simple Browser

A web browser written in the [Simple language](https://github.com/ormastes/simple): HTML/CSS layout, painting, networking, tabs and bookmarks, with software, SIMD and GPU rendering backends.

> Part of the [Simple](https://github.com/ormastes/simple) ecosystem ([simply](https://github.com/ormastes/simply)).

## Status

Version 0.1.1 (`package.sdn`, id `simple-browser`), under active development. Last tested against SDK `rc-1.0.0-rc.74` on `linux-aarch64`. Rendering parity against headless Chrome is tracked per fixture in `doc/08_tracking/perf/`, and screenshots are in `doc/screenshots/web_variety/`.

## Requirements

- The Simple compiler (`simple`, from [ormastes/simple](https://github.com/ormastes/simple))
- Optional: a Vulkan or DirectX device for GPU backends (software and SIMD CPU paths need none)

## Quick start

The package entrypoint is `src/app/browser/main.spl`:

```sh
simple run src/app/browser/main.spl
```

## Layout

| Path | Contents |
|---|---|
| `src/app/browser/` | Application: shell, tabs, navigation, page loader, bookmarks |
| `entity/`, `feature/`, `transform/`, `shared/` | Components and feature modules |
| `devtools_panel.spl`, `render_adapter.spl`, `ui_bridge.spl` | Devtools, rendering and UI integration |
| `capsule.sdn`, `permissions.sdn`, `sandbox.sdn`, `config.sdn` | Capsule, permission and sandbox configuration |
| `test/` | Unit, integration and system specs (DOM, layout, paint, net, gpu, ipc, ...) |
| `doc/` | Research, plans, architecture, design, guides and screenshots |

## Testing

```sh
simple test test/01_unit/app/browser
```

## License

Apache-2.0; see [LICENSE](LICENSE).
