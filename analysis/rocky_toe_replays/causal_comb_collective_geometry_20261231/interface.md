# Dimerization gives an exact exchange interface, but its physical phase must be retained

The immediately preceding walk.py in causal_process_recoil_20261231 has two alternating angles and coherent dispersion cos Ω=cos a cos b−sin a sin b cos k. Swapping a and b gives the very same bulk spectrum and maximal group speed, yet reverses the mass sign in a suitable chiral-symmetric time frame. Here we test a single interface. Literature on chiral time frames and edge modes: Asbóth and Obuse, https://arxiv.org/abs/1303.1199; Kitagawa et al., https://arxiv.org/abs/1003.1729. These are established split-step phenomena; the target is whether the actual partial-SWAP primitive, without forgetting vacuum-relative phases, implements them.

Let A_j,B_j be the sites of cell j, R_A half-step on (A_j,B_j) with angle a_j/2, R_B on (B_j,A_{j+1}) with angle b_j. In the phase-compensated comparator take exp(i θ σ_x) on each bond. The full symmetric frame V=R_A R_B R_A has exact Γ V Γ=V† for sublattice Γ=+1 on A, −1 on B. At quasiphase zero, an A-only mode satisfies

    ψ_(j+1) = −cot(b_j/2) sin(a_j/2)/cos(a_(j+1)/2) ψ_j.

For constants a,b the ratio is −tan(a/2)/tan(b/2). Put (a,b)=(B,A) on the left and (A,B) on the right, 0<A<B<π/2. Exactly one normalizable A mode exists on the infinite chain, because the left ratio has magnitude greater than one and the right ratio less than one. The B-only recurrence ratio is its reciprocal asymptotically, so no such B mode exists at this wall. At quasiphase π the corresponding magnitudes are tan(a/2)tan(b/2) and its reciprocal, both on the same side of one in both bulks, excluding an infinite π-bound mode. The opposing wall on a finite periodic chain has opposite sublattice and an exponentially small split. At A=.35,B=1.05, decay per cell is .3052529.

The microscopic gate on a polarized all-vacuum state is exp(iθ SWAP). Relative to the vacuum phase, its one-excitation bond matrix is **exp(−iθ) exp(iθ σ_x)**. For uniform layers the prefactor can be removed globally in a fixed excitation sector; at a domain wall it is a position-dependent phase and cannot. Let W be the product of bare vacuum-relative layers in the same symmetric framing, multiplied by common bulk phase exp(i(A+B)). Its A_j diagonal imaginary part is

    Im W_(A_j,A_j) = cos²(a_j/2) cos(b_(j−1)) sin(b_j−b_(j−1)).

At the wall this is nonzero. Chiral symmetry with the same Γ demands real diagonal entries, hence is broken exactly. The uncompensated bare primitive cannot simply be identified with the protected zero-mode construction.

On 16 finite rings (128-cell maximum) the phase-compensated predicted mode residual reaches 1.6e−16, whereas the same mode's bare residual is .59849 at A=.35,B=1.05. The bare gap modes at large size have centered phases −.0904417 and +.5054263, not zero, though localized. At A=.2,B=1.35 the corresponding phases are −.275345 and +1.021856. Bare eigenstates in the bulk gap may survive but are not pinned by this chiral symmetry; no global impossibility theorem for all possible phase choices or defect architectures is claimed. A uniform polarized excitation at original unshifted phase zero remains, since it is symmetric on all bonds. It is distinct from the centered-gap interface state.

Thus a topological domain wall made by swapping exactly the same exchange strengths is mathematically possible with a suitable phase reference, but the bare exchange carries extra physical phase information that matters. No independent physical mass or relativistic chirality derived. Run python interface.py.
