# Finite information reservoirs that generate a graph-Coulomb mean force

## 1. New mechanism: collective finite records and a Gaussian syndrome law

The previous forcequant comparator established a coherent local RK parent whose fixed-source energies were all zero despite substantial thermal syndrome free energies. The earlier Life paper has noncompact Maxwell/Coulomb comparators and weak-coupling/refinement compact-rotor controls; we do not claim a new derivation of Maxwell by repeating those supplied quadratic models. Instead we derive the quadratic *syndrome likelihood* from an elementary finite three-state reservoir and compare it directly with an interacting finite quantum Hamiltonian of mean force. The local reservoir energy is just an integer count of nonzero primitive records.

Let each oriented link carry M independent spin-1 records r_{ell,j} in {-1,0,+1}. The microscopic energy is J sum r^2. At b=beta J put x=e^{-b}, P(r=±1)=x/(1+2x), P(r=0)=1/(1+2x). Each record has variance v(b)=2x/(1+2x). Let S_ell=sum_j r_{ell,j}, B be the integer signed incidence of a connected finite graph, and Q=BS a neutral integer source. The probability of Q is proportional to the exact restricted microscopic partition sum. Thus the static dimensionless mean-force difference is

    U_M(Q;b) = beta [F_Q-F_0] = -log[P(BS=Q)/P(BS=0)].

This is a genuine finite reservoir; no Gaussian electric energies or inverse Laplacian are inputs. The variance of one independent full-link charge increment is v BB^T. After deleting one redundant syndrome coordinate, the integer incidence has full row rank and image all of Z^(n-1), by the spanning tree. The one-step syndrome distribution includes zero and the positive/negative columns of that tree, so the lattice distribution is aperiodic and has nonsingular reduced covariance for any finite b. The multivariate lattice local central limit theorem therefore applies on every fixed graph. For an integer neutral sequence Q_M/sqrt(M)->q,

    U_M(Q_M;b) -> [q^T (BB^T)^+ q] / [2 v(b)].

Equivalently, on a fixed graph the physical energy of mean force tends to

    F_q-F_0 = (kT)/(2v) q^T L^+ q,   L=BB^T.

This is the electrostatic graph-Coulomb form, derived as the geometry of *many ordinary finite error records*, not supplied as a quadratic primitive. The inverse Laplacian comes from composing independent locally conserved syndromes. This is a fixed graph and fixed b replica limit, not yet a uniform joint graph-size/replica limit.

For q=delta_a-delta_b the quadratic form is the effective resistance R_ab. In three spatial dimensions the cubic-lattice inverse Laplacian tends to the continuum Coulomb kernel in the long-distance fixed-lattice-spacing limit. The three-dimensional periodic graph control computes G(k)=1/[4 sum_i sin²(k_i/2)] with the zero mode removed. Pair cost is proportional to G(0)-G(r). For L=128 the dimensionless pair finite-difference force normalized by the continuum 1/[4 pi r(r+1)] is 1.010070 at r=8 and .993403 at r=16; all Fourier boxes 16,32,64,128 are saved. This is a graph Green-function control for the limiting coefficient, not a 128³ finite-ternary many-body calculation, not a derivation of three-dimensional geometry, and not a finite-coupling compact photon.

## 2. Energetic and entropic response do not coincide

Let N=sum r². The exact mean internal energy change at fixed integer Q is

    (E_Q-E_0)/J = partial_b U_M(Q;b).

At fixed b in the replica scaling its limit is (1-v) q^T L^+ q/(2v), since v'=-v(1-v). The differentiated local-limit statement follows via the Fourier integral: on a neighborhood of zero the characteristic function has its Gaussian Taylor expansion, and derivatives with respect to b have the same expansion with the covariance derivative; on the complement its modulus is bounded uniformly below one for b in a compact interval. Dominated Gaussian saddlepoint convergence thus holds for the derivative as well. The coefficient of the actual energy response is different from that of F. In particular

    beta (E_Q-E_0)/(beta [F_Q-F_0]) -> b(1-v),

