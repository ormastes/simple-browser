<p align="center"><img src="https://raw.githubusercontent.com/ormastes/simple/release/1.0.0/assets/brand/simple-iceman.svg" width="72" alt="Simple"></p>

# Simple Browser Platform

A Chromium-class browser architecture written entirely in [Simple](https://github.com/ormastes/simple), organized as an MDSOC capsule.

Part of the [Simple](https://github.com/ormastes/simple) ecosystem; catalog: [simply](https://github.com/ormastes/simply).

> This branch (`release/1.0.0`) is the snapshot pinned by `ormastes/simple` `release/1.0.0` at `examples/11_advanced/browser`. Active development continues on [`main`](https://github.com/ormastes/simple-browser/tree/main).

## Architecture

The browser uses a multi-process model: a privileged browser process, sandboxed renderers, a network service and a GPU compositor. Its pipeline runs in eight layers: network, parser, DOM, style, layout, paint, composite and GPU.

The code is split along three MDSOC dimensions, declared in [`capsule.sdn`](capsule.sdn) with compile-time isolation between subsystems:

| Dimension | Directory | Contents |
|---|---|---|
| Entity | [`entity/`](entity) | Pure types: `browser`, `dom`, `ipc`, `media`, `net`, `script` |
| Feature | [`feature/`](feature) | Behavior: `browser`, `composite`, `dom`, `gpu`, `layout`, `net`, `paint`, `parser`, `sandbox`, `script`, `style` |
| Transform | [`transform/`](transform) | Bridges between stages, for example `net_to_parser`, `dom_to_style`, `style_to_layout`, `layout_to_paint`, `paint_to_composite`, `composite_to_gpu`, `pipeline` |

Shared utilities (config, logging, tracing, metrics, errors) live in [`shared/`](shared).

## Files

```
mod.spl              entry point and layer overview
capsule.sdn          MDSOC dimension and isolation rules
config.sdn           runtime configuration (tabs, process model, network limits)
permissions.sdn      permission policy
sandbox.sdn          renderer sandbox policy
smoke_test.spl       smoke check for config loading and the render pipeline
devtools_panel.spl   developer tools panel
render_adapter.spl   rendering adapter
ui_bridge.spl        UI bridge
test/                SSpec specs, grouped by subsystem (architecture, browser, compat, composite, dom, ...)
```

## Testing

Specs are SSpec files under [`test/`](test). Run them with the Simple test runner from a `ormastes/simple` checkout, for example `simple test <path-to-this-directory>/test/`.

## Status

Version 0.1.0 (`capsule.sdn`, `config.sdn`). For current features, build steps and screenshots, see the [`main` branch README](https://github.com/ormastes/simple-browser/blob/main/README.md).
