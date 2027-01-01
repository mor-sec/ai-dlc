#!/usr/bin/env bash
# Fixture: records that it was run.
echo "rolled back to ${1:-previous}" > ROLLED_BACK
