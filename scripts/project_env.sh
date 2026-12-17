#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
export PROJECT_ROOT="$project_root"
export XDG_CACHE_HOME="${XDG_CACHE_HOME:-$project_root/.cache}"
export TMPDIR="${TMPDIR:-$project_root/.cache/tmp}"
mkdir -p "$XDG_CACHE_HOME" "$TMPDIR"
