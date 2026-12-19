#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
if command -v shasum >/dev/null; then shasum -a 256 -c SHA256SUMS.txt; else sha256sum -c SHA256SUMS.txt; fi
python3 -B -W error bulk_check.py
python3 -B -W error elastic_check.py
echo "REPLAY FINISHED"
