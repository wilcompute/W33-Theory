# Independent magnetic operator inserted on L=4 worldsheets

This is the existing hard spin-one control on a supplied cubic torus,
with H=.02 Σ E² − A and unit legal plaquette-flip amplitude. It is not
W33 spacetime and is not a continuum photon calculation. The previous
L=2 electric/magnetic comparison found that the bare magnetic quadrature
is a temporal derivative of the electric probe, so its spectrum is not
an independent replication. Here we measure a gauge-invariant,
independently defined dressed plaquette operator directly in the
imaginary-time path ensemble at L=4.

## Actual off-diagonal insertion

For each axial minimal momentum and each transverse polarization let E
be the normalized Fourier component of the diagonal electric field,
q=2 sin(π/L), and B=[H,E]/q. B is anti-adjoint with momentum reversed;
the physical Hermitian quadrature includes i. For a legal jump x→y,
B(y,x)/A(y,x)=(E(y)−E(x))/q, because H(y,x)=−A(y,x). This is a signed
insertion, not a count of flippable plaquettes. For the dressed probe
Bd multiply that ratio by the mean flux square on the eight
perpendicular links incoming to and outgoing from the four corners of
the flipping plaquette. These links do not change at that jump.
The implementation asserts distinct spectator links and a completely
disjoint support, then checks a constructive independence witness:
the same legal xy flip on two reachable divergence-free states (zero
flux and a neighboring perpendicular yz flip) has zero versus nonzero
spectator dressing. E is diagonal and cannot remove that off-diagonal
difference; Bd is not an operator linear combination of E and B.

In an ordered pair of disjoint equal-width time bins, use the exact
time integral of E along each piecewise-constant path, and sum the
signed B/Bd jump weights over the bin; divide each by its width.
The bin on the left in time represents the ket-side operator, and the
later bin gets the adjoint sign. Pair the early and late insertions in
both operator orders and average the resulting real symmetric matrix
over six momentum/polarization choices and five centers. Marked jumps
in the continuous-time expansion give the insertion identity: choosing
one jump cancels its original A matrix element against the stated B/A
or Bd/A. Separation exceeds the bin width, so the two insertions cannot
coincide; there is no equal-time contact subtraction. This estimates
the stated finite-projector correlator, not an infinite-time result
without a projection check.

At infinite projection the box-smear changes spectral weights by the
common positive factor [sinh(ωw/2)/(ωw/2)]² and preserves the
Ward check −dG_EE/d(qτ)=G_EB. The secant electric slopes are bracketed
by the corresponding measured E–B endpoint values in all six tested
main-volume and calibration intervals. This checks the insertion
sign and normalization, independently of the dressed overlap.

## Results

Define the fixed contrast R=Bd−.44B, with .44 chosen using the pilot
before the production measurements. This subtracts the large component
parallel to the bare operator, but is not an optimized spectral
projection. Means and reported SEs from four independent chains are
the larger of the between-chain and pooled-five-block-group SEs.

| Run | G_RR at qτ=.90 | G_RR at qτ=1.35 | G_ER at qτ=.90 |
|---|---:|---:|---:|
| L2 sampled | .00183000 ± .00011676 | .00034154 ± .00009472 | .00154674 ± .00030410 |
| L2 ground-state Krylov control | .00185581 | .00026359 | 0.00143098 |
| L4, 32,000 draws | .00037098 ± .00005058 | .00002100 ± .00004933 | .00008475 ± .00008990 |
| L4, 26,000 draws, longer projection | .00033028 ± .00004646 | .00001183 ± .00003178 | .00010890 ± .00009712 |

The L2 numerical control is a 23-block reorthogonalized Krylov
calculation in the full 146,327-state active sector, not a guaranteed
interval: it calibrates the coincident operator definitions and
time-bin factor. At L4 the distinguishable short-lag dressed contrast
mostly fades by the next interval, and the first-lag cross-correlation
with E is not resolved. Raw matrices can have tiny negative
eigenvalues, and naïve multi-probe GEVPs can give apparently growing
modes. Such results are not physical negative energies; a nearly
singular Gram matrix, finite projection and sampling error do not
permit an independent slow line to be extracted. The longer run
reproduces the short-lag contrast without bounding projection bias.
No claim is made about a continuum pole, mass gap or spectral
concentration at larger L. Further work should use separated
currents with wider or optimized support and a covariance-aware
positive-matrix fit rather than counting E and its derivative as
independent sources. For matrix-probe context see [Blossier et al.](https://arxiv.org/abs/0902.1265).

## Replay

Requires C++17 and Python (NumPy/SciPy). Generate the header from the 
preceding [worldsheet.cpp](../../strong_index_worldsheet_regge_range/worldsheet.cpp)
without copying unrelated source into this packet.
```
sed '/^int main(int argc/,$d' ../../strong_index_worldsheet_regge_range/worldsheet.cpp > worldsheet_loop.hpp
g++ -O3 -std=c++17 -I../../spin1_spectra_live_regge_native_winding loop_larger.cpp -o loop_sampler
# L warm draws blocks tail_scaled width_scaled seed
for s in 6173 7253 8723 9351; do
  ./loop_sampler 4 500 8000 20 3 .65 "$s" > "L4_s$s.txt"
  ./loop_sampler 2 350 6500 25 4 .65 "$s" > "L2_s$s.txt"
done
mkdir -p deep
for s in 21743 22753 28723 29351; do
  ./loop_sampler 4 550 6500 25 4.4 .65 "$s" > "deep/L4_s$s.txt"
done
python loop_summary.py
(cd deep && python ../loop_summary.py)
```
Use the preceding [electric/magnetic state enumerator](../../infrared_observable_crosschecks/eb/eb_enumerate.cpp)
and run `OPENBLAS_NUM_THREADS=1 python loop_box_l2.py eb_rows .02`.
Pilot logs use seed 1541 and both L=2 and L=4, warmup 300, 1200 draws,
12 blocks, tail 3 and width .65.
