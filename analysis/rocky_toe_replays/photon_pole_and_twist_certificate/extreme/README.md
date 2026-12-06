# Physical-side-six checkerboard twist certificate

This computes the winding-resolved leading coefficient for the magnetic-flux-one checkerboard doublet of the cubic admissible clock, at L=6, K=L²/2=18. The microscopic leading-order reduction to ordered nearest-neighbor column-exchange matchings and the phase convention are in the previous [twisted coefficient proof](https://github.com/wilcompute/W33-Theory/blob/7cc47f0a4dbb18665e5ca66aa7d77f9d842dbb3e/analysis/rocky_toe_replays/flat_cut_and_floquet_interface/twist/README.md). Signs or an interchange of the two transverse label coordinates do not change this all-label check.

## Reduce the denominator recursion by matching orbits

Fix a perfect matching M of the L×L transverse torus. Contract its L²/2 dimers, keeping the multiplicity of non-matching edges. For a subset S of the dimers, cut_M(S) is the number of original bonds crossing the sites occupied by S. The weighted prefix sum is f_M(empty)=1 and

    f_M(S) = [Σ_(j∈S) f_M(S−j)]/cut_M(S)

for nonempty proper S. At the entire set the denominator is replaced by one. This enumerates precisely every ordering of the fixed matching, with the correct product of inverse intermediate cuts. Every cut in a proper nonempty S is positive, since the original graph is connected. For each representative compute this recursion on 2^18 subsets, not a 2^36 site-mask state space. All graph isometries (translations and the eight square symmetries) preserve the contracted cut recursion, so the per-representative weight can be used for every distinct matching in its orbit. The enumeration marks each orbit and separately measures the signed displacement of every member; this avoids any assumption about freedom of the group action or changes of the winding labels.

## Modular certificate

All rational recursion denominators divide products of integers at most 72. Thus calculations modulo the prime 10007 are well-defined images of the exact coefficient. Carry both floating-point weights (for sizes only) and residues (for proof). For a twist (n,m) the physical coefficient is proportional to sum_(x,y) c_(x,y) ζ18^(nx+my), where ζ18 is primitive. Vanishing implies a degree<6 remainder of zero in the rational remainder upon division by Φ18=X^6−X^3+1; that in turn implies all six modular coefficients vanish. A nonzero remainder modulo 10007 therefore certifies a nonzero leading cubic amplitude, without judging the numerical significance of a float. A zero modular remainder alone would be inconclusive.

Run `c++ -O3 -march=native -std=c++17 replay.cpp -o replay; ./replay 4; ./replay 6 | tee L6.txt; python3 check.py < L6.txt`. The side-four run reproduces the previously independently computed coefficient at the double-half twist. The site count and orbit compression here concern fixed side six; they do not establish absence of cancellations at arbitrary size. The calculation is at the leading perturbative order in the same weak-coupling microscopic theorem, not an absolute finite-coupling energy measurement.

## Replayed result

The side-six run exhausts 90,176 matchings in 511 orbits. At double half twist the signed coefficient is approximately .08080637348 versus .58744435325 untwisted, a ratio of .13755579236; the exact modular residue is 4504. The cyclotomic test found nonzero remainders for **324/324** allowed transverse twist pairs, with none inconclusive. Thus exponent 74 persists for all physical electric labels at L=6. The numerical minimum occurs at (9,9) among the 324 tested labels; the separate [continuous-twist bound](CONTINUOUS.md) also finds the global minimum there under standard IEEE rounding.
