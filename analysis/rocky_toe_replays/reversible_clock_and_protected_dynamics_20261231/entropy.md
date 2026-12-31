# Flat geometry, nontrivial entanglement: a local thermodynamic discriminator

Prior targeted repository searches ("Gaussian slab entanglement torus
shear", "fixed area vacuum entropy", "Gaussian relative entropy toroidal
refinement", "shape entanglement flat metric torus", "mutual information
curvature area law") locate the earlier gauge-orbit entropy, physical
vacuum discriminators, native scalar refinement, force-response and
entanglement-equilibrium work. This packet extends the actual fixed-volume
Csaszar×circle spatial comparator with reduced Gaussian states of
spatial slabs. The relevant standard principle is Jacobson,
[Entanglement equilibrium and the Einstein equation](https://arxiv.org/abs/1505.04753).
That construction concerns small geodesic balls with simultaneous
geometry and matter variations near a maximally symmetric vacuum.
Our extended winding slabs, supplied discrete regulator and global
shape deformation do NOT meet those assumptions. This is a
falsifier of a naive global area/entropy identification, not a
counterexample to the conditional local Einstein argument.

## 1. Exactly unchanged physical area, volume and curvature

The native seed has 21 vertices and 126 tetrahedra, metric
G=[[1,-1/2,0],[-1/2,1,0],[0,0,1]], period three in the z direction,
and volume V=21 sqrt(3)/2. Use the previous uniform stellar
refinements to 147 and 651 vertices. Physical vertex z coordinates
are tracked through actual barycentric birth (modulo the period).
The supplied mass-.7 scalar Hamiltonian is
1/2 (p^T M^-1 p + q^T K q), with consistent finite-element M
and mass-added stiffness K. Here the local canonical coordinates
are **nodal** coordinates, not the nonlocal mass-whitened basis
(whitening is only used for diagonalization).

For a coordinate strain s, vary the inverse positive metric
G^-1/2 exp[-s diag(1,-1,0)/sqrt(2)] G^-1/2.
The two-dimensional determinant in the xy plane is fixed,
gzz=1, and the metric is spatially constant, hence intrinsically
flat for all s. Both planar cut areas and total physical volume
remain exactly fixed. Choose A,B to be separated winding slabs of
width 0.5 with centers z=0 and 1; nodal regions include only
points strictly in the slabs. Their individual continuum volumes
V/6 and total boundary areas 2V/3 are invariant; a wider 0.6
slab variant is also tested, allowing more refined nodes.
Actual region sizes for the narrow cut are 7,7,35, wider 7,35,63
on the three levels. The cuts on the narrow slab are aligned
with some refined vertices and the open-slab convention excludes
those boundary vertices. This is precisely specified finite
factorization; it is not assumed to equal continuum algebraic
entanglement.

With M=LL^T, whitened stiffness L^-1 K L^-T = U diag(w²) U^T,
the nodal vacuum position and momentum covariance matrices are

    X = L^-T U diag(1/(2w)) U^T L^-1,
    Y = L U diag(w/2) U^T L^T.

Their product equals I/4 in the pure vacuum. Reduced covariance
is the principal nodal submatrix, and the symplectic eigenvalues
are sqrt eig(X_A^(1/2) Y_A X_A^(1/2)). Its entropy is the
standard sum of thermal oscillator entropies.

21 strain/mesh controls compare s=-.6,-.3,-.1,0,.1,.3,.6.
All have unchanged area and volume. For the seed, entropy A
increases from .2298968 at zero strain to .2396331 at s=.6.
For 147 nodes .6597872 becomes .6813345; for 651 nodes
2.0686503 becomes 2.0891718. Separated slab mutual information
on the 651-node mesh changes from .1629138 to .1669127.
The alternate wide slab gives .3450923 to .3516647.
Thus the difference persists when one uses separated-region
correlations and a different explicit cut, not only a single
region's cutoff-sensitive area entropy. It can come from global
shape, the primitive discretization or both. No continuum
convergence or cutoff-independent numerical estimate is claimed.

## 2. Faithful reduced modular state tests

For narrow region A the baseline reduced symplectic eigenvalues
are all strictly above 1/2. Write R=sqrt(X), R Y R=O diag(nu²) O^T.
The reduced Gaussian modular Hamiltonian, up to normalization,
is (q^T hq q + p^T hp p)/2 with matrices

    hq=R^-1 O diag(nu epsilon) O^T R^-1,
    hp=R O diag(epsilon/nu) O^T R,
    epsilon=log[(nu+1/2)/(nu-1/2)].

The exact finite-Gaussian relative entropy from a strained state
to baseline is delta K−delta S with delta K=1/2 tr(hq delta X +
hp delta Y). All 21 controls nonnegative and zero at strain zero.
At s=.6 the results are .05621050, .03862646, .02706932 nats.
The local operational states change at identical area and curvature.
Some wider-cut modes are pure at stored precision; we do NOT
fit a finite modular inverse to those modes and only report their
entropies. This avoids confusing a divergent modular energy with
a finite one.

## 3. Equal physical energy, unequal modular response, no entropy change

Coherently displace the global field by a nodal phase-space
vector supported entirely in A. This is a local displacement
unitary, preserving the reduced spectrum and all entropies of
every nodal subsystem. It changes total physical energy above
vacuum by 1/2 (d_q^T K_A d_q + d_p^T (M^-1)_A d_p).
The relative entropy to the undisplaced A vacuum is exactly
the modular energy 1/2(d_q^T hq d_q+d_p^T hp d_p), since
entropy does not change. The extremal ratios are the generalized
eigenvalues of (hq,K_A) and (hp,(M^-1)_A). This is equivalent
to testing all real displacements, not just a selected vector.

For 651 nodes the q-direction values range from .0368752 to
.2238791 and p-direction from .1676019 to .3771765; for the
seed q range is 1.12259 to 1.69746 and p 1.10295 to 2.02805.
Choose the generalized eigenvector normalized to unit physical
quadratic form: the physical energy is exactly 1/2 in both
modes, unlike the modular energies, whose ratio can exceed
six in the 651-node q subspace. Twelve extremal coherent
comparators evaluate both energies. A single scalar universal
temperature cannot equate modular and physical energy on this
supplied spatial slab. In a local Rindler construction the
modular generator is instead a geometrically weighted stress
integral; no contradiction is asserted.

Together these controls show why an identification of physical
curvature with a scalar entropy, or of local force with raw
entropy loss, is insufficient. The physically relevant algebra,
spatial region, modular generator and energy definition must
be derived jointly. Retaining a local clock or correction
syndrome is not equivalent to specifying these quantities.
No gravitational coupling, renormalized area coefficient or
observational prediction has been derived.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python entropy.py.
