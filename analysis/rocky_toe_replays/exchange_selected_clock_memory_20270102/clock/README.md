# A real five-channel exchange selector, reciprocal payload, and an acoustic clock alternative

This follows Life 0.220, commit 5b611a46c, and specifically the exact independent-layer obstruction and affine escape `nonlinear_clock_and_covariant_matter_20270102/nonlinear/{README,bypass}.md`. Prior torus-code clock tags (torus_code_and_local_clocks_20261231/charge.md) used antiferromagnetic tag assignments, while coupled_exchange_20261231/activation.md compared different cone speeds. Our new use is a finite quantum channel selector with a source resolved at finite gap, a polarity-staggered acoustic response, and nonlinear gravitational falsifiers. The 4-direction protected fermion space and tetrahedral stiffness (protected_exchange_forces_20261231/shear.md) motivate, but do not establish, the four branch addresses.

## 1. Uniform exchange selects the coefficient, not an adjusted amplitude

One token moves on a connected selector graph. For each edge use the positive operator J_ij(I-SWAP_ij) on its two binary occupation sites, restricted to exactly one token. This is precisely the weighted graph Laplacian. Its unique ground vector is uniform over every vertex for ANY positive weights. Thus on a graph of five positions, a distinguished central branch projector Q has expectation 1/5. The remaining four branches have total probability 4/5. The star consists of the four binary words of the two readiness flags and one central branch; on the star all four leaves can be associated to tetrahedral directions. The gate is the actual projector

    F_x = Q_x + (I-Q_x) R_x,       R_x = n_{x1} n_{x2}.

No identity-only event need be counted: a payload exchange is permitted in the central branch even when the outer readiness pair is not satisfied. The central branch may be connected to every leaf with the same primitive exchange used inside the clocks. The stationary readiness is exactly <F>=2/5 at half filling in the independent ground state. The star unit-strength eigenspectrum is 0, 1 (m-1 copies), m+1, where m=2^r leaves. Q creates only the symmetric excited mode of gap (m+1)J_branch, not the small leaf-difference modes. All 728 connected labeled five-vertex graphs and 15 weighted/full selector controls verify the uniform ground and response; the minimum unweighted positive gap among the connected graphs is the path gap. The bare negative adjacency does NOT have this property: the star ground has center probability 1/2 and gives conditional beta=7/4. The degree term is the direct consequence of using I-SWAP; it is not an independently adjusted mass.

For r half-filled layers and one branch per binary word plus the distinguished center, A=1/(1+2^r), B=1-A, P=2^-r, so s=BP/(A+BP)=1/2 for every r. The previous static coefficient beta_R=1-1/(2r), affine result beta_F=1/2+(beta_R-1/2)/s, hence

    beta_F = 3/2-1/r.

Within this supplied architecture precisely TWO layers give beta_F=1. No continuously fitted 1:4 probability is needed, but the presence of one distinguished central label, 2^r distinct leaves, the product-or-center eligibility rule, half filling and host lattice are still modeled inputs. In particular we have NOT derived why nature selects this branch register.

## 2. The selector is dynamical, not projected out

At a source y the selector and clocks remain quantum. For the symmetric equal-star source the exact invariant 2-dimensional channel subspace (uniform ground and symmetric excited) has block operator

    V = [[A+B R_y, sqrt(AB)(1-R_y)],
         [sqrt(AB)(1-R_y), B+A R_y]].

The unperturbed excited block has H_clock+Delta. At remote x the source does not act on its local selector, so the readout is exactly A+B R_x. Let O_c=B(R_x-P), v=B(R_y-P), D=1-R_y, g the clock ground, R_0 the reduced resolvent and R_Delta=(H_clock+Delta)^-1. The second response is the frozen-selector coefficient plus the exact excited-block correction

    AB [<u|O_c|u> + 2 <O_c g|R_0 D|u>],    u=R_Delta Dg.

