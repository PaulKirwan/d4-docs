#!/usr/bin/env bash
# Build the Zensical documentation site with the pinned image.
#
# Copy this file to the project root as scripts/build-docs.sh, or run it from
# the D4 checkout against a project root. The project must contain
# zensical.toml and a d4.config.yaml whose docs_dir matches Zensical's docs_dir.
set -euo pipefail

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
IMAGE="${ZENSICAL_IMAGE:-zensical/zensical:0.1.6}"

cd "$ROOT"
docker run --rm \
  --user "$(id -u):$(id -g)" \
  -v "$ROOT":/docs \
  -w /docs \
  "$IMAGE" build --clean "$@"

echo "DOCS-BUILD-OK site=$ROOT/site"
