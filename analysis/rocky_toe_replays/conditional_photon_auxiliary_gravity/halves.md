# Conditional half-path sampling lowers the noise of the photon-moment test

We changed the measurement, not the Hamiltonian. The inputs are the previous conventional spin-1 links on supplied cubic lattices, the source-free zero-winding sector, and the same sign-free whole-time plaquette Gibbs measure. As before, a finite-speed window in this supplied model is not a derivation of W33 geometry or a sharp photon. See [Lüscher and Weisz](https://arxiv.org/abs/hep-lat/0108014) for primary multilevel lattice correlator context; no exponential efficiency claim is made here.

## Two independently resampled halves

Fix the exact electric link state x at the temporal midpoint of a stationary length-T full path, and reverse the left half (including its elementary jump signs). At this fixed state the two halves are conditionally independent with the same path measure, because the local-in-time action and the two identical endpoint weights factor. Use the left and right pieces of the original stationary path as their respective starts. The two generators are independent and all subsequent conditional Gibbs sweeps enforce the fixed start x; the original path is never overwritten. Thus the half chains have the stationary conditional marginal from their very first draw. No equilibration bias is introduced by treating one draw as a stationary parent; correlation *within* each half's sequence remains and does not improve by pretending inner draws iid.

At j=0,1,2 put t_j=(s+jh/2)/q, u_j=(2s+jh/2)/q and Y_j=E(t_j)−E(u_j) on each half. With K conditional sweeps/draws on each side, estimate the symmetrized matrix Cov_j by the cross product of the two independent sample means divided by q. There is no same-sample square or positive noise bias. Conditioning then averaging over x gives the desired ground-state G_j because the semigroup propagates each side by half the combined time. At finite T the mixed term has slightly asymmetric source projections relative to the direct symmetric estimator. It is nevertheless an exact Gram matrix for the finite-T half estimator: for trial endpoint vector g and centred probe O put v(t)=exp(−tH) O exp(−(T/2−t)H)g. The raw moment is (v(t_j)−v(u_j)) squared divided by q ||exp(−TH/2)g||². The sparse independent L2 calculation checks the exact finite T differences from the symmetric estimator (−6.929e−7,−6.758e−7,−6.588e−7), negligible at our Monte Carlo precision.

K=1 is already a different, cheap paired estimator. K=2,4,8 add actual conditional sweeps. All K values share the same parent paths and nested draws, so shifts are tested with paired outer blocks. Compare both against the raw symmetric time-centred difference (K=0). We count CPU time for the outer path and the cumulative half work for each K, then multiply blocked variance by CPU/draw to compare efficiency. Absolute times depend on compiler and machine; the work ratios account for sweep and observation overhead rather than treating nested paths as free. Uncertainties use the larger of pooled-block and independent-chain nominal 95% half-widths. No assumption that individual parent observations or inner draws are independent.

For an iid scalar illustration conditional on x, if variance of Y is sigma² and conditional mean m, Var(mean_left*mean_right|x)=2m² sigma²/K+sigma⁴/K². The variation of m² across parent midpoints remains an irreducible parent-level floor at fixed outer sample count. The real half chains are correlated and evaluated empirically. This explains why a variance reduction is not guaranteed merely by adding K, and why one must test work-normalized efficiency.

## Four-chain single-center calibrated production

| L | K=8 G0 ± halfwidth | G1 ± halfwidth | G2 ± halfwidth | K=8 to K=0 variance×CPU ratio (three moments) |
|---:|---:|---:|---:|---:|
| 2 | .0150081 ± .0008140 | .0066246 ± .0005164 | .0030518 ± .0006927 | .259 / .112 / .111 |
| 4 | .0132257 ± .0004366 | .0067513 ± .0006587 | .0031016 ± .0009034 | .196 / .111 / .115 |
| 6 | .0134060 ± .0007320 | .0066078 ± .0006053 | .0030068 ± .0007742 | .187 / .184 / .136 |

Exact finite T conditional L2 ground calibration: (.0146527015,.0068776707,.0032454944), inside all three intervals. Each chain has 4800, 2200, and 1200 outer draws for L=2,4,6 respectively, and two sweeps per outer draw. K=1's cheap paired cross-products, without any independent resampling, already reduce variance×CPU versus a single-centre symmetric sum; K=8 improves further in these tested schedules. At L6 the trace-inferred speed is 1.415 ± .147, but the moment-block Hankel eigenvalue and inferred concentration variance can be negative in the raw samples (.0187 below zero, ±.0818). Do not enforce a positive moment model and report a sharp line from it.

## Direct deviation experiment

For a prespecified reference z*=.5, define Y_D=Y_2−.5 Y_0 on each half. Its independent cross gives the common-speed squared-deviation matrix directly: in the ground-state limit the mixed products are G_1 because one factor shifts by h in Euclidean time, and the other does not shift. Thus D_{.5}=G_2−G_1+.25 G_0, but the direct estimator is measured as a single cross-product and has different noise. At L2 the exact finite-T transfer gives D/G0=.00212811. The extended executable compares with the actual seven-time-center symmetric baseline used by the previous pass, plus reports both the direct and indirect squared deviations and generalized scalar trace ratios. Exact half factorization remains valid; equality of the two estimators is a ground-state statement plus checked small finite projection correction. Positive blocks are never post-processed into the data.

Against the stronger seven-center K0 competitor, the K8 variance×CPU ratios for (G0,G1,G2,D) are (.986,.657,.800,.375) at L2, (1.482,1.133,.882,.632) at L6, and (1.594,1.876,1.314,1.039) at L8. The independent half method is therefore not uniformly faster; it pays most in this test for the small residual and higher moments at small/intermediate sizes. For L8 the measured moments are (.0133933±.0012933,.0064971±.0020273,.0033965±.0008043), and the direct residual fraction D/G0=.0061±.0628 (L6 .0170±.0883). Neither resolves concentration. The residual is consistent with zero and with substantially larger values; the raw Hankel block still has a small negative sample eigenvalue. Relative CPU/precision claims always specify whether the comparison uses a single center or seven averaged centers.

## The cheap paired variant is the best current default

Rather than paying for K independent half draws at one center, evaluate K=1 at the same seven time centers as the incumbent symmetric method, on the exact same set of trajectories. At each center the natural two halves are independent *conditional on that midpoint*, but results across centers on one trajectory remain correlated. This changes only the observable; it costs about 4–5% extra process CPU time to read the additional marked-path values. Four new chains at each size gave:

| L | G0, G1, G2 | Nominal conservative half-widths | Work×variance ratio vs same seven-center symmetric baseline, G0/G1/G2/D |
|---:|---|---|---|
| 6 | .0134893 / .0066214 / .0035597 | .0004260 / .0004167 / .0004324 | .266 / .296 / .323 / .400 |
| 8 | .0138698 / .0065149 / .0035531 | .0009667 / .0010616 / .0006184 | .307 / .375 / .454 / .341 |

At L6 the raw smallest Hankel eigenvalue is +.000190, with trace-derived mean speed 1.423±.112 and scalar concentration variance .02295±.02490. At L8 the raw eigenvalue is −.0000184, trace-derived speed 1.511±.214 and variance .03555±.10032. The finite-volume speed estimates overlap each other, but are not a common-speed or narrow-pole certificate. The direct ratio D/G0 is .01677±.01254 by chain jackknife at L6 and .04706±.09961 at L8; the pooled block uncertainty for the unnormalized deviation is larger (L6 D=.0002263±.0006457). A near-zero point estimate from the nested L8 run is not stronger evidence than the cheaper matched control. The useful advance is that paired time differences robustly reduce costs, while expensive resampling at a single midpoint is not necessary for most of the practical gains measured here.

## Reproduction

Reuse spin1_qlm.cpp from the earlier spin1_spectra_live_regge_native_winding packet at 3ad5d3aa0812a32e114f5831581f13d6d4446577. From worldsheet.cpp at prior af02647, obtain worldsheet_half.hpp:

    awk '/^int main\(int argc/{exit} {print}' worldsheet.cpp | sed 's/double T,mu,alpha;/double T,mu,alpha; bool pin_start=false;/;s/V5 w=diag(b,alpha);/V5 w=diag(b,alpha);if(pin_start){w={};w[2]=1.;}/' > worldsheet_half.hpp
    g++ -O3 -std=c++17 halves.cpp -o halves
    g++ -O3 -std=c++17 halves_direct.cpp -o halves_direct
    ./halves 6 450 1200 2 20 2.4 .22701767 101 8
    g++ -O3 -std=c++17 multicenter_pair.cpp -o multipair
    WORLD_CENTERS=1 ./multipair 8 350 3000 1 20 2.4 .22701767 291
    WORLD_CENTERS=1 ./halves_direct 8 350 800 2 16 2.4 .22701767 501 8
    OPENBLAS_NUM_THREADS=1 python half_ed.py /path/to/spin1_exact_executable
    OPENBLAS_NUM_THREADS=1 python summarize_halves.py 'production_L6_*.txt' 'direct_L8_*.txt'

The C++ driver arguments are L, warm sweeps, parent draws, parent sweep stride, block count, scaled endpoint tail, alpha, RNG seed, largest half-chain sample count K (power of two). Odd seeds use cold outer starts and even seeds use hot Gauss-constrained starts. Initial midpoint orientation, gauge, and all Markov hard caps are periodically validated by complete path replay. The independent known-matrix ED calculation is for T=3.5 and alpha=.18. All artifacts require only the prior public source and no external datasets.

