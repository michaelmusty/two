#!/bin/sh
# Keep the incremental backup and the subsequent offline computation together.
set -eu
cd "$(dirname "$0")"
exec >>../results/theta_d191/backup/watch.log 2>&1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B -u backup191.py watch
echo "Backup complete. Starting the 512-digit analysis."
exec sage -python -u reconstruct191.py
