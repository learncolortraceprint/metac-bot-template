#!/bin/bash
# Full, idempotent rebuild: staging -> DB -> clean -> aggregates
set -e; cd "$(dirname "$0")/.."
python3 -I scripts/build_db.py && python3 -I scripts/clean.py && python3 -I scripts/aggregate.py > /dev/null
