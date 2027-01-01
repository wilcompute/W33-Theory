# Quantized chiral transport can read a protected volume sign into compact electric flux

This is a 1+1-dimensional, externally cycled **conditional matter comparator** (the adiabatic parameter is a synthetic extra dimension). It is not a claim of a derived 3+1-dimensional chiral family or spontaneous cosmological orientation. The ingredients have direct precedent in [Thouless, Quantization of particle transport (1983)](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.27.6083) and [Qi, Wu and Zhang, topological quantization (2006)](https://arxiv.org/abs/cond-mat/0505308). We extend the actual volume operator of [reciprocal_volume_witness_20270101](../reciprocal_volume_witness_20270101/volumecode.md) and the conditional Weyl sign reversal of [orientation_index_20261231](../orientation_index_20261231/README.md). The new result is a coherent, compact gauge-pointer experiment: **two opposite oriented cycles transfer the protected sign into two different electric winding sectors, with a sharp binary/ternary distinguishability difference.** This distinguishes a chiral response from actual irreversible orientation selection.

## 1. Exact interaction and occupied-band topology

The four-spin singlet volume charge `B=V/(8√3)` has eigenvalues ±1 on the protected code, and B=(i/√3)(C_123-C_123†) there. An actual 32-dimensional conditional single-particle Hamiltonian built using B is exactly block diagonal into two orientations, with matrix and leakage residual below 4e-16.

On a ring of L two-orbital unit cells, take one filled fermion band, momentum k_j=(2πj+φ)/L, where φ is the compact link holonomy. For sign s=±1 and cycle parameter θ use the Rice–Mele-type Bloch Hamiltonian

    H_s(k,θ) = (t1+t2 cos k)σ_x + t2 sin k σ_y + s sin θ σ_z,
    t1 = 1+cos θ, t2 = 1-cos θ.

Implement sign by B⊗σ_z on the code. The matter hopping is nearest-neighbor; a single orientation register directly controls every staggered matter mass, so that control is a supplied collective coupling, not a derived local sign-alignment mechanism. At θ=0 (and 2π), H_s=2σ_x for every k and φ, making the exact ground state a product of intra-cell dimers independently of the flux and orientation. This avoids a hidden initial matter/flux entanglement.

The squared one-body energy is

    D = t1²+t2²+2t1t2 cos k+sin²θ ≥ 4 cos² θ+sin² θ ≥ 1.

So the path stays uniformly gapped at all k for both signs. The map d/|d| from (k,θ) to S² has one regular north-pole preimage: for s=+ it is (k,θ)=(π,π/2). The determinant ∂(d_x,d_y)/∂(k,θ) there is -2; for s=- the preimage (π,3π/2) has determinant +2. Thus the lower band adiabatic holonomy has winding C=±1 with opposite sign for the two branches (the Berry convention in this replay gives C=-1 for the positive volume sign). The common dynamical phases are identical pointwise because D is independent of s; the two paths are precisely reversed parameter cycles, H_-(k,θ)=H_+(k,2π−θ).

## 2. From chiral transport to a quantum electric-flux readout

Let W(k)=exp(iγ(k)) be the positive-orientation lower-band Berry holonomy for one closed θ cycle. We use the ordered overlaps <u_(θ+dθ)|u_θ>/|...|. The opposite orientation has W(k)*. Its filled-band holonomy at fixed flux is the product

    W_L(φ)=∏_(j=0)^(L−1) W((2πj+φ)/L).

The finite-dimensional calculation treats each k in the same Fourier basis before and after the cycle; both signs return to the same dimer matter state in the adiabatic limit. Gauge-equivalent shifts φ→φ+2π permute the occupied momenta, leaving the Berry holonomy periodic.

Put flux into a q-dimensional coherent phase register, φ_r=2πr/q, with initial flat amplitude q^-1/2. There is **no electric kinetic term during the supplied pump**; the flux remains a static quantum label but can be Fourier read in the conjugate electric winding basis afterwards. A common flux-dependent dynamical phase multiplies both branches and can be ignored in their overlap, or calibrated and undone before a winding readout. Conditional endpoint states, after removal of that common phase, are

    |φ_s> = q^-1/2 ∑_r W_L(φ_r)^s |r>,           s=±1.

For arbitrary initial sign superposition, the code survives spatially but its reduced off-diagonal orientation element is multiplied by

    η_q = <φ_-|φ_+> = (1/q)∑_r W_L(φ_r)^2.

The environment's sign distinguishability (trace distance) is √(1−|η_q|²). This is a unitary recording interaction. If flux is fixed classically (q=1), |η|=1, so an adiabatic chiral pump alone need not decohere the sign.

**Exact binary blindness at every L.** The Hamiltonian satisfies H_s(-k,θ)=H_s(k,θ)*, hence W(-k)=W(k)*. For φ=0 or π the discrete shifted momentum set is invariant under k↦−k; every pair cancels and self-invariant momenta have real W. Thus W_L(0),W_L(π)∈{+1,−1}, and W_L²=1 for both values. A coherent binary flux q=2 is exactly sign-blind at any ring size in the adiabatic model. This cannot be repaired simply by making the matter larger.

## 3. Quantized orientation read and an explicit finite-size bound

Since W has winding C, lift its phase as γ(k)=Ck+g(k), with g periodic. Summing along the discrete shifted momenta gives

    W_L(φ) = exp(i[Cφ+Cπ(L−1)+L g_0+
                     L∑_(m≠0) g_(mL)e^(imφ)]).

Only Fourier harmonics at multiples of L survive. We need more than a formal smoothness argument: for this exact gapped pump, the phase derivative γ'(k) is the integral of lower-band Berry curvature along θ. Its analytic extension exists in the strip |Im k|≤1/4. Indeed

    Dmin = 1−2(e^(1/4)−1) > .4319

because t1 t2≤1 and |cos(k+iy)−cos k|≤e^|y|−1. The complex squared gap stays in the right half-plane, so D^(3/2) on the continuous principal branch is analytic without zeros. The curvature formula F=d·(∂_k d×∂_θ d)/(2 D^(3/2)) and elementary complex norm bounds give |F|<95.706; hence |γ'|<601.333 on this strip. For m≠0, shift the Fourier contour to obtain |g_m|≤M exp(−|m|/4)/|m| with M=2π·95.706 (rounding upward).

Normalizing by W_L(0), the uniform phase-translation error is therefore bounded by

    ε_L = 4 M [−log(1−exp(−L/4))],
    |W_L(φ)/W_L(0)−exp(i Cφ)| ≤ ε_L.

For L=64 this conservative explicit bound is 2.71e−4; for 128 it is 3.05e−11. The actual convergence is substantially faster. For q≥3, the two shifted electric basis states +C and -C are distinct, and the uniform phase sum of exp(2iCφ_r) vanishes exactly. Consequently |η_q|≤2ε_L, and the target winding readout probability after removal of the common dynamical phase is at least 1−ε_L². **A ternary flux is the minimum cyclic register capable of recording these opposite unit topological pumps unambiguously in the large-ring limit.**

Numerical Berry overlaps use 2048 θ steps, 180 discrete flux samples (including each q=1,2,3,5,9), eleven ring volumes, and an independent 361-point single-band winding test. The conjugate loop and binary blindness are checked. Representative translation errors and resulting adiabatic coherence magnitude:

| L | translation error max | q=2 | q=3 | q=5 |
|---:|---:|---:|---:|---:|
|2|.33439945|1|.34320115|.04733264|
|4|.04838831|1|.04897366|.00071038|
|8|.00102270|1|.00102300|2.93e−7|
|12|2.17e−5|1|2.17e−5|1.31e−10|
|16|4.61e−7|1|4.61e−7|2.69e−14|
|24|2.09e−10|1|2.09e−10|numerical floor|

The exact large-L statement follows the analytic argument, not these finite-grid values.

## 4. Finite-time unitary evolution and actual flux witness

The finite-time replay uses the exact Pauli matrix exponential at each midpoint of a piecewise-constant time discretization of θ(t)=2πt/T. Each occupied k evolves as a two-component state. This is an actual finite-band unitary calculation, not merely substituting Berry phases into a detector model. The independent half-step calculation checks numerical time-discretization error in the strongest L=16 ternary example.

The unconditional orientation coherence is computed as the flux-weighted mean of the products of final single-particle overlaps across all filled momenta. It includes all matter excitations; no return event is postselected. The complete reduced q×q flux states are also directly constructed via all pairwise matter inner products, separately for each sign. This measures how much sign information is present in the flux alone, not just in the total matter/environment.

A useful cross-check separates the matter error from the topological recording. Let a_r,b_r be the products of overlap amplitudes with the original dimer matter state for the two orientations. Let F_±=mean |a_r|², mean |b_r|², respectively. Define the return contribution η_0=mean b_r* a_r. By orthogonal decomposition and Cauchy–Schwarz,

    |η−η_0| ≤ √((1−F_+)(1−F_-)).

The pure normalized flux return vectors have trace distance D_0=√(1−|η_0|²/(F_+F_-)). The unconditional flux trace distance is at least

    D_flux ≥ max(0, D_0−√(1−F_+)−√(1−F_-)),

by monotonicity and triangle inequality comparing full environment pure states to their normalized projected counterparts. The verifier checks these bounds independently of the direct numerical trace-distance calculation.

At T=240 (9600 time steps) and L=4, one fixed flux has orientation coherence .999981 and binary flux .999959. Ternary flux at L=4 reduces it to .048961, and L=16 to 2.74e−5 while returning the original matter state with probability .999909. The actual reduced flux-only trace distance is .999959292 at L=16, with an independently checked lower bound .980972; the half-step replay gives .999959241 and coherence 2.74804e-5. By contrast the L=4 binary flux-only trace distance is only 5.72e-7. These controls isolate the topological flux record from ordinary excitations. See JSON for all 24 actual evolutions, exact flux-only readout, return probability and error controls.

## 5. Scope and interpretation

The ordered exchanges defining the geometric orientation B are not a free thermodynamic arrow. This construction takes the existing protected volume charge as the control of a conventional conditional matter cycle, and the externally specified parameter loop is the source of pump direction. It shows an exact dynamical route whereby orientation information can become a quantized gauge record. A strictly closed unitary produces entanglement, not irreversible entropy generation; disregarding or losing the coherent flux pointer induces decoherence. Reversing the complete cycle erases the topological label if the flux and reference survive. The binary alias demonstrates why recording architecture matters even when both matter pumps are perfectly chiral. A 3+1-dimensional, autonomous, anomaly-consistent gauge and clock dynamics would require further derivation.

Replay: `OPENBLAS_NUM_THREADS=1 python orientedmatter.py > orientedmatter.json`. Uses only NumPy.
