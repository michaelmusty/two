#!/bin/bash
# Run in paper_reduce on Chatelet with the upstream reduction directory present.
set -euo pipefail
cd "$(dirname "$0")"
root=$PWD
gp="$root/../reduce_poly/sw/pari-inst/bin/gp"
export GPRC="$root/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
work=$(mktemp -d tests.XXXXXX)
echo "Tests in $work"
run_gp() {
  "$gp" -q "$root/$1.gp" </dev/null > "$1.log" 2>&1
  if grep -E '\*\*\*' "$1.log" | grep -v 'Warning:'; then return 1; fi
}
bash run.sh example > "$work/example.log"
grep '^POLREDABS VERIFIED' "$work/example.log"
ex=$(awk '/^Working in /{print $3;exit}' "$work/example.log")
cp "$ex/example-map.json" "$work/good.json"
cd "$work"
python3 -B - <<'PY'
import json
from pathlib import Path
data=json.loads(Path("good.json").read_text())
data["psi_u"][0]=str(1+int(data["psi_u"][0]))
Path("bad.json").write_text(json.dumps(data))
PY
if sage -python -B ../verify.py fAB.gp bad.json --gp "$gp" --example > bad.log 2>&1; then
  echo "Invalid map accepted" >&2
  exit 1
fi
grep -q 'nonzero remainder at' bad.log
echo "Corrupted map rejected"
run_gp test_lift
for f in testprimal.json proposal0.json; do
  sage -python -B ../verify.py fAB.gp "$f" --gp "$gp" --example > "$f.log"
  grep '^ACCEPTED ' "$f.log"
done
cd "$root"
run_gp orientation
grep '^Conjugation verified' orientation.log
cd "$(mktemp -d calibration.XXXXXX)"
ln -s ../../reduce_poly/fAB.gp fAB.gp
run_gp test_source
grep '^Source calibration complete' test_source.log
cd "$root"
cd "$(mktemp -d full.XXXXXX)"
run_gp degree514
run_gp export
python3 -B ../rank.py > ranking.log
grep '^Screened ' ranking.log
run_gp recover
python3 -B - <<'PY'
import json
from pathlib import Path
d=json.loads(Path("proposal1.json").read_text())
rows=["u","v","psi_u","psi_v"]
Path("candidate.gp").write_text("".join(k+"=["+",".join(d[row])+"];\n" for k,row in zip("UVCD",rows)))
PY
run_gp check
grep '^CERTIFIED 257 ' check.log
echo "All tests passed"
