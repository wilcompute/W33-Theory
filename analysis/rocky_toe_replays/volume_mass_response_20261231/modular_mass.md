# Operational mass and all stress components from quantum memory distinguishability

The project previously reconstructed spherical mass from a supplied classical sigma-model profile, and recovered flux from modular commutators in Gaussian comparators. Here we ask whether a *quantum-state record*, not a supplied radial matter-energy table, determines the source for gravity. There is a direct affirmative conditional construction in a supplied Lorentzian vacuum algebra. It does not derive the relativistic vacuum, gravitational coupling or Einstein dynamics from the W33 incidence system.

## 1. Wedge-memory spectroscopy

Work in Minkowski spacetime in units c=ℏ=1, with a localized finite-energy coherent excitation of the vacuum of a relativistic free scalar (in 1+1 massless examples use the derivative/current algebra and zero-mode-free displacement). Use the canonical conserved tensor T with vacuum expectation subtracted. Let u be any future unit timelike vector and Σ_u an oriented spacelike hyperplane with normal u; let n be a unit spatial vector within Σ_u. The right Rindler wedge whose edge on Σ_u is n·x=a has vacuum modular energy generator 2π times its boost. The rigorous coherent-state wedge relative entropy identity (Longo; Casini, Grillo and Pontello) is

    R(u,n,a)=S(ρ_W || σ_W)
            =2π ∫_(Σ_u) (n·x−a)_+ T_uu(x) d^(d−1)x.

For coherent excitations this is a statement about relative entropy in local algebras, not subtraction of divergent absolute continuum entropies. The canonical stress tensor normalization in this wedge formula is important; an arbitrary improvement term can change its boundary expression. For general regulated states use the modular-energy difference ΔK=relative entropy + regional entropy change, not relative entropy alone.

Differentiating in the cut coordinate twice gives an exact Radon slice of the local energy density:

    -R'(a)/(2π)=∫_(n·x>a) T_uu(x) dx,
    R''(a)/(2π)=∫_(n·x=a) T_uu(x) dA.

When T_uu is integrable and localized, the first formula at a→−∞ yields total observer energy E(u). The second formula, by the Fourier-slice theorem, reconstructs T_uu(x) on the whole supplied hyperplane from all cuts and directions: Fourier transforming a yields the d−1 dimensional Fourier transform evaluated along ξ n. One must know the orientation and calibration of cuts. This is tomographic reconstruction, not an assertion that finitely many scalar records recover an arbitrary continuous field, nor a measurement of a physical modular apparatus.

## 2. Invariant mass from entropy slopes

For a conserved stress tensor with sufficient decay, the integral of T_uu over Σ_u is E(u)=−u·P, where P is the total four-momentum independent of choice of hyperplane. Thus in 3+1 dimensions a laboratory wedge family plus three independent calibrated boost directions suffice to recover all four P components. In ordinary units the invariant rest energy obeys

    m² c⁴ = E² − c²||P||².

The statement is about special-relativistic invariant mass of the state, not its active ADM mass after self-gravitation; in a weak test-field limit supplying universal coupling equates the source energy with this stress. The vacuum energy zero remains a choice of reference, and the absolute energy-length scale requires the calibrated coordinate and ℏ. Neither Newton's constant nor a dimensionless cosmological coupling follows.

An explicit one-dimensional control uses two coherent classical scalar wave packets φ=F(t−x)+G(t+x), with F and G localized smooth Gaussian profiles (derivatives integrate to zero). Then E=∫(F')²+∫(G')² and P=∫(F')²−∫(G')². In a frame of rapidity η the wedge slope gives E_η=e^(−η) E_R+e^η E_L. Consequently two opposite propagating packets can have positive invariant mass even if their individual directional packets have zero invariant mass. One right-moving packet and two equally energetic counterpropagating packets with the same total E differ in their rest mass. Wedge entropy slopes with boost orientations recover this difference without inventing a table of masses. These are coherent-field stress integrals, not single-photon particle-count claims. The canonical tensor is essential for local reconstruction; total P is unchanged by improvements with vanishing boundary terms.

## 3. All ten stress components from calibrated quantum comparisons

At an event p, use hyperplanes through p with the following ten future unit normals in a fixed Minkowski frame: u=(1,0), u_i^±=γ(1,±v e_i) for i=1,2,3, and u_ij=γ(1,v(e_i+e_j)/sqrt2) for i<j. Here γ=(1-v²)^−1/2. Reconstruct T_uu(p) on each hyperplane by the preceding wedge scan. Write E_0=T00, E_i^±=T(u_i^±,u_i^±), E_ij=T(u_ij,u_ij). Then

    T0i = (E_i^+−E_i^-)/(4 γ² v),
    Tii = [(E_i^++E_i^-)/(2 γ²)−E_0]/v²,
    Tij = [E_ij/γ²−E_0−sqrt2 v(T0i+T0j)−v²(Tii+Tjj)/2]/v².

No isotropy or equation of state is assumed. This gives the ten symmetric tensor components from scalar entropy-based observables whose geometry and relative orientation are known. For changing time slices the local value on each is recovered at the *same event*, not assumed static. Spatial curvature/causal interval geometry is an input here; changing the supplied modular Hamiltonian or velocity normalization changes the inferred physical stress. The numerical linear condition number of the ten normalized rows is ~12.16 at v=.8. Small v amplifies spatial stress inference as v^-2.

This is useful in combination with the prior gravity results: if the exchange theory derives the geometric vacuum modular law for the actual causal algebra plus the canonical metric dynamics, the source tensor is operationally fixed by state distinguishability, with no independent input mass list. It demonstrates where additional physics is necessary: a Lorentzian vacuum modular relation, calibration of the quantum field kinetic scale, and a universal coupling to curvature. The logic is not reversed: reproducing the conditional wedge relation is not proof of microscopic gravity. Jacobson's entanglement-equilibrium argument also needs additional geometric entropy hypotheses; absolute entanglement entropy or the number of available memory qudits cannot replace the regional relative-energy data.

## Reproducibility and primary literature

modular_mass.py evaluates 20 derivative tests for actual classical chiral coherent pulses under the established wedge identity, four invariant-mass controls (including equal total energy but different net momentum), 200 random local symmetric tensor algebra reconstructions and 40 analytic anisotropic Gaussian Radon/Fourier tests. The latter are mathematical tomography controls, not a claim arbitrary random stresses are physical. No finite hardware reconstruction, full curved-space inversion or numerical fundamental constant derived. See Casini, Grillo and Pontello, https://doi.org/10.1103/PhysRevD.99.125020 and Longo, https://arxiv.org/abs/1901.02366 for rigorous coherent-state wedge formulas; Jacobson, https://arxiv.org/abs/1505.04753 for the distinct conditional entanglement-equilibrium route to semiclassical gravity. The project's contribution here is the explicit mass/ten-component source reconstruction and its resource/calibration limits, not a claim of novelty for the modular identity itself.
