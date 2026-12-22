#!/bin/bash
# Checks every file with Lean 4.14.0 (core library only, no Mathlib). Needs `lean` on the PATH (elan reads lean-toolchain).
# Takes about a minute and 1 GB of memory. Prints the axioms each main theorem depends on.
set -e
cd "$(dirname "$0")"; mkdir -p build; export LEAN_PATH="$PWD/build"
LEAN=${LEAN:-lean}
for f in GapTheorem GapStar ThmM1 ThmM ThmMCor Mixed Game Chain Online MC DW0 DW DP Combined NodeThm TheoremD; do
  "$LEAN" -o "build/$f.olean" "$f.lean" > "build/$f.log" 2>&1 || { echo "$f FAILED"; cat "build/$f.log"; exit 1; }
  echo "$f ok"
done
if grep -nE '\bsorry\b' build/*.log; then echo "sorry found"; exit 1; fi
grep -h "depends on axioms" build/*.log