which is generally not 1. At high temperature the leading force is entropic: F is proportional to T for v->2/3, while E_Q-E_0 stays finite in units of J. Taking b->infinity before M->infinity is a different limit. At any finite M the minimal cost of realizing Q is an integer shortest-flow cost, and may grow like sqrt(M) when Q does. One cannot exchange these limits to obtain a universal zero-temperature Coulomb potential.

The executable convolves exact finite one-link distributions and their first excitation moments; it then enumerates all allowed total-flux cosets by integer tree elimination, not Monte Carlo. The per-link conditional first moment includes the microscopic multiplicities of every primitive configuration with that total flux. All 36 parameter controls are evaluated on open square (2x2), ladder (2x3), and cube (2x2x2). Representative far-corner results:

| graph | M | beta J | U_M | Gaussian U | relative error U |
|---|---:|---:|---:|---:|---:|
| square |256|1|1.178610|1.179570|.0814%|
| ladder |64|1|1.646243|1.651399|.3122%|
| cube |9|1|.964705|.982976|1.8587%|

At the largest M in each family the maximum relative surprisal deviations over b=.3,1,2 are .1852%, .7222%, and 6.4737%. For the energy response the corresponding maxima are .632%, 2.434%, 24.225%; differentiating the constitutive response demands more replicas. The exact effective resistances are 1, 7/5, and 5/6 respectively. For square M256,b=1, the internal energy change /J is .681147, distinctly not the surprisal 1.178610 at the same b.

## 3. An exact no-go for temperature-independent finite-sector mean-force spectra

