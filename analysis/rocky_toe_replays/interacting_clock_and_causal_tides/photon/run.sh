#!/usr/bin/env bash
set -euo pipefail
# Usage: run.sh [rocky_toe_replays root] [output directory]
root=$(realpath "${1:-../..}")
out=$(mkdir -p "${2:-simulation}"; realpath "${2:-simulation}")
mkdir -p "$out"/raw{44,56}
cd "$out"
sed '/^int main(int argc/,$d' "$root/strong_index_worldsheet_regge_range/worldsheet.cpp" > worldsheet_loop.hpp
cp "$root/forward_link_clock_and_scale/loop/loop_wide.cpp" .
g++ -O3 -std=c++17 -I"$root/spin1_spectra_live_regge_native_winding" loop_wide.cpp -o sampler
for t in 44 56; do
  for s in $(seq 68410 68421); do
    seed=$((s+100*(t-44)))
    printf '%s %s\n' "$t" "$seed"
  done
done | xargs -n2 -P4 bash -c 'set -e; t=$0; s=$1; ./sampler 6 500 1980 12 "${t:0:1}.${t:1:1}" .65 "$s" > "raw$t/$s.log.tmp" && mv "raw$t/$s.log.tmp" "raw$t/$s.log"'
