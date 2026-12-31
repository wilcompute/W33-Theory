# Loss-transparent continuation of a gauge-dressed fermionic collision

## Scope and prior work
The preceding packet's exchange.py constructed an exact order-three logical partial SWAP on two affine four-dimensional fermion memories (18 modes, six particles). Its exchange_loss.py showed the moving code satisfies instantaneous one-dressed-loss Knill–Laflamme (KL) conditions, including the large excursions outside the stationary code during the physical three-pulse sequence. Instantaneous KL does not establish that the remaining evolution preserves those syndromes, or that one final decoder can work without knowing the event time. We address both issues by a new number-sector Hamiltonian extension.

The earlier affine memory loss-transparent logical generators (prior Jan01d matter.py) use particle-count-dependent factors on an encoded generator. Here a different problem arises: the collision temporarily leaves the stationary encoding, and a site-dependent occupancy energy acquires a different missing-charge offset. The approach below is the correction of that offset in the actual moving loss spaces, not an arbitrary extension of the final logical gate. The general error-transparent-evolution concept and body-order challenges are established (Vy, Wang and Jacobs, [arXiv:1210.8007](https://arxiv.org/abs/1210.8007); Ma et al., [arXiv:1909.06803](https://arxiv.org/abs/1909.06803)). This construction is specific to the present affine collision.

## Exactly conserved charge and the physical jump model
Write $N_A,N_B$ for the occupations and $T=\sum_i b_i^\dagger a_i$, with the compact Wilson link shift understood in every term. In the parent six-particle sector take $E=(N_B-3)\bmod3$. In the daughter five-particle sector provide a single unit compensating charge at A, so the same relation defines $E$. An annihilation at A leaves $E$ unchanged and an annihilation at B shifts $E\to E-1$. The compensator is a charged reservoir record, not an assumption that charge disappears. One can view the jump as transferring the charge into the provided reservoir with the appropriate Wilson shift. The combined matter/reservoir charge and exact local Gauss law are preserved. This is the same *common loss-reference* error model as the preceding KL result; truly escaped charge, or a position record outside our model, would require a separate treatment.

A charge-controlled sector selection allows the single Hamiltonian to act on the parent and daughter sectors differently using orthogonal projections onto total fermion count. Such control is supplied. The five-particle hold constructed below commutes with $N_A,N_B$; this is crucial because it therefore also preserves the Gauss-fixed link value independently of the detailed matrix elements.

## Exact extension across arbitrary loss times
Let $V_0$ be the stationary pair-code isometry. In both particle-number sectors use pure orbital evolution $R_N(t)=\exp[it(T+T^\dagger)]$ during splitter legs. For the six-particle parent the previously supplied splitter energies are constant on the reachable subspace, so this pure rotation is exactly its actual action. For the daughter we explicitly select the same pure orbital rotation. Fermion covariance gives
$$
 R_5(t)c_i R_6(t)^\dagger=\sum_j u_{ji}(t)c_j
$$
for some unitary one-body matrix $u$. This expression only rotates the loss syndrome labels, never the logical state. It guarantees continuation after a loss during either splitter once the diagonal hold is properly extended.

At the middle parent state $V=R_6(\pi/4)V_0$, write $m=N_B-3$. The actual hold has parent energies $f(0)=0, f(\pm1)=1, f(\pm2)=6, f(\pm3)=25.5$, and duration $\pi/3$. Let $P_b^{(5)}$ project onto daughter occupation $N_B=b$. Define two fixed (input-independent) daughter subspaces:
$$
 S_{b,A}=\operatorname{span}\{P_b^{(5)}c_i V|\ell\rangle:i\in A,\ell=1,\ldots,16\},\qquad
 S_{b,B}=\operatorname{span}\{P_b^{(5)}c_i V|\ell\rangle:i\in B,\ell=1,\ldots,16\}.
$$
The prior exact Gaussian integer adjacent-parent-slice loss Gram certificate proves $S_{b,A}\perp S_{b,B}$ at each of the six daughter occupations. One does not need to know which site was hit, since those spaces already separate coherently in the daughter Hilbert space. With $Q_{b,A},Q_{b,B}$ their orthogonal projectors, define
$$
 H_5^{\rm hold}=\sum_{b=0}^5 [f(b-3)Q_{b,A}+f(b-2)Q_{b,B}].
$$
Set the orthogonal complement's energy to zero (any block-diagonal choice would suffice). The Hamiltonian is positive and preserves Gauss exactly. It is a fixed, potentially high-body operator; no state-dependent feedback or event-time flag appears. Unlike ordinary occupancy-only continuation, the parent energy is restored on each daughter component according to the loss-site information encoded in the syndrome.

For all real hold times $s,t$, and every loss mode $i$, we obtain directly
$$
 e^{-itH_5^{\rm hold}}c_i e^{-isH_6^{\rm hold}}V
 =c_i e^{-i(t+s)H_6^{\rm hold}}V.
$$
This is an exact intertwining equality for the whole moving logical code, not perturbative. It applies to arbitrary coherent linear combinations of mode losses by linearity. Combining with the splitter covariance shows that for an event at any time $t\in[0,5\pi/6]$, there is a unitary syndrome transformation $u(t)$ with
$$
 U_5(T,t)c_i U_6(t,0)V_0=\sum_j u_{ji}(t)c_j V_0 U_L.
$$
The logical operation is the desired $U_L=P_{\rm sym}+e^{2\pi i/3}P_{\rm anti}$ independently of the event time or lost mode. Since the final static KL isometry ($\sqrt3[c_jV_0]_{j=1}^{18}$) has mutually orthogonal ranges, one fixed ideal decoder outputs the logical register and an eighteen-dimensional syndrome register. No classical arrival-time measurement, recovery-time estimate or event-site flag is needed. One arbitrary single dressed loss is correctable at any point in the ideal collision, including coherent combinations of event times whenever modeled by the corresponding linear error span. Multiple losses, faulty decoder and circuit decomposition remain unaddressed.

An occupancy-only daughter hold does not implement this exact local-in-time transport. On common occupied daughter slices it would need to reproduce both $f(b-3)$ and $f(b-2)$ up to constant syndrome-site shifts. Their difference varies across those slices (−5,−1,1,5 at $b=1,2,3,4$). Even allowing a syndrome scalar phase per site cannot generally resolve that discrepancy. In fact a stronger occupation-determinant-diagonal no-go follows from the exact column supports: in the four shared slices, the A and B subspaces have respectively 216, 648, 648 and 216 common computational-basis rows, despite their exact orthogonality. Any diagonal operator attempting to assign both distinct parent energies to these overlapping amplitudes must fail. The verifier additionally searches for individual pairs of loss modes which share rows across two or more slices with different parent-energy differences; such pairs rule out repairing the diagonal operator even by assigning a separate constant syndrome phase to each fixed loss mode. Thus in the untagged common-reference model the parent-energy correction requires access to a genuinely coherent syndrome observable, not a classical occupancy readout. This is not a general no-go against other possible low-body controls, arbitrary syndrome mixing or final-only decoders; it explains why the straightforward bare extension fails in the reported comparator.

## Autonomous collision: exact chiral-clock extension
The preceding autonomous collision used a directional clock wave packet and a static position-programmed Hamiltonian. Use the same three spatial regions but select the five/six-particle data Hamiltonians just described. In the ideal chiral clock model,
$$
 H=-i\partial_x+H_{\rm data}(x),
$$
the characteristic starting at $x_0$ experiences the same ordered splitter/hold/splitter sequence, assuming its start lies before all regions and readout after all regions. The splitter areas and hold phase integrals are unchanged. If the single loss strikes at a fixed external time, different characteristics can lose in different pulse regions. Nevertheless the formula above applies independently to each characteristic. The clock and loss syndrome may remain correlated with one another, but the output logical factor is *identical* in every characteristic. The same fixed recovery works without reading either clock position or event time. This also applies to position-dependent linear loss amplitudes within the stipulated charge reference (provided one accounts for the success norm of that chosen error).

This exact ideal clock has unbounded energy. On the preceding finite periodic directional lattice clock $H_c=-v(S+S^\dagger)/2$ plus $vI$, use smooth compact pulse profiles and a directional wavepacket; the same positive data blocks can be installed at fixed clock positions. In the envelope after removing the carrier phase, central difference approximates $-i\partial_x$ with pointwise remainder bounded by $\|\partial_x^3\psi\|_\infty/(6v^2)$. The same Duhamel comparison with characteristic propagation works on the two time intervals before and after a single dressed jump. The jump operator is a bounded, clock-independent map of norm at most one for an individual fermion annihilator. In the ideal input code its success norm is $1/\sqrt3$, independent of time and state. Smooth pulse profiles bound envelope derivatives uniformly in jump time (differentiate each finite-duration position-dependent propagator and use bounded derivatives of the profiles). Therefore the unnormalized single-mode jump output has norm error $O(v^{-2})$ uniformly in event time, and normalized decoded wrong-logical probability is $O(v^{-4})$, for fixed smooth program, time and packet. Conditioning changes the bound only by a finite constant because the ideal success norm is nonzero. This is an asymptotic controlled error estimate, not a finite-clock numerical loss simulation or a clock-resource optimum. The clock program, reservoir, directional state and readout remain supplied, and this does not derive an autonomous microscopic interaction law from scratch.

## Reproducibility
Run:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json
```
Standalone NumPy/SciPy; it reconstructs the signed affine geometry, the complete fermionic occupation bases, CAR hoppings and exact Gaussian-integer middle code. Orthogonality assertions are exact integer products. Projector application uses numerical SVD of integer-column matrices (the exact projectors are defined by their column spaces). It tests final decoded logical fidelity and syndrome-factorization for all loss modes at sampled unknown times without postselecting on the syndrome. The theorem itself covers the full time continuum. The full basis counts are 18,564 six-particle and 8,568 five-particle determinants, with 39,312/16,380 forward CAR hopping terms. The exact integer cross-Gram checks comprise 124,416 entries. Twelve time samples and eighteen loss modes (216 events, sixteen logical basis inputs each) give worst logical/syndrome factorization residual below 9e-16. The corresponding bare daughter occupancy-only control achieves worst fixed-decoder entanglement fidelity 0.566026. The ideal repaired decoder fidelity is one to floating precision.