Every term was compared independently to full two-channel resolvents for 18 finite cases (two observables), including gaps .3,2,12. For general weighted connected selectors, sum this correction over excited eigenmodes with weights |<j|Q|g>|²; 15 full five-channel tests. No large-gap limit is needed.

For the far-field coefficient, in imaginary time the additional term in the connected three-point function is the selector two-point covariance C_Q(t-s) times <delta R_x (1-R_y(t))(1-R_y(s))>. C_Q is a finite sum of positive decaying exponentials with nonzero gap. At half filling each clock layer contributes only pair heat kernels to this triple, so every term with a single far propagator factors its whole far time integral from a finite source-local integral, giving only the Newtonian monopole renormalization. Two or more far propagators are bounded by sup K_R=O(R^-3), integral K_R=O(R^-1) and the finite integral of C_Q, thus O(R^-4) or faster. Terms with no far propagator cancel by connectedness. Therefore finite positive selector mixing cannot change the leading R^-2 static coefficient beta=1 after monopole renormalization. This is the same fixed-order weak-source, thermodynamic-then-far-field order used previously; it does not imply nonperturbative Einstein gravity.

## 3. The payload itself is the reciprocal exchange source

Take two payload registers and use H_int=g F_y (I-SWAP_payload). This is a positive local conditional exchange. Its symmetric sector costs zero; antisymmetric sector acts on the selector and clocks as the actual potential epsilon F_y with epsilon=2g. This works for each antisymmetric pair of any local Hilbert dimension (provided such a pair exists). Two payload pairs give exact conditional sectors. The mixed ground-energy shift begins at

    delta E_12 = -2 epsilon1 epsilon2 <delta F_y g | R_0 | delta F_z g>.

For y != z, selector excitations created at one location cannot be cancelled by the other, hence only the frozen-selector averaged cross covariance contributes. The finite fixed-occupation lattice has a removed zero mode: mixed response may be positive/repulsive depending on positions and graph. On growing 3D graphs at fixed far but subvolume separation, the leading inverse Laplacian is positive and gives attraction. Twenty-one reciprocal sector ED comparisons on weighted ring, ordinary ring and cube verify the perturbative cross term including both signs. This does NOT imply an actual inertial mass coupling, universal stress-energy, or the selection of the conditional many-body gate from unconditional two-body swaps. The interaction is still supplied, but its source strength is now an exchange eigenvalue, not an external potential number inserted independently.

## 4. Spatial arity improves from O(1/n) to O(1/n²)

Use the same gate at both endpoints x,z != y of a physical displacement, readiness F_x F_z. Each independent clock density has uniform fixed-k moments p_l=(k)_l/(n)_l. Conditional two-point response involving n_x n_z and n_y is exactly p_2 p+(p_2-p_3)(K_t(x,y)+K_t(z,y)); then square across independent layers and expand AB(R_x+R_z)+B² R_x R_z. At p=1/2, p2-p3=p c. Taking the coefficient of a single far kernel per endpoint, dividing by unperturbed spatial readiness S=A²+2AB P+B² p2², and comparing to local normalized lapse gives the endpoint multiplier

    q_n = (A+BP)(A+B p2)/S = 1-1/(4n²-10n+7).

Therefore the conditional eikonal weak-field relation gamma=2q_n-1 approaches one from below at O(n^-2), rather than the earlier single-clock O(n^-1) correction. The complete finite first-order response (including all higher powers of kernels, not just its monopole) is independently checked against ED. This is a prescribed two-endpoint spatial gate and common-cone interpretation, not a derivation of the metric.

## 5. Independent-clock spectral obstruction survives

For each fixed-half layer, the exact linear occupation excitation is a single Laplacian magnon with E=J lambda(k). At nonzero k, F_k separates into the one-density sector, the two independent density sector (one magnon in each layer) and local excited selector modes. In the thermodynamic limit their equal-time spectral weights are respectively .08, .04, .12 (sum .24 = variance of the projector). The one-density pole gives inverse-k² static susceptibility by its quadratic dispersion; the pair continuum has finite integral in three dimensions as k→0; selector excitations are gapped. Pair threshold in infinite momentum continuum is quadratic too. Exact finite discrete Fourier sums through 32³ verify the complete weight sum rule. Thus the native beta/gamma success still has the wrong scalar pole for relativistic propagation. This is not a new claim about the existence of real gravitons.

