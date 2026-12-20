# Physical tests accompanying the level-12 construction

See [Theta twelve](THETA_TWELVE.md) and [the previous wall calculation](NULL_LIFT.md). Run each script in this directory with Python, NumPy, SciPy and SymPy. Redirect standard output to the corresponding JSON. These tests use separate effective models.

## Do fluctuations generate the earlier selector?

[ruling_fluctuation.py](ruling_fluctuation.py) restricts the chiral quartic to each of the 48 lifted frames T. In the normalization of the force the potential is 3n²−2n−2Σ|z†T_i z|² up to a constant, n=z†z. At z=(v+iT₀v)/√2 the real Jacobian of the complex force has nine zeros, one 4 and six 8s. The reduced determinant is 4·8⁶ in these units, independent of the tested frame. A common Gaussian momentum shift also leaves the determinant identical. This local test omits the collective-coordinate measure, other chirality, gradients between frames and the warped continuum.

For a separate pair model replace the scalar off-diagonal Gaussian coupling in FAMILY_FLUX_TESTS by the matrix of inner products of the three normalized quaternionic generators. The angular stiffness sums λs/(1−λs) over squared singular values s. Average over lift pairs and project onto characters. All seven sampled couplings from 0.01 to 0.9999 favor the doublet. Thus neither check derives the previous variance-shaped mediator. A positive potential selecting one of the four theta sectors is a different mechanism.

## A charged 45 with a mass problem

[charged_partner.py](charged_partner.py) uses the [E8 branching tables](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf). The 3875 restricts to 135 + 1820 + 1920 under the D8 algebra. The 1820 is Λ⁴ of the vector 16. Splitting 16=10+6 gives Λ²10 ⊗ Λ²6 = (45,15) in the mixed part. Thus the larger representation contains a 45 carrying family-root flux. For the first flux_index.json example the conjugate difference of rows gives (−3,1,1), index −3. The charges of a row-1 matter state, a conjugate neutral row-4 state and this partner sum to zero. The index does not guarantee a light spectrum.

A Fock-basis check of mixed four-gamma matrices gives rank 45 between each of the three charged-label subspaces and the chosen neutral one. The conjugate of the target supplies the barred spinor. The spinor-pair four-form has a nonzero projection on 3875. In root-length-two units the split Casimir on the two four-form copies in Sym²(248) has diagonals (48−2·30)/2 and (48−2·28)/2 from the D8 half spinor and adjoint. The complement generators exchange the two types. The [E8 eigenvalues](https://arxiv.org/abs/2102.08258) here are −12 and 2, fixing the absolute off-diagonal to √48. The 3875 projector has spinor-pair diagonal 4/7. This is a representation weight, not a phenomenological coupling.

For an unbroken unitary affine E8 factor, a primary in this representation has conformal weight 48/(k+30). Weight at most one requires k≥18, but then the Sugawara central charge 248k/(k+30) is at least 93. A conventional perturbative four-dimensional heterotic left internal budget of 22 permits k≤2. This excludes the full representation as such a massless primary. Broken groups and composite partners require separate tests. No light 45 is demonstrated. The fixed-point alternative of [Pass 13022](../../analysis/PASS13022_ROUND.md) is a distinct proposal.

## A finite-energy wave and gravitational initial data

[hopf_packet.py](hopf_packet.py) uses the [Bateman construction](https://arxiv.org/abs/1610.05285). For D=r²−(t−i)² take α=(r²−t²−1+2iz)/D and β=2(x−iy)/D. The complex field ∇α×∇β is null and obeys both vacuum Maxwell equations, checked symbolically. At zero time its energy density is 16/(1+r²)⁴, integral 2π². On the fixed matched wall the conserved slice energy weighted by ∫f dy is about 22.00337 in these units. This uniform transverse profile solves the test Maxwell equation and has zero scalar source. Its proper peak energy density still grows as 1/f, reaching about 442430 at y=3. Finite integrated energy does not regularize the tail.

[york_packet.py](york_packet.py) separately uses the time-zero data in the four-dimensional conformal constraints, with G=0.001, maximal slicing, conformally flat metric ψ⁴δ, rescaled contravariant fields ψ⁻⁶(E,B) and no freely specified transverse traceless curvature. This preserves initial nullness and the divergence constraints. The flat conformal momentum source is j=E×B. Solve div LW=8πG j with the free-space vector kernel −G(7δ+nn)/(4r), then solve

    ψ = 1 + (1/r) * [Gρ ψ⁻³/2 + |LW|² ψ⁻⁷/(32π)].

The star is spatial convolution. The seven-power term retains nonlinear feedback. The linear center coefficient is 16π/3 per G. Numerical integrals use a finite source box, cell-averaged self kernel and zero exterior source. The mass column approximates the asymptotic monopole from the truncated source.

| half box | spacing | center ψ | mass | relative momentum residual in r<2 |
|---:|---:|---:|---:|---:|
| 4 | 0.400 | 1.015928 | 19.3801 | 0.426 |
| 4 | 0.250 | 1.016096 | 19.4036 | 0.225 |
| 4 | 0.167 | 1.016200 | 19.4148 | 0.115 |
| 5 | 0.167 | 1.016201 | 19.4315 | 0.115 |

The fixed point converged within 5×10⁻¹⁴ on these discrete grids. The momentum residual is far larger. This is preliminary initial data. Generic Einstein–Maxwell evolution need not preserve nullness. We have no complete gravitating five-dimensional packet or interacting bulk regulator.

## Helicity transfer under a trial coupling

[mixed_helicity.py](mixed_helicity.py) evolves a homogeneous SU(2) coordinate r with Chern–Simons function N=3r²−2r³, and both helicities of a neutral hypercharge and weak pair (Y,W) at k=1. The trial interaction is proportional to c N′ times hypercharge helicity. It includes the reciprocal force on r. The scale factor is 1+0.1η, the massive direction is (−sin θ,cos θ) with sin²θ=0.23 and a smoothed transition. Conductivity turns on at η=2. The energy check includes Ohmic losses and prescribed mass work. The proxy evolves with derivative of cos²θ h_W−sin²θ h_Y plus a washout term. Its normalization and the coupling are hypotheses. See [axion inflation and helicity](https://arxiv.org/abs/1905.13318) for the separate physical problem.

All 24 trials used balanced seeds. Zero coupling produced zero net helicity. Reversing the initial roll reversed photon helicity. At c=12, transition time 5 and positive roll, raising final conductivity from 1 to 10 changed final helicity from −1.98×10⁻⁶ to −5.33×10⁻⁷. Equal populations of the two rolls cancel. This truncation lacks a preferred sign, a derived gauge-invariant portal, a calibrated baryon yield, a continuum of momenta and a self-consistent expansion history. It cannot establish primordial light or matter production.
