#!/usr/bin/env bash
set -euo pipefail
# Optional positional parameters: public rocky_toe_replays root, output directory.
root=$(realpath "${1:-../..}")
out=$(mkdir -p "${2:-simulation}"; realpath "${2:-simulation}")
mkdir -p "$out/raw"
cd "$out"
sed '/^int main(int argc/,$d' "$root/strong_index_worldsheet_regge_range/worldsheet.cpp" > worldsheet_loop.hpp
cp "$root/forward_link_clock_and_scale/loop/loop_wide.cpp" .
g++ -O3 -std=c++17 -I"$root/spin1_spectra_live_regge_native_winding" loop_wide.cpp -o sampler
seq 75610 75621 | xargs -n1 -P4 bash -c 'set -e; s=$0; ./sampler 6 1650 1320 12 5.6 .65 "$s" > "raw/$s.log.tmp" && mv "raw/$s.log.tmp" "raw/$s.log"'
