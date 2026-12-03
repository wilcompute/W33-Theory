# Pass 12782 round (Claude track): a breakthroughs map for the ternary programme

Baseline d37d8264a plus the other track's 12-03 commits. Their latest work: fixed-dimension quantum ice reaches soft transverse weight at the RK point but no linear photon pole; a no-go for regular 2-to-2 scattering at fixed soft charge; curved Regge refinement that is not shape-regular; positive-memory compression. This pass asks what the two tracks' obstructions jointly require, and checks three structural facts (`explore_pass12782_breakthroughs.py`).

## 1. Light: Z3 cannot make a photon; spin-1 (qutrit) quantum links can
- **Literature.** Four-dimensional Z_N lattice gauge theory has one first-order transition for N <= 4 and a massless-photon Coulomb phase only for N >= 5 (Phys. Rev. D 20, 1915 (1979); the 2024 explanation via monopole suppression and a duality to U(1), arXiv:2401.04800). The emergent Z3 of the vertex codes, however deconfined, is a topological (toric-code) phase, never light.
- **Ternary routes to light.** Links carrying two qutrits give Z9 (N = 9 >= 5). Alternatively, qutrit links act as **spin-1 U(1) quantum links**, e in {-1, 0, +1} with an integer Gauss law; the (3+1)D U(1) quantum link model is expected to have a Coulomb phase for sufficiently large spin, perhaps even spin 1/2 (hep-lat/9609042, arXiv:1303.6858, arXiv:2201.07171).
- **Our matter fits exactly.** The code's emergent charge c = 2(T3_L + T3_R) mod 3 lifts to the integer charge X = T3_L + T3_R with **2X = +-1 on all 15 sites**, the charges a spin-1 link can carry. A photon from such links would couple to X = Q_em - (B-L)/2.
- **For the other track's quantum ice.** At the Rokhsar-Kivelson point the U(1) liquid is Gaussian QED with a softened photon (cond-mat/0305401). Their measured mean frequency proportional to (2 sin(q/2))^2 is the expected RK behaviour; a linear photon needs the Coulomb phase on the far side of the RK point, where the U(1) liquid has finite but unquantified extent.

## 2. The 16th field is forced: U(1)_X is anomaly-free iff nu^c is present
Exact anomaly sums of U(1)_X over one SM generation, left-handed basis:

| anomaly | without nu^c | with nu^c |
|---|---|---|
| X^3 | 1/8 | **0** |
| X - grav^2 | 1/2 | **0** |
| SU(3)^2 X | 0 | 0 |
| X^2 Y | 0 | 0 |
| X Y^2 | 0 | 0 |

The code has 15 sites (no nu^c) but already needed N dressing to balance its logical charge (Pass 12779: every weight-3 holomorphic operator carries N). Its own emergent U(1) is consistent only with the 16th field: the SO(10) spinor is completed by anomaly cancellation of the code's gauge charge.

## 3. Why three colours (and three generations)
**Colour filtering lemma.** A colour holonomy of order 3 cancels the coloured hopping partners exactly iff it has trace zero on the fundamental and on Lambda^2 (Q and QQ-type partners). For SU(N) with det = 1 this is possible **iff 3 | N**. Checked exhaustively for N = 2..9: possible only for SU(3), SU(6), SU(9). The minimal choice is **N_c = 3**.

Together with the baryon-triality anomaly (Z3-SU(2)^2 cancels only for N_gen = 0 mod 3, Pass 12778), the framework's Z3 arithmetic selects **three colours and three generations** as its minimal consistent choice. This is a consistency selection inside the framework, not a derivation of the Standard Model.

## 4. A coherent left-right picture
Electromagnetism is Q = X + (B-L)/2. If the emergent photon couples to X, the physical photon needs a gauged B-L to mix in, which is the left-right symmetric pattern (SU(2)_L x SU(2)_R x U(1)_{B-L}), already signalled by:
- the code's checks being twisted along SU(2)_L x SU(2)_R;
- the charged-scalar (off-diagonal bidoublet) theorem;
- nu^c being forced (section 2).

The B-L breaking scale is the nu^c VEV, which the N-dressed RPV / seesaw coincidence placed at (3-6)e14 GeV (Pass 12780). **Conjecture:** the ternary programme's minimal completion is left-right symmetric, with v_R ~ 4e14 GeV, an emergent U(1)_X photon from qutrit quantum links, and B-L gauged.

## 5. Flavour: code-level minimal flavour violation
In the three-generation code every code-allowed contact operator (four-fermion and RPV) is generation-diagonal (Pass 12781). Flavour violation can then enter only through gauge and Higgs/Yukawa couplings, which are outside the code-allowed contact set. That is the structure of minimal flavour violation, obtained here as a selection rule rather than imposed. **Prediction:** no new-physics flavour-changing contact operators from this sector.

## 6. What a TOE still needs here (both tracks)
1. **Light:** build and test a spin-1 (qutrit) U(1) quantum link model in 3+1D with vertex-code matter of charge +-1, and measure the photon (linear pole, two polarisations). The other track's quantum-ice machinery is the natural starting point at spin 1, off the RK point.
2. **Non-abelian gauge fields:** SU(3) x SU(2) need non-abelian quantum links (qudit link algebras); colour filtering suggests the colour holonomy is the place to start.
3. **Chiral fermions:** the other track's overlap and Wilson work.
4. **Gravity:** a spin-2 mode that survives interactions. Finite-field stiffness works outside characteristic 3, and Z3 curvature lives on 2D Eulerian or foliated prism geometries; neither yet has dynamics.
5. **The scales:** v_R ~ 4e14 GeV, the quartic zero ~1e10 GeV and M_GUT have to come out of one consistent RG picture.

## References
- Monte Carlo study of 4D Z_N and U(1) lattice gauge theories, Phys. Rev. D 20, 1915 (1979): https://inspirehep.net/literature/141483
- Phases of theories with Z_N 1-form symmetry, arXiv:2401.04800
- Hermele, Fisher, Balents, pyrochlore photons, cond-mat/0305401
- Quantum link models, hep-lat/9609042; Banerjee et al., arXiv:1303.6858; 3+1D U(1) quantum link Coulomb phase, arXiv:2201.07171

> Corrected in Pass 12783: the v_R ~ 4e14 GeV conjecture is withdrawn. Minimal left-right one-loop SO(10) unification gives v_R ~ 6e9-1e10 GeV, coinciding with the SM quartic zero (~2.5e10 GeV), where left-right scalars can stabilise the vacuum.
