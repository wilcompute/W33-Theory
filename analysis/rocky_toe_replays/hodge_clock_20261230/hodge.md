# The Pascal spectrum of native Hodge exchange clocks

## Scope and prior work
The previous record_waves packet derived a coherent scalar walk from a calibrated comparison graph, with extensive invisible graph-cycle modes. Prior `elementary_update_identifiability/algebra/README.md` gives a cubic Maxwell two-shear update, and BT996/BT983 study edgewise Hodge stacks and shape regularity. The earlier native binary torus work found the 3D metric S and two acoustic transverse branches. This packet adds the full all-dimensional acoustic spectrum, exact common-cone normalizations, and a local Hodge clock with all cochain degrees and explicit Gauss/Bianchi constraints. These are mathematical models, not a derivation of the form degrees from a primitive photon or a physical TOE.

Primary context: Arnold–Falk–Winther, [Finite element exterior calculus](https://arxiv.org/abs/0906.4325); Yee's [staggered electromagnetic discretization](https://doi.org/10.1109/TAP.1966.1138693); Kogut–Susskind [Hamiltonian lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395).

## 1. Ordered-partition simplex cells
On the periodic binary Freudenthal triangulation in dimension d, a k-simplex type is an ordered sequence of k nonempty, disjoint subsets of the coordinate directions, leaving unused coordinates allowed. Its vertices are cumulative sums of their indicator vectors. The number of types is k! S(d+1,k+1), with S the Stirling numbers of the second kind: attach the unused coordinates to a distinguished extra label. In d=3 the counts are (1,7,12,6), in d=4 (1,15,50,60,24). This is a different, explicit combinatorial generalization from simply matching Pascal rows to polyhedron counts.

Let B_k(q) be the boundary symbol from k- to (k-1)-simplex amplitudes, with each face deletion assigned the alternating sign and the phase for its origin translation. B_k B_{k+1}=0 exactly. At q=0 the harmonic dimensions equal C(d,k), the torus Betti numbers. At nontrivial character q the complex is acyclic: on the universal cover the translation by a basis vector is chain homotopic to the identity; if its character differs from one, their difference contracts the twisted complex. This proves the absence of additional zero modes, also on finite quotients of the periodic lattice.

## 2. Exact all-dimensional harmonic Gram theorem
For each increasing coordinate subset I of size k define G_k(simplex,I) to be the determinant of the k step vectors restricted to I (G_0=1). These columns are cocycles: the alternating deletion sum of affine simplex determinants vanishes. They are cycles at q=0 as well. For a lower simplex, the cofaces adding a vertex before or after it cancel pairwise after reordering the determinant; inserting a vertex in the middle splits one step into two disjoint steps, and reversing the split cancels the two terms. The columns span the harmonic space by independence and the torus Betti count.

Set H=I_d+ones(d,d), and let H^[k] be its matrix of k-by-k minors, indexed by coordinate subsets. Then

    G_k^T G_k = A_{d,k} H^[k],   A_{d,k}=k!(k+1)^(d-k-1).

Proof: the diagonal of the Gram matrix counts k! assignments of the k selected coordinates to distinct step labels, times (k+1)^(d-k) arbitrary choices on remaining coordinates. Distinct subsets differing in one coordinate give the same-sign or opposite-sign minor and k!(k+1)^(d-k-1) assignments. If they differ in two or more coordinates, permutations of the unmatched labels cancel. The corresponding minors of H are respectively k+1, ±1, zero. The empty minor and top-degree formula also agree.

These are exact integer Gram identities (verified through d=5), independent of any continuum wave fit.

## 3. Acoustic Hodge branches and Pascal multiplicity
Integrate a constant alternating (k-1)-form, multiplied by exp(i q.x), over the oriented simplices, normalized so that at q=0 the simplex integral is G_{k-1}/(k-1)!. Stokes' theorem relates its coboundary to i times q exterior-multiplied into the form. Differentiating at zero and projecting onto the harmonic k-space removes the B_k(0)^* term from the derivative of the simplex integrals. Thus the induced first-order differential in determinant coordinates is 1/k times alternating multiplication by q (the overall sign depends on Fourier convention). Its singular spectrum in the minor metrics is elementary: orthogonalize the metric H, rotate q to one axis, and separate coordinate subsets containing that axis. The nonzero squared singular values are q^T H q, with rank C(d-1,k-1).

Using the Gram ratio gives
    sigma_k(q)^2 = [ (k+1)^(d-k-1) / k^(d-k+1) ] q^T H q + o(|q|²),
    multiplicity C(d-1,k-1).
The scalar graph metric is S_d=2^(d-2)H (the d=1 expression also gives S_1=1); relative to it the ratio is
    r_{d,k}=(k+1)^(d-k-1) / (2^(d-2) k^(d-k+1)).
There are 2^(d-1) positive acoustic branches across degrees, with Pascal multiplicities: d=3 gives 1,2,1; d=4 gives 1,3,3,1; d=5 gives 1,4,6,4,1. Harmonics at exactly zero momentum have multiplicities C(d,k); do not conflate these two Pascal rows.

Positive degree-dependent scalar rescalings B_k -> r_{d,k}^(-1/2) B_k retain the chain complex and give a shared leading cone. This fixes ratios within the supplied unweighted-cochain ansatz if a common cone is imposed. It does not derive their dynamical selection.

Numerical orthogonal kernel calculations in all degrees d=1..5 and three independent test directions verify the exact formula to <3e-16. For d=3 the proof is independently verified by a symbolic all-direction polynomial projector identity A²=(q^T S q/factor)A with trace equal to its predicted multiplicity: factors 1,8,24. For d=4 factors 1,32/3,36,80; d=5 1,128/9,54,128,240.

## 4. Strict local reversible Hodge tick
In 3D put the shared-cone-normalized boundary maps a=B1, b=sqrt(8)B2, c=sqrt(24)B3 into the even/odd block C=[[a,0],[b*,c]]. D=[[0,C],[C*,0]] is Hermitian and D² is exactly block diagonal by degree, using the chain identities. At generic q all 26 components have nonzero frequency (13 positive, 13 negative); at q=0 there are eight topological zero modes. The graph truncated to vertices and edges instead has six extensive zero branches at generic q. This is a completion requiring the supplied higher cells, not projection of arbitrary dark modes of a particular arc walk.

Define the two local shears x'=x+tau C y; y'=y-tau C* x'. The map is reversible, finite-range, and preserves exactly the positive quadratic form with block metric [[I,tau C/2],[tau C*/2,I]], provided tau ||C||<2. Its eigenphases satisfy cos(theta)=1-tau² sigma²/2. This is the same scalar spectral-mapping function as the previous coherent polar lift, with the analogous parameter. In the ordinary Euclidean inner product these shears are not unitary; the metric conjugate is unitary but need not be finite range. For Maxwell E in C1, B in C2 use b alone: E'=E+tau b B, B'=B-tau b* E'. Then a E and c* B are strictly conserved for all initial conditions. In canonical noncompact quantization, orient E as negative canonical momentum, B=b* A, and apply the two commuting-family quadratic electric and magnetic exponentials in succession; this is a genuine local bosonic unitary realizing the same Heisenberg shears. It supplies quadratic interactions and continuous-variable Hilbert spaces, not compact interacting gauge theory.

The E,B constrained subsystem has two acoustic transverse and four optical branches for generic q, plus harmonic E/B sectors at zero q. The scalar and top-degree branches are not additional photons. The test at tau=.05 uses rigorous global norm bounds from incidence row/column counts (max 13.857 <2/tau). 101 Fourier configurations pass chain identities, Hodge blocks, energy, inverse, phase and Gauss/Bianchi checks (<5e-14). Across decreasing momenta .25 to .015625 maximum normalized common-cone error falls from .0094001 to .00003689, while finite-momentum branch mismatch falls from .0078428 to .00003052. Thus one shared leading cone does not imply exact finite-update Lorentz invariance.

The scalar graph also does not fix the transverse cone. Doubling one face-family boundary weight (and compensating inversely on the top boundary) preserves aB2=B2B3=0 and leaves the scalar graph untouched; for q parallel (1,2,3) the two unscaled squared slopes become 14.890625 and 12.5, ratio 1.19125. No single rescaling can remove this polarization splitting. A mechanism must fix the higher-cell metric, not only count edges or calibrate scalar clocks.

Replay: `python hodge.py` and `OPENBLAS_NUM_THREADS=1 python hodge_dimension.py`; NumPy, SciPy and SymPy. The recorded JSON has actual outputs. Symbolic all-direction signs and exact integer identities are distinct from floating checks.
