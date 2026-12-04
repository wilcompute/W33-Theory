# Wider independent magnetic probes on L=6 worldsheets

The supplied cubic-torus hard spin-one Hamiltonian is unchanged,
H=.02 Σ E² − A. This probes the operator basis, not W33 selection of
spacetime or evidence for a massless pole.

The [previous L=4 insertion](../../retarded_gauge_index_controls/loop/README.md)
marked legal plaquette jumps with B(y,x)/A(y,x)=[E(y)−E(x)]/q, the
signed bare commutator B=[H,E]/q, and multiplied the marker by a
spectator flux dressing for an independent magnetic quadrature.
Keep three dressings in the same trajectory: average E² on the eight
normal links adjacent to the four plaquette corners (near), average
E² one additional link outward on each normal ray (far), and sum of
squared forward-minus-backward normal electric fields divided by
eight (gradient). Every dressing commutes with the plaquette shift.
The four reachable configurations in witness.txt all allow the same
target flip and give a dressing matrix with determinant −2 before
normalization. This proves linear independence of the four magnetic
operators, not that their vectors on the ground state are well
conditioned. The diagonal E cannot change this off-diagonal test.

As at L4, integrate E over each time bin and use marked jumps for the
currents. The later anti-adjoint insertion has the opposite sign.
Use nonoverlapping bins of width .65/q and separations (.90,1.35,1.80,2.25)/q
at six transverse momentum/polarization choices and five centers.
The electric secants lie between the matching bare derivative
endpoints in both ensembles. The pilot fixes the B subtraction
(0.44,0.46,0.39) in the near, far and gradient contrasts. A second
subtraction of E (0.0014,−0.0090,−0.0028), determined only from the
shorter runs, is replayed on fresh longer runs without refitting.

| Dressed residual | Short projection, qτ=.90 | Longer projection, qτ=.90 |
|---|---:|---:|
| Near | 0.000123 ± 0.000057 | 0.000106 ± 0.000059 |
| Far | 0.000116 ± 0.000033 | 0.000001 ± 0.000039 |
| Gradient | 0.000052 ± 0.000058 | 0.000202 ± 0.000089 |

The far short-lag signal changes under the longer projection; the
gradient comes into view instead, with 0.000201 ± 0.000089 at first
lag and −0.000002 ± 0.000093 at second under the additional held-out
E subtraction. These SEs take the larger of independent-chain and
pooled coarse-block estimates. Near/far/gradient E cross-correlation
is unresolvable on held-out data at first lag at two SE. All-residual
slow-line inference fails: the sampled Gram matrices are indefinite,
naïve variational speeds can be negative, and either entirely
in-band or entirely out-of-band positive scalar spectra fit the
individual longer-run residuals within their marginal two-SE
corridors on the speed grid. These are explicit per-channel witness
fits, not a joint confidence region or finite-projection error
bound. Basis enlargement alone did not yield an independently
resolved slow pole. The longer data use new seeds with a changed
projection, so cannot by themselves separate projection bias from
sampling variation.

## Replay

```sh
sed '/^int main(int argc/,$d' ../../strong_index_worldsheet_regge_range/worldsheet.cpp > worldsheet_loop.hpp
g++ -O3 -std=c++17 -I../../spin1_spectra_live_regge_native_winding loop_wide.cpp -o loop_sampler
LOOP_WITNESS=1 ./loop_sampler 6 1 2 1 3 .65 31129
./loop_sampler 6 280 1200 12 3 .65 31129 > pilot.txt
for s in 24123 27493 29171 31679; do ./loop_sampler 6 330 3600 24 3 .65 "$s" > "L6_s$s.txt"; done
mkdir -p deep
for s in 38123 41413 44371 45703; do ./loop_sampler 6 400 3450 25 4.4 .65 "$s" > "deep/L6_s$s.txt"; done
python wide_summary.py
(cd deep && python ../wide_summary.py --heldout)
```

Requires NumPy/SciPy for the analysis. The summary's “speed” is the
dimensionless ratio ω/q, not an independently calibrated constant.
