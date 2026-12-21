#!/bin/bash
# Run on Chatelet in paper_reduce. No changes to either set of jobs.
set -eu
cd "$(dirname "$0")"
date -u
for file in ../reduce_poly/h05*.log; do
  [[ -s $file ]] || continue
  printf '%s  ' "$(basename "$file")"
  line=$(grep '^stage ' "$file" | tail -1)
  echo "${line:-no stage completed}"
done
if [[ -s ../reduce_poly/chain.log ]]; then tail -3 ../reduce_poly/chain.log; fi
for job in dual_search primal_search; do
  if [[ -s $job.rc ]]; then
    echo "$job exited $(cat "$job.rc")"
  elif [[ -s $job.pid ]] && kill -0 "$(cat "$job.pid")" 2>/dev/null; then
    echo "$job alive, pid $(cat "$job.pid")"
  else
    echo "$job has no live process or exit record"
  fi
  [[ -s $job.log ]] || continue
  tail -n 3 "$job.log" | sed -E 's@ in /projects/[^ ]+ at @ at @' | cut -c1-200
  work=$(awk '/^Working in /{print $3;exit}' "$job.log")
  [[ $work =~ ^(primal|dual)\.[a-zA-Z0-9]{6}$ && -d $work ]] || continue
  if [[ -s $work/outputs.sha256 ]]; then
    (cd "$work" && sha256sum -c outputs.sha256)
    if [[ -s $work/try_abs.rc ]]; then
      if [[ -s $work/canonical.gp ]] && grep -q '^POLREDABS VERIFIED' "$work/try_abs.log"; then
        echo "$work/canonical.gp verified"
      else
        echo "$work no verified polredabs output, exit $(cat "$work/try_abs.rc")"
      fi
    else
      echo "$work verified change of generator, PARI pending"
    fi
  fi
done
