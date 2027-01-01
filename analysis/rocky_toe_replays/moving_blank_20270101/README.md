# Moving the blank

This follows [the six-clock construction](../clock_alternatives_20270101/duality.md) and the parallel Pass 13199 reservation. It is a finite mathematical model. The exact consequences below depend on distinct input choices.

* [Parity-induced mass, a unit second Chern charge, wall and line transport](matter.md)
* [A QQQL nonvanishing proof on an aligned branch](proton.md)
* Reproduce from this directory with python -B verify.py and NumPy, SciPy and SymPy. The scripts use adjacent replay files in the checkout. In line.json velocities are local two-tick currents per tick. In memory.json history columns are tick, port entropy in bits, initial state return probability, and count of occupied permutation records.

## What follows from moving a clock?

The previous calculation gave five real orthogonal complex structures J_i on six clock components. Choose the least-change orthogonal intertwiner from i to j. Project the identity onto matrices obeying U J_i=J_j U to get B=(I−J_j J_i)/2. The orthogonal polar part of B is the unique Frobenius-nearest solution, because the complementary component is orthogonal to every intertwiner and B is nonsingular. In all twenty directions BᵀB has eigenvalues 1,1,1/16,1/16,1/16,1/16. loop.py computes U exactly by spectral interpolation.

For a geometric check work in the sum-zero subspace W of five slots. Let n_i be the normalized centered i-th slot, so n_i·n_j=−1/4. Let R_i reflect the n_i direction and P_ij exchange slots. The four-dimensional rotation L=P_ij R_i sends n_i to −n_j and fixes the orthogonal complement of their plane. Its cosine in that plane is 1/4. Since J_i is Euclidean area duality times the induced reflection, −J_j J_i is the area action of R_j R_i=L². The area action of L has all eigenvalues with positive real part, hence is exactly the polar transporter above. Its negative in four dimensions gives the same action on areas and sends n_i to +n_j. The area data alone do not orient time.

### The holonomy is a puzzle group

On tangent vectors the directed lift −L is simply −P_ij. Go around 0,i,j,0. The induced action on the four nonblank slots is a transposition (i,j) with an overall minus on the three contrasts. All six such loops generate the determinant-twisted standard action of S4, the 24 proper cube rotations. A quadrilateral gives order three and a pentagon order four. This is the permutation rule for sliding tiles through one blank, recovered here from nearest duality transport. Compare [Wilson's graph puzzle result](https://www.sciencedirect.com/science/article/pii/0095895674900987).

The three real tangent directions carry the two equivalent triplets from the last pass. Lifting the triangle rotations to spinors gives a projective sign. The axes for disjoint transpositions are orthogonal. Their half-turn lifts anticommute, so interchanging the order changes a coherent spinor by −1 although classical rotations commute. speed.py verifies this with the actual exchange Clifford matrices. Including both signs gives the binary octahedral double cover. Spinor amplitudes and an interference reference are additional choices.

The six-component link adjacency on the five slots has characteristic polynomial x^10 (x−2)^12 (x+3)^8. The covariant graph Laplacian 4I−adjacency has no parallel zero mode. These are finite transport eigenvalues, not particle masses.

A control uses shortest rotations of the **directed** normals instead of closest complex structures. Its triangle rotation has cosine −23/27. It has infinite order since a root of unity would give an algebraic integer 2 cos θ, impossible here. Two such loops have different axes. Their powers generate circles about both axes in the closure, hence a dense subgroup of SO(3). Finite versus continuous holonomy depends on what is transported. Neither test derives a gravitational action.

## The old factor of fifteen

The frozen transfer assignment e_i−e_blank had null speed squared 5 in count coordinates. The equal-weight walk has squared speed 1/3. Two checks show why counting the fifteen edges cannot calibrate this.

1. With a moving blank, summing literal transfers telescopes to final slot minus initial slot. This bounded displacement cannot be the same observable as accumulated tile contrasts.
2. Develop each transfer into an initial time-oriented frame using the directed lift −L. The time component adds, while the spatial components acquire an alternating sign on transported tile identities. Even in the uniform parity sector the two-step symbol changes from S C S C to S† C S C. The linear generators now use (D−C D C)/2 instead of the plus sign. Along an axis the two positive slopes are both sqrt(2/3). Along a body diagonal the magnitudes include zero and 2/sqrt(3). This alternative is anisotropic. It does not repair the common cone.

There is a different common-speed result. For additive tile counters the two-step current bound and the localized modes in matter.md give the same speed without retuning their localization lengths. This is internal to the walk. Identifying its cone with the independent clock duality still requires a constitutive calibration or different dynamics.

## A closed record and a clock without an arrow

Keep positions of the blank and four named tiles as the permutation. Each tick scatters the four ports, then swaps the blank with the selected tile. In memory.py no external pointer or counter is present. The 480-dimensional step is exactly invertible. Starting from one basis state, port entropy initially increases to log2(3), reaches 1.975 bits by tick two, then falls. At tick 72 the full initial-state return probability is 0.86686 and port entropy is 0.5475 bits. Applying the inverse after 400 ticks restores the state numerically.

For V the real unitary (overall i removed), K=3(V+Vᵀ)² has eigenvalues 0,4,6,9,10,12 with multiplicities 112,96,80,64,48,80. An integer polynomial and traces of interpolation projectors certify this. At eigenvalue 10 one has cos(2θ)=2/3, proving an infinite-order clock phase. Thus a finite reversible register can have exact parity and endlessly varying phase, yet no monotone accessible entropy. There is no unbounded perfectly distinguishable tick register. The real homogeneous step also supplies no intrinsic complex CP bias. Compare [chiral quantum walks](https://arxiv.org/abs/1405.6209).

The full memory sector has extra velocities. memory.py computes the contrast perturbation compressed to the 56-dimensional −i eigenspace of V. The spectra differ between axes and diagonals. The simple matter analysis uses the explicitly stated parity quotient. Resolving that sector dynamically from a localized record, deriving the profile, removing mirror modes and finding irreversible orientation selection are open.