## 6. Opposite polarities give a real acoustic alternative in an ordered large-spin limit

Try two ferromagnetic spatial layers with antiferromagnetic on-site rung exchange J,K>0:

    H = -J sum_<xy>,a S_xa.S_ya + K sum_x S_xA.S_xB.

At a classical/large-spin antialigned ordered state S_A=+S xhat, S_B=-S xhat, define staggered and uniform transverse vectors q,p=(a∓b)/sqrt(2). The opposite Berry signs make q_y,p_z and q_z,-p_y conjugate. The quadratic Hamiltonian is S²/2 [J lambda(q_y²+q_z²)+(J lambda+2K)(p_y²+p_z²)]. Therefore both staggered modes have

    omega² = S² J lambda(k) [J lambda(k)+2K],
    c = S sqrt(2JK),
    static staggered susceptibility = 1/(S² J lambda(k)).

The uniform response instead stays finite. Use opposite readiness polarities R=n_A (1-n_B) with n_a=(1+S_az/S)/2. Linear readout is staggered, not uniform, so the same positive star selector can couple to the acoustic pole and the inverse Laplacian. Unlike the conserved density construction, staggered density is not separately conserved under rung exchange. This is a standard spin-wave method applied to our actual clock gate, not a claim that such bilayers are new physics. See [Lieb-Mattis](https://doi.org/10.1063/1.1724276) for finite spin order, [antiferromagnetically coupled layers](https://doi.org/10.1103/PhysRevB.67.184404) for established spin-wave context, [Caputo-Liggett-Richthammer](https://arxiv.org/abs/0906.1238) for interchange/exclusion. 63 harmonic frequency and susceptibility tests. Nine actual spin-half quantum checks on two-layer rings/cube show finite singlet ground and baseline selector readiness .4935-.5953 rather than .4; at K/J=4 strong rung singlets are gapped. Thus spontaneous suitably oriented order in 3D at fixed finite quantum coupling, selector integration and equal photon/matter speeds still need proof. Long-wave scalar Goldstone modes are not spin two.

## 7. Even that repair fails beyond weak PPN without new geometry

In a coplanar classical antialigned sector n_A=(cos theta,0,sin theta), n_B=-n_A. R=(1+sin theta)^2/4 and normalized readout N=1+sin theta+sin²theta/2. The continuum exchange energy is exactly proportional to (grad theta)^2 in this sector; outside a static source theta is harmonic. (Finite lattice chain controls solve exact sine-gradient stationarity, with pinned endpoints.) Renormalize the far monopole so theta=Phi. Then

    N = 1+Phi+Phi²/2-Phi³/6+...,
    N_Schwarzschild = (1+Phi/2)/(1-Phi/2)
                   = 1+Phi+Phi²/2+Phi³/4+....

Both coefficients beta and gamma can agree at leading weak order, but the cubic lapse coefficient differs by -5/12. All-orders exact equivalence is impossible with a bounded trigonometric-polynomial finite readiness gate on this fixed harmonic angle: the rational Schwarzschild lapse has a pole whereas the finite polynomial is entire under complex theta. This is conditional on the flat harmonic-field interpretation (no claim about arbitrary curved angular coordinate or nonlinear tensor dynamics). If the coordinate propagation gate is exactly N², the inferred spatial metric is N^-2, whose quadratic coefficient is 2 rather than the isotropic Schwarzschild value 3/2. Thus even matching weak beta/gamma and an acoustic scalar cannot dispense with independent nonlinear geometry constraints.

Replay: python star_clock.py, python selector_graphs.py, python acoustic_clock.py. NumPy, SciPy, SymPy. Frozen JSON adjacent. All model-specific scope limitations above.
