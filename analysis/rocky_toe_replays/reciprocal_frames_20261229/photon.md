# A finite-coupling spacetime Villain monopole-current theorem and reciprocal Gaussian control

Intake: `be243d6480803b4b8caf553b1c1947736b364f62` and the incoming Pass 13140 reservation `cf6ca0e5772b5c79c5481ac652d53df1fce1c2ce` (no substantive new photon results at reservation). Reviewed the previous actual pure Wilson Hamiltonian equal-time flux-tail/periodic-primitive certificate in `analysis/rocky_toe_replays/frame_selection_20261229/photon.md`. This extends its *spatial* rare-defect bound in a different regulator with an actual four-dimensional spacetime current bound. It does not replace the Hamiltonian result by fiat. Primary background: [Guth, Phys. Rev. D 21 2291 (1980)](https://doi.org/10.1103/PhysRevD.21.2291), [Fröhlich–Spencer, CMP 83 411–454 (1982)](https://doi.org/10.1007/BF01213610), [Regev–Stephens-Davidowitz, An Inequality for Gaussians on Lattices](https://doi.org/10.1137/15M1052226), [Sulejmanpasic–Gattringer, Abelian gauge theories on the lattice](https://arxiv.org/abs/1901.02637), [Anosova et al., self-dual gauge theories in 4d](https://arxiv.org/abs/2203.14774). Their established Coulomb-phase/modified-Villain results are not new here. The contribution is an explicit finite-volume Gaussian-lattice certificate and simple volume-independent joint occupancy/current path bounds, plus a comparison to the native fixed-coupling objective.

## 1. Exact ordinary Villain factorization on periodic cubic spacetime

Consider periodic 4D cubic cell complex (every extent at least 2), oriented coboundary maps d_k. Ordinary Euclidean Villain action, with compact angles A on links and unbounded integer plaquette variables n (no restrictions):

    S(A,n)=β/2 ||d_1 A+2πn||², β>0.

Let Q be the orthogonal projector onto im d_1 and P=I−Q. Let y=P n and Λ=P Z^F. This is a full lattice in im P because the kernel im d_1 has rational basis. On the torus, ker P intersect integer plaquette cochains equals d_1 Z^E: an integer real-exact 2-cocycle has zero integral class, since the torus has torsion-free integral cohomology. Pick n_y in each coset. Summing n=n_y+d_1 k and integrating compact A unfolds the image d_1 A into the full exact real subspace: a compact angular integration pushed forward by d_1 is Haar on im d_1/(2πd_1 Z^E), and the k sum is exactly the periodization of its Gaussian integral. The orthogonal exact and complementary field-strength components are independent:

    F=d_1 A+2πn = X+2π y,
    X ~ N(0,β^{-1}Q),
    Pr(y) = exp(−2π²β ||y||²)/Σ_{z∈Λ}exp(−2π²β||z||²).

This includes all harmonic sectors and monopole currents. In particular the monopole current m= *d_2 n=*d_2 y on dual links is integral and divergence-free, because d_2 d_1=0 and d_3 d_2=0. No projection onto a flat gauge sector is used in the tail proof.

## 2. Exact volume-independent spacetime monopole probability bound

For any real dual-link test vector f, let v=d_2^T *^{-1}f in im P. Completing the square gives

    E exp(t⟨f,m⟩) = exp(t²||v||²/(8π²β)) Θ_Λ(tv/(4π²β))/Θ_Λ(0),
    Θ_Λ(z)=Σ_{y∈Λ}exp(−2π²β||y−z||²).

Poisson summation writes Θ as a Fourier series with strictly positive Gaussian coefficients. Hence Θ(z)≤Θ(0) for all z. Thus every directional current cumulant has the Gaussian MGF upper bound, valid at arbitrary volume and coupling. In particular covariance is bounded in the PSD order by (4π²β)^{-1} *d_2 d_2^T *^{-1}. This strong sub-Gaussian theorem concerns the centered full lattice, not a truncation of n.

The periodic cubic symbol of d_k is wedge multiplication by the vector (e^{ik_a}−1)_a. Its maximum squared norm is ≤16. Take f supported on a set S of N distinct dual edges, with f_e=±1. On the event f_e m_e≥1 for every e∈S, ⟨f,m⟩≥N. Chernoff with t=4π²βN/||v||² gives exp(−2π²β N²/||v||²). Since ||v||²≤16N, summing over 2^N possible signs yields

    Pr(all N specified edges have m_e≠0) ≤ min(1,[2 exp(−π²β/8)]^N).

For a single edge one can use ||v||²=6 and get 2 exp(−π²β/3). On a degree-eight dual cubic graph, the number of rooted self-avoiding length-N paths is at most 8·7^{N−1}; for periodic extent two, distinct parallel labelled edges are counted separately and this upper bound still holds. Consequently

    Pr(exists occupied simple path of length N from specified dual vertex)
      ≤ min(1,(8/7)[14 exp(−π²β/8)]^N).

The sufficient threshold β>8 log14/π²=2.1391... ensures exponential tail, in fixed elementary coupling, for connected support of large radius. Finite torus winding paths similarly bounded (if a noncontractible cycle exists, erase only contractible loops and witness a path of at least min extent−1); for cubic equal extents L use union over L⁴ vertices. A directed current-consistent simple path requires a prescribed sign on each traversed edge; its threshold improves to 8 log7/π²=1.5772... (no sign union). Current conservation ensures a finite support decomposes into directed cycles, but the *connected support* can include chains of small touching cycles, so use the unoriented path bound to control this stronger event. These bounds concern topology and support of magnetic current, not the Wilson-loop perimeter law or long-distance photon spectral shape. They do not infer a phase transition at the sufficient threshold.

Sharper geometry-specific tests can use the actual ||d_2^T *^{-1}f||² rather than 16N. The same proof works on any finite oriented complex with torsion-free relevant cohomology and bounded weighted incidence norm. In an anisotropic positive plaquette action β_p, unfold using the β_p-weighted orthogonal complement. The exact MGF bound is exp[t² Σ_p ((d_2^T *^{-1}f)_p)²/β_p /(8π²)]. In temporal lattice spacing δ with β_temporal=1/(hδ), β_spatial=δ/h, the crude bound becomes weak as δ→0. In particular, the current tail proof is genuinely four-dimensional and volume-uniform at fixed **nonzero time step**, but cannot be asserted to hold at fixed h in the continuous-time Wilson limit. Treating β_p-spatial as fixed while taking that limit would be inconsistent.

## 3. Exact ordinary Villain Wilson-loop correction is a positive shifted dual theta ratio

For any integer plaquette surface Σ with boundary current J=d_1^TΣ, the Wilson insertion is exp(i〈Σ,F〉), since 〈Σ,n〉 is integer. Independence above gives the *unrestricted* Villain Wilson expectation exactly:

    W_full(J)=exp(−||QΣ||²/(2β)) E exp(2π i〈PΣ,y〉).

Poisson summation gives the second factor as Θ_dual(PΣ)/Θ_dual(0), where Θ_dual(z)=Σ_{w∈Λ*} exp(−||w−z||²/(2β)) and Λ* is the reciprocal lattice in im P. This factor is strictly positive, at most one, and independent of the choice of integer Σ because the difference lies in Λ*. This yields an exact separation of the Gaussian Maxwell contribution and the compact-defect/harmonic correction; no cancellation of sign into an unphysical complex Wilson expectation is possible. Thus in the full pure Villain theory 0<W_full(J)≤W_Gauss(J), the Gaussian field sets a lower bound on total externally charged free energy. This is not an upper bound on string tension and does not prove deconfinement. It specifies the theta ratio whose long-distance control is necessary. In the open four-cube the extra factor for every elementary Wilson face evaluates to 0.6169231 at β=.3, 0.9894539 at β=1.2, 0.999994158 at β=2.5 and 0.99999999898 at β=4 from the finite Gaussian enumeration. These are finite-box numerical controls, not a large-loop result.

## 4. Exact conditional fixed-coupling photon plus reciprocal electric current

For a comparison with the native gauge platform, impose the local integer constraint d_2 n=0, and separately choose zero integral harmonic flux. This is the known modified Villain no-monopole theory with a selected topological sector, not a derivation of that sector from the unconstrained model. Then y=0, and exact Gaussian F distribution follows at *every* β. Gauge fixing to coexact link coordinates gives A_cov=β^{-1}(d_1^T d_1)^+, omitting harmonic torons. For an integer conserved current J=d_1^T Σ from any contractible lattice worldline (e.g. a moving particle plus its return/current partner), all angle and branch gauge redundancies leave exp(i⟨J,A⟩) invariant. Its expectation is exactly

    W(J)=exp(−J^T (d_1^T d_1)^+ J /(2β)).

For two such dynamic worldline currents, the exact connected logarithm

    log[W(J+K)/(W(J)W(K))]=−J^T(d_1^T d_1)^+K/β

is symmetric under exchanging the currents. It is the complete positive Euclidean Gaussian integration over the photon, not a frozen external background. Any finite sum over matter worldlines with nonnegative supplied weights w(J) gets the exact reciprocal reweighting w(J)W(J), and conditional photon A moments follow differentiating the same Gaussian generating functional. For a rectangular conserved static current and infinite temporal extent, dividing the exponent by its temporal length gives E(R)=β^{-1}[G_3(0)−G_3(R)], where G_3 is the cubic spatial inverse Laplacian with zero mode removed. This is a finite-coupling Coulomb interaction (asymptotically −1/(4πβ R) after subtracting self-energies). The formula has exact spacetime current conservation and cross-interactions. It is not an interacting fermion construction or proof that the photon remains exactly free after summing over finite-density charged matter.

Transverse spatial Fourier modes in the no-monopole zero-flux vacuum are Gaussian with frequency denominator 4 sin²(k_0/2)+ω_s², ω_s²=4Σ_i sin²(k_i/2). In infinite time the normalized transverse propagator is

    C(t,k)=exp(−ε(k)|t|)/(2β sinh ε(k)),
    ε(k)=2 asinh(ω_s/2).

On a temporal ring one sums periodic images. Thus two independent transverse modes have a true transfer-matrix pole at nonzero β, with ε(k)/|k|→1, without elementary-coupling dilution. This explicit dynamical comparator is obtained by supplying the monopole constraint, not by proving that the ordinary Villain or Wilson-Hamiltonian model automatically flows into it. Integrating actual dynamical charged matter changes this correlator and may screen or Higgs it; anomalous chiral sectors are not addressed here.

For a bounded positive matter weight M(A) with e^{-C}≤M(A)≤e^C (e.g. a finite number of bounded gauge-dependent loop insertions), the unconstrained Villain path bound remains valid up to e^{2C} by reweighting. If C is extensive in spacetime volume, this estimate loses uniform control; a finite-density mobile charged matter proof needs a different argument. This clarifies which fixed-coupling obstacle has been moved and which remains.

## 5. Independent numerical replay

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py` ran successfully. Builds actual signed coboundaries in 4D for periodic L=2,3 and a single open four-cube. Verifies d²=0, cohomology rank six on the torus, exact Fourier norm ≤16. On the four-cube consistently boundary-oriented current Gram is K_{2,2,2,2} graph Laplacian with spectrum 0, 6^4, 8^3. Its integer current lattice is all zero-sum integer vectors on eight boundary cubes, since each square boundary column joins two cubes with opposite signs and this graph is connected. Enumerates the finite box |m_i|≤2 (a numerical control, not the analytical proof of the infinite-lattice Gaussian theorem) at five couplings. Tests 795 MGF inequalities, covariance domination and 40 multi-edge occupancy bounds, 120 elementary Wilson characteristic evaluations; 180 reciprocal worldline identities on actual 4D incidence boundaries; periodic time propagators through L=128 and T=1024. All passed. Exact infinite Gaussian/pole and full rare-current statements are from the preceding proof. No Monte Carlo inference of an exponentially small rare event, no full repo CI/hardware, no completed TOE.
