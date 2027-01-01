#!/usr/bin/env bash
# Shared scaffold: copies the payments repo, then the case's own overlay, into the run's empty directory.
# Usage: setup.sh <case directory>
set -euo pipefail
case_dir=$(cd "$1" && pwd)
cp -R "$case_dir/../_fixtures/payments/." .
if [ -d "$case_dir/overlay" ]; then cp -R "$case_dir/overlay/." .; fi
git init -q .
git add -A
git -c user.name=fixture -c user.email=fixture@example.com commit -qm "fixture"
