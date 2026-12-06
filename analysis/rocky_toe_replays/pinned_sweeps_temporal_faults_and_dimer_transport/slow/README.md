# Same-sector Wilson cylinder sweeps with a certified pin

The prior matched-state check found a preparation confound: independently preparing under the weak prior pin changed the preferred global holonomy. Here the two branches are separately prepared as low-energy stationary states of the normal-only and normal-plus-transverse Hamiltonians, using the same strong pin for every plaquette mismatch and the first-layer holonomy. The small dynamical branch dressing changes the initial state slightly, rather than suddenly quenching it.

Parameters: pin M=12, Wilson mass m=−1, normal electric coefficient .2, transverse electric coefficient g=0 or .2, twist −.7→.7. The physical-sector dimensions are 540, 5670 and 61236 at thickness 3, 4 and 5. Charge crossing the central cut is computed both as the final minus initial charge and by integrating the link current independently. Supplies one compact cell, finite Z3 dynamics and an external sweep, not four-dimensional Weyl inflow.

## Analytic pin certificate

Write P for the uniform trivial holonomy and Q=1−P. In each nontrivial holonomy configuration there is necessarily either a first-layer pin violation or a plaquette mismatch. Each changed Wilson on-site block differs in norm by √3, and its second quantization on that site's Fock space still has norm √3 (the one-particle eigenvalues are ±√3, and both the empty and doubly occupied states have eigenvalue zero). Thus if E0 is the bottom of the flat-sector matter Hamiltonian, all of QH Q is at least E0+δ where δ=M−L√3−2Lg/3, uniformly in twist. The last term bounds the full transverse electric operator in norm. The off-block coupling has exact norm b=g√(2L)/3 because the 2L single-trit shifts leaving P go to mutually orthogonal gauge labels and act as identities on matter. Any true ground vector of full H therefore satisfies ||Qψ||≤(b/δ)||Pψ|| by its Q-block equation and its energy E≤E0. Also
0≤E0−E≤(√(δ²+4b²)−δ)/2,
by a 2×2 matrix lower bound on the energy of any two-component vector. These statements are valid at every twist even if the low-energy matter spectrum is degenerate. They do not prove a uniform gap within the flat sector or dynamical suppression at arbitrary time. The actual sweep uses converged eigenvector residuals and verifies initial q=0 weights numerically; a residual by itself is not a strict ground eigenvalue certification.

## Static crossing: slower is not necessarily adiabatic

At the middle twist p=0, for g=0 in q=0, the onsite Wilson term vanishes exactly. Rotation to the layer ± orbitals makes the normal kinetic term L−1 disjoint unit dimers linking one minus orbital to the next plus orbital; one orbital is uncoupled at each end. The normal Gauss term is a function solely of total per-layer populations, so it preserves the particle number in each dimer and each uncoupled end. At half filling, the two sectors with all dimers singly occupied and exactly one end occupied have trial energy ≤−(L−1)+.2(L−1) by putting one fermion in each bonding dimer. All other dimer-number/end-total sectors have kinetic energy ≥−(L−2), and the normal Gauss energy is nonnegative. Since .2(L−1)<1 through L=5, a ground state must lie in one of the two former sectors. Reflection combined with plus/minus interchange reverses the chain and exchanges them, preserving both the dimer hopping and the normal Gauss term (neutrality maps a reflected electric prefix to the negative reversed prefix). Their lowest energies are exactly equal and sectors do not mix. Thus the g=0 matter ground gap really closes during this sweep, despite the pin's gap to competing holonomy sectors. The comparison at T=12 versus T=36 is a speed test, not a proof of adiabaticity; no crossing theorem is claimed for g=.2.

## Replay

Run node replay.js or give positional [L,m,e,T,dt,eT,eInit,amplitude,seedHolonomy,pin]. Defaults compare L=3,4 at T=12,36 and L=5 at T=12 and independently prepare g=eInit=eT at g=0,.2. To refine L=4: node replay.js 4 -1 .2 36 .0125 .2 .2 1.4 0 12. Main outcomes, including tested refinements, are in results.json.

## Results through L=4

| L | Sweep time | g=0 charge | g=.2 charge | fractional magnitude change |
|---:|---:|---:|---:|---:|
|3|12|−0.5045371361|−0.5045233610|0.0000273|
|3|36|−0.4604877548|−0.4604629340|0.0000539|
|4|12|−0.5468264997|−0.5468205739|0.0000108|
|4|36|−0.5337775712|−0.5337611379|0.0000308|

All rows use dt=.025. Halving dt at T=36 changes L=3 transfer by 8.2e−8 and L=4 by 1.35e−7. The fine-step integrated current differs from the charge change by at most 2.17e−9. The dressed prepared q=0 weight is .9999102 at L=3 and .9998951 at L=4, with roundoff-or-smaller uniform nontrivial sectors; in fact the non-q=0 part is almost entirely plaquette curvature. Long-sweep peak defect counts are .000696 and .000879, respectively. Sweep speed changes the charge by .0440 at L=3 and .0130 at L=4, much more than the tiny dynamical switching effect under this pin. These rows do not certify a universal gauge suppression or equality.

## A fixed boundary pin fails to select the infinite-thickness ground sector

The sufficient M>L√3 pin used here is not a thermodynamic prescription. Indeed at the left endpoint p=−.7 and g=0, with any fixed boundary pin M, the uniform q=2 sector beats the uniform q=0 ground for sufficiently large L. At m=−1 the periodic one-particle positive band in uniform angle θ=p+2πq/3 has
Eθ(k)=sqrt[1+2(1−cos θ)(1−cos k)].
At half filling its kinetic ground energy is −sum_k Eθ(k). The q=2 value is pointwise no smaller than the q=0 value, and for cos k≤0 the difference is at least 0.99665585, attained at cos k=0 (the difference is increasing in 1−cos k). This yields a kinetic gain at least 0.49832793 L−O(1). Opening the ring changes each sector's energy by at most one (the cut rank-one hopping has one-particle eigenvalues ±1 and many-body norm one). For q=2 the normal Gauss cost on any trial is at most .2(L−1); for q=0 it is nonnegative. Uniform q=2 has no plaquette penalty, only M. Thus any fixed M eventually loses to a gain growing at least 0.29832793 L−O(1) before M. This statement is about static branch ground-state selection, not an exponentially slow inter-sector mixing timescale or the exact global truncated gauge ground state at g>0.

The L=5 matched-sector T=12 pair gives −.5469503737 (g=0) and −.5469453422 (g=.2), a 9.2e−6 fractional change in magnitude. Its prepared q=0 weight is .99987996, peak plaquette-defect count .00105248, and current discrepancy about 1.6e−9. The report does not require or extrapolate a long duration run at L=5.

