#!/bin/sh
set -eu
: "${SIMPLE_PROJECT_ROOT:?Set the absolute path to a Simple release/1.0.0 checkout}"
cd "$(dirname "$0")/../.."
entry=tools/downloads/main.spl
exec "${SIMPLE:-simple}" native-build --entry "$entry" --source "$entry" \
    --source src/app/browser/download_queue.spl --output "${1:-browser-downloads}"
