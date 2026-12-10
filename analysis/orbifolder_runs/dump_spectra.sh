#!/bin/bash
# Usage: dump_spectra.sh MODELS.txt OUT.log   (run inside WSL, in the Orbifolder bin directory)
# Loads every model in MODELS.txt and prints gauge group, U(1) generators and the massless spectrum summary.
models="$1"; out="$2"
labels=$(grep '^Label:' "$models" | cut -d: -f2)
prog=$(mktemp)
for L in $labels; do
  printf '@print(=== MODEL %s ===)\n@print enter\ncd %s\ncd gauge group\nprint gauge group\nprint U1 generators\ncd ..\ncd spectrum\nprint summary\ncd ..\ncd ..\n' "$L" "$L" >> "$prog"
done
printf 'load program(%s)\nexit\nyes\n' "$prog" | env LD_LIBRARY_PATH=$HOME/orbi/local/lib ./orbifolder "$models" > "$out" 2>&1
rm -f "$prog"
