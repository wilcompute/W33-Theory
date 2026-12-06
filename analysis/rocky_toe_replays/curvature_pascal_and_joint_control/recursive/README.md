# Spectral power or constitutive energy? Three separate tests

This packet tests the proposal in Native Unification (reported at f15426aec56cb20662a8764a04ab7487185fc169) that a recursive spectral measure could generate fractional constitutive energy. The answer depends on the observable: a normalized resolvent trace can give the desired exponent with an engineered spectrum; a ground-energy density with ordinary microscopic affine coupling cannot. No physical mechanism selecting the exponent or gravitational coupling is claimed.

## 1. Thermodynamic Lipschitz obstruction

If H_N(X)=H_N(0)+X V_N on a volume of N cells and sup_N ||V_N||/N=C<infinity, then e_N(X)=inf spec H_N(X)/N is C-Lipschitz by the variational principle. Uniformly bounded finite-range interactions meet the norm assumption when the number of terms overlapping a cell is bounded; absolute uniform summability of normalized interaction weights also suffices. Taking a pointwise limit of e_N(X)-e_N(0) preserves the inequality, regardless of criticality, degeneracies, and the order in which gaps close. A fractional term c X^a with c nonzero and 0<a<1 cannot lead the response at X=0. This is stronger than the isolated finite-cell obstruction.

For the scalar resolvent response h_t(X)=X/(X+t), the response is bounded but the source slope at X=0 is 1/t. A measure of density t^(a-1) puts nonintegrable weighted slope near t=0. Thus simply realizing h_t(X) one cell at a time does not obey the uniform microscopic derivative budget. An exact lower-energy variational representation also diagnoses the cost: h_t(X)=inf_{u real} [(1-u)^2+(X/t)u^2]; the minimizing u=t/(X+t) is finite but the affine operator coefficient grows as 1/t. Neither the theorem nor this diagnostic excludes a finite operating window, a nonaffine microscopic source, or an unbounded effective internal coordinate.

## 2. H27-shaped ternary recursion has a strong log-periodic signature

On 3^L leaves let E_j be the orthogonal projection that averages disjoint blocks of 3^j leaves. E_jE_k=E_max(j,k). P_j=E_j-E_{j+1}, j=0,...,L-1, are orthogonal with normalized ranks (2/3)3^(-j), and the omitted constant space has weight 3^(-L). Choose a positive operator with level eigenvalue t_j=2^(-p j), for supplied p>log_2 3. The factors 3 for branching and 2 for concatenated minimum support coincide with recursive H27. The Haar operators and the support-to-energy choice are supplied; this is not a calculation of the concatenated code's Hamiltonian. The resolvent response in the limit is
E(X)=sum_{j>=0} (2/3)3^(-j) X/(X+exp(-bj)), b=p ln 2.
Omitting terms with j>=L changes E by at most 3^(-L).

Put a=ln(3)/b, u=ln X and h(u)=exp(-au)/(1+exp(-u)). Then E(X)/X^a=(2/3) sum_{j>=0} h(u+bj). Completing the bilateral sum incurs O(X^(1-a)), because h(u) ~ exp((1-a)u) at u->-infinity. The exact periodic factor P(u) has Fourier coefficients
P_hat(m)=(2*pi/(3*b))/sin(pi*(a+i*2*pi*m/b)).
This follows by transforming h with y=exp(u) and using the beta integral. The nonzero first harmonic precludes a pure power. For a=.075 the required p is 21.13283334, not predicted by branching, and |P_hat(1)|/P_hat(0)=.12903308, i.e. a first-harmonic cosine amplitude of 25.8066% of the mean. A 4096-phase scan gives P approximately .456838 to .792321; under the trace-only mapping w=-1+(2/3)d ln E/d ln X, the asymptotic phase scan spans approximately -.998986 to -.821367. Grid extrema are numerical rather than certified. Mellin-periodization methodology: https://algo.inria.fr/flajolet/Publications/mellin-harm.pdf and hierarchical spectral controls: https://arxiv.org/abs/1610.03292.

## 3. A smooth finite-range benchmark, its instability, and actual quantum energy

On the cubic Brillouin zone let q(k)=4 sum_i sin^2(k_i/2), the nearest-neighbor Laplacian symbol, and t(k)=q(k)^20. This is a positive stencil of range 20 in graph distance. At small k, t~|k|^40 and the integrated spectral density near zero is N(t)~t^(3/40)/(6*pi^2). For E(X)=int_BZ X/(X+t(k)) d^3k/(2*pi)^3, scale k=X^(1/40)y and use the radial beta integral. The result is E(X)~[1/(80*pi*sin(3*pi/40))]X^(3/40). This gives the requested w=-.95 in the trace-only mapping without a log-periodic correction, but the high derivative order is a supplied tuning. A fixed positive perturbation epsilon q(k), consistent with all the symmetries of the stencil, dominates below X of order epsilon^(20/19). There the resolvent has a finite slope and w tends to -1/3 under the same mapping. For t=q alone the 3D expansion is E(X)=A X-X^(3/2)/(4*pi)+o(X^(3/2)), where A=int 1/q. For a positive acoustic coefficient epsilon the subleading coefficient scales as epsilon^(-3/2) at fixed epsilon. The cubic example is not a claim about a chosen Singer sequence's density of states.