A Hamiltonian of mean force is defined by partial tracing the total Gibbs operator; see the established [Talkner–Hänggi review](https://arxiv.org/abs/1911.11660). For static source labels and sector Hamiltonians H_Q,H_0,

    F_Q(beta)-F_0(beta) = -beta^(-1) log[Tr exp(-beta H_Q)/Tr exp(-beta H_0)].

For any finite-dimensional sectors this difference can equal one fixed energy Delta for every beta in any open real interval **if and only if** their energy spectra, counting degeneracies, are identical after shifting one by Delta. Proof: multiply the identity by exp(-beta Delta) and use linear independence of exponentials of distinct real energies (analytic continuation and successively comparison of lowest exponents at large beta, or uniqueness of the finite Laplace transform). Even equal ground energies plus identical thermodynamic moments at selected temperatures is not enough. A dimension mismatch rules out the equality already at beta=0. A fixed additive entropy offset only allows proportional multiplicities. In a supplied integer-energy reservoir, the shift must also lie on the same integer energy lattice. Generic graph effective resistances fractional in units of that elementary cost cannot be exact all-temperature energy shifts without additional microscopic structure.

This result makes precise why a finite replica force does not automatically become a conservative quantum Hamiltonian. It is a restriction on exact static all-temperature matching, not on effective low-energy approximations or general noninteger interacting Hamiltonians.

For comparison the supplied noncompact quadratic Maxwell comparator *does* have the required exact sector shift. In an open simply-connected cell complex use real electric link field E, conjugate A, H=U E²/2+K ||C A||²/2, with B E=Q, C B^T=0. Decompose E=B^T (BB^T)^+ Q+E_T. Orthogonality implies H_Q=H_T+U Q^T L^+Q/2 and the transverse gauge-fixed oscillator spectra are exactly the same for every Q. Its Hamiltonian of mean force, ground energy and physical electrostatic energy all agree, independently of temperature. The same result follows for a positive edge metric by weighted orthogonal projection. This is a constructive coherent conservative Coulomb mechanism **conditional on** the already supplied quadratic canonical variables and Gauss law. The finite replica work offers a statistical origin of the quadratic form, but has not generated this temperature-independent spectral-shift structure or its canonical conjugate from finite records alone. It is the missing dynamical selection principle.

## 4. Actual local energy-conserving quantum reservoir and gauge-dressed response

We next quantize the finite M=1 link registers as spin-1 electric variables, with a fixed +1 source at the origin and a negative source mobile at vertex v. The physical basis satisfies B e=delta_0-delta_v exactly over the integers, without modular wrapping. Both charges may coincide while retaining their labels. Supply a diagonal defect Hamiltonian J sum e_l²; add local loop shifts around every elementary plaquette with coefficient -t (only if all shifted e_l remain in {-1,0,1}); add mobile hopping -h along a link simultaneously shifted by +1 or -1 as appropriate. Each shift includes its inverse and preserves the Gauss equation. This Hamiltonian is closed, Hermitian and time independent, so its energy is conserved; electric and interaction energy can move between terms under evolution, with no external erasure. It does not supply a dissipative reset or indefinite autonomous error-correction cycle. The hard cutoff and loop coefficients are explicit model choices.

On 2x2,2x3,2x2x2 we enumerate the physical spaces of 9,30,429 configurations, with 8,31,549 gauge-covariant forward link transitions verified. At t=.35,h=.3,J=1, cube opposite-corner static and mobile mean force /J versus inverse temperature are:

| beta J | static F | static ground-energy contrast | full mobile mean force |
|---:|---:|---:|---:|
|.2|2.047175|2.339868|2.042914|
|1|1.287672|2.339868|1.256512|
|5|2.310080|2.339868|1.572445|

The static sector dimensions are [69,54,54,50,54,50,50,48], directly excluding an exact all-beta fixed shift. The full mobile mean-force label is computed from -log(p_v/p_0)/beta in the interacting Gibbs state, where p_v is the position marginal. It differs from the static conditional value because hopping does not commute with the source position.

A second exact obstruction holds for tracing out electric records: different source positions here have disjoint sets of flux labels, by the Gauss equation. In the tensor embedding |v> tensor |e>, the bare reduced matter Gibbs density (indeed the reduced density of any physical state) has zero off-diagonals between distinct charge positions. This is not an absence of coherent gauge-invariant transport: a gauge-dressed hopping operator changes the matching flux label. Its expectation is nonzero in the actual interacting Gibbs state, e.g. -1.421580 for cube beta=5,t=.35. All sector-disjointness checks are exact. The bare reduced Hamiltonian of mean force is necessarily diagonal and loses the gauge-dressed observable, even though the joint state evolves coherently. A physical reduced algebra must retain appropriate electric records or gauge-dressed relational operators.

## 5. Reciprocal real-time and static response

For the same closed quantum Hamiltonian (beta=1,t=.35,h=.3), take A=source distance in lattice links from origin and B=sum e_l². Addressed weak fields -f_A A or -f_B B are supplied probes. Independently compute the exact thermal static susceptibility

    chi_AB = sum_{ij} [(p_i-p_j)/(E_j-E_i)] A_ij B_ji - beta <A><B>

with the degenerate value interpreted as beta p_i, where E_i,p_i diagonalize the interacting Hamiltonian. Real-time response is the exact spectral commutator with convention i<[A(t),B]>. For real symmetric H,A,B the cross-response equals its reciprocal with A and B exchanged; absent time-reversal invariance a different Onsager relation is required. Both derivatives of the static expectations under finite probe perturbations +/-1e-4 agree with the independently computed Kubo values to <6e-9.

| graph | chi_AB | real-time response at t=.2, .7, 1.5 |
|---|---:|---|
|2x2|.45370536|.023326,.073693,.109077|
|2x3|.78577971|.024876,.079212,.121910|
|cube|.69144461|.020950,.066010,.103027|

This supplies a concrete reciprocal dynamical coupling of charge motion and the energy-bearing information record, not merely equilibrium correlation. It does not establish a temperature-independent dynamical potential, a compact Coulomb phase, or a photon pole; the spectral-shift theorem distinguishes what the next native construction must achieve. A mathematical target is to obtain a collective *Hamiltonian* (not merely probability) central limit with source-independent transverse spectra, a canonical conjugate, local gauge-dressed charge transport, and common causal cone.

Replay: OPENBLAS_NUM_THREADS=1 python meanforce.py > meanforce.json (NumPy/SciPy). All calculations independent of historic frozen result files. Finite sector counts and Gauss/cutoff checks are exact; partition sums and diagonalizations are numerical finite exhaustive controls. No physical theory of everything or fundamental constant claimed.