For a real oscillator field with squared frequencies t+X, its actual zero-point increase is instead Z(X)=(1/2) int (sqrt(t+X)-sqrt(t)) dmu(t). For any normalized positive density of states, Z(X)<=sqrt(X)/2, excluding a positive leading exponent below 1/2. If N(t)~C t^a with 0<a<1/2, differentiation and rescaling give
Z(X) ~ [a C B(a,1/2-a)/(4(a+1/2))] X^(a+1/2).
For a=.075 this predicts w=-37/60, not -.95. This oscillator comparison does not cover non-Gaussian constitutive energy, and it does not remove the supplied high-order kinetic term. It tests the assumption that spectral dimension alone implies the proposed energy law.

## Replay

Run node replay.js (no packages). The finite hierarchy rank checks, phase scan, and cubic Brillouin-zone quadrature are independent numerical controls for the exact asymptotics. The quadrature tiling uses signed and permuted copies of the wedge k=(r,ur,vr) with r in [0,pi] and u,v in [0,1], then a uniform mesh in ln r. The energy is evaluated without subtracting nearby square roots. Slopes and w use derivatives of the actual kernels rather than fitting finite differences.

## 4. What actually washes out the hierarchy oscillations?

Shift one family's log-scales by a phase phi in [0,b): e.g. replace t_j by exp(-phi)t_j. Its leading periodic function becomes exp(a phi) P(u+phi). Any positive mixture of families therefore convolves P against an effective positive phase measure eta after absorbing the weight exp(a phi). All Fourier coefficients of P are nonzero, so the convex combination has a constant leading coefficient if and only if eta is uniform on the log-phase circle, by uniqueness of Fourier coefficients of a finite measure. A finite mixture never yields an exact pure leading power, although equally weighted effective phases phi=jb/m remove every harmonic whose index is not divisible by m. For a=.075, the first remaining cosine amplitude drops from 25.8066% for one family to 0.425903% for four staggered phases and 0.00194249% for eight. The exact statement concerns leading asymptotics: the one-sided cutoff still produces an O(X) analytic correction. Thus searching for many scales in a single recursion is insufficient; a pure exponent would require a source for phase averaging or another mechanism rather than only matching a slope.

## 5. Incommensurable Pascal recursion smooths phases without an external mixture

There is a constructive alternative to inserting a uniform phase measure. Give every node two continuation branches with gap contractions r_1,r_2 in (0,1) and weight factors w_1,w_2>0, plus a stopping mass 1-W at its own scale, W=w_1+w_2<1. The root scale is 1. The resulting normalized positive measure places weight (1-W)*binomial(k+l,k)*w_1^k*w_2^l at scale r_1^k r_2^l. This Pascal multiplicity counts ordered words with the same factorization. The finite-depth omitted mass is W^L.

Set b_i=-ln r_i. If the unique positive solution of sum_i w_i exp(a b_i)=1 has a<1 and b_1/b_2 is irrational, the response is a true leading power without residual log-periodicity. Proof: let y=-ln X, F(y)=exp(a y) E(exp(-y)), and p_i=w_i exp(a b_i). The source recursion is
F(y)=g(y)+sum_i p_i F(y-b_i), g(y)=(1-W)exp(a y)/(1+exp(y)).
Expansion gives convolution of g with the renewal measure on sums of iid steps b_i with probabilities p_i. The two-sided key renewal theorem applies because g is smooth with exponential tails and steps are non-arithmetic with finite mean. Consequently
F(y) -> (1-W)*pi/[sin(pi a) * sum_i p_i b_i] as y->infinity.
The derivative response obeys the same theorem with forcing g(y)/(1+exp(-y)), whose integral is a times the integral of g by integrating g'. Thus the logarithmic slope also tends to a. Primary source for Blackwell's renewal theorem: https://doi.org/10.1215/S0012-7094-48-01517-8.

Exact control: choose r_1=2^(-13), r_2=3^(-13), w_1=1/4, w_2=1/6. Unique factorization guarantees b_1/b_2 irrational. The tilted branching probabilities are both 1/2 at exactly a=1/13, so the predicted trace-law w=-37/39, approximately -.94871795. The prefactor is .65751017146332. At y=2000, the tilted Pascal replay gives .65750962436442 and w=-.94871724842935; at y=10000, .65751017145941 and w=-.94871794870628. This is an explicit alternative to the single-ratio hierarchy, not a native geometric derivation of branch weights or scales; it also does not defeat the ground-energy no-go. The required mechanism in this response model is incommensurate scale composition, not an imposed continuous bath.

Run node renewal.js for the exact Pascal recurrence and numerical convolution. All omitted positive forcing terms beyond the maximum depth sum to at most 2*exp(-60) in its normalized, tilted representation (and the derivative forcing is no larger).

