# Quantum flux can turn destructive interference into an internal tree/cotree operation

A three-dimensional finite gauge experiment extending the previous two-site dressed tree/cotree trion (gaugetree.py) and the earlier compact-cube Wilson/path work. External background: [real-time lattice gauge tensor networks](https://doi.org/10.1088/1367-2630/16/10/103015), [Z2 Wilson-loop interference](https://doi.org/10.1038/s41567-026-03400-6), and the standard [three-quark antisymmetric color / symmetric orbital decomposition](https://doi.org/10.1140/epja/s10050-020-00261-2). This work uses common SU(3) orbital symmetry of the previous native tetrahedral code, not an identified physical QCD color gauge group. It is not a continuum photon construction.

## 1. Actual compact 3D model at fixed local Hilbert dimension

Use an open eight-vertex binary cube in three spatial dimensions, twelve two-state Z2 links and the six square plaquettes. Each vertex is the native six-mode tetrahedral cell with cut/cotree triplet frames u,v; total 48 physical fermionic CAR modes. Work at three fermions in the exact common SU(3) singlet. From Cauchy exterior-power decomposition (or explicit antisymmetrization), wedge³(C^3 tensor C^16) contains a singlet factor wedge³(C^3) tensor Sym³(C^16); the first is one-dimensional, the second has dimension choose(18,3)=816. Every color-blind physical one-body hopping therefore acts exactly as the symmetric three-particle orbital representation with two native cut/cotree flavors per vertex. This is not a replacement by distinguishable particles or a mean-field ansatz. An independent physical 12-mode CAR example verifies the intertwining of an arbitrary seeded Hermitian one-body matrix with explicit symmetric-state embeddings, residual 9.93e-16.

The electric basis uses an integer bit mask e on links. A static opposite Z2 charge at vertex0 neutralizes the odd trion. At every vertex the XOR of incident electric bits equals local occupation parity XOR the fixed source. All matter configurations have 32 Gauss-compatible masks (cycle rank 12-8+1=5), giving a 26,112-dimensional physical sector. Magnetic plaquette terms flip all four bits around their face; the six plaquettes have one exact cube dependency, product identity. Every physical matter hop flips exactly its own link bit and transfers a fermion, maintaining Gauss exactly. Gauge links have dimension two; no rotor cutoff or expansion. The Python simulation independently enumerates all 4,096 masks, and 487,424 nonzero matter-plus-link shifts in two native control sets with checks of their Gauss sector and conjugate symmetry.

The finite Hamiltonian is

    H = -t sum_{<x,y>,a,b} (c†_{y,b} W_{yx,ba} c_{x,a} U_xy + h.c.)
        - U sum_x N_x(N_x-1)/2 + J sum_x N_cut,x N_cycle,x
        + e N_electric - K sum_p B_p.

The common SU(3) orbital triplet index is implicit in each CAR hop. W_x=exp(-i theta_x sigma_x), W_y=exp(-i theta_y sigma_z), W_z=I in the common frame doublet: these are supplied controls acting identically on triplet indices. U flips the Z2 electric bit. B_p is the product of four U around a plaquette; in this basis it is a permutation and is distinct from electric energy. Constants in the eight real-time tests: t=.6,U=2,J=.7,K=.35 with electric coupling e=0 or .65, run time 1.7. No gauge kinetic, mass or phase parameters have been derived from geometry.

## 2. Exact charged-trion interference selects an internal operation

Prepare three fermions at vertex (0,0,0), cut flavor only, and a gauge state that is a signed uniform superposition of the 32 allowed electric masks. If signs are (-1)^popcount(e & s), then it is a simultaneous eigenstate of all face flux observables with eigenvalues (-1)^popcount(mask_p & s). Either choose s=0 (all flat), or s the single edge from (0,0,0) to (1,0,0); the latter yields two negative adjacent cube faces, consistent with the magnetic cube dependency.

Consider transfer of all three fermions to face diagonal (1,1,0). Each fermion must take at least two nearest-neighbor hops, hence six total hops are necessary. At the minimum order, all shortest virtual histories arise from independent path assignments of the three antisymmetrized triplet constituents with their exact symmetric remaining orbital factors. The two ordered one-body matrices combine as

    M = η W_y W_x + W_x W_y,

where η is the relative Z2 Wilson flux, +1 or -1 depending on the above eigenstate. Writing H_hop for the unit-coupling hopping operator in the physical sector, the coefficient of a pure-flavor trion at the diagonal target in H_hop^6 applied to the initial state is exactly

    (6!/(2!)^3) (M_f0)^3 = 90 (M_f0)^3.

Equivalently, projected onto all permutations of both flavors at the target, the vector is 90 times the symmetric cube of M|0>. Its squared norm is 8100 ||M|0>||^6. All lower powers are exactly zero for the complete 3-fermion target sector. This is a *short-time Taylor coefficient* for the full Hamiltonian (diagonal/magnetic terms cannot contribute at the first allowed transfer order), not the long-time strong-binding effective hopping of the previous two-cell packet. Mixed spatial routes of the individual fermions really contribute; blindly treating the bound trion as a point charge at all frequencies misses these terms.

Four cases:

| elementary rotations | relative face flux | amplitude to pure cut trion | amplitude to pure cycle trion | total squared norm, order six |
|---|---:|---:|---:|---:|
| identity | +1 | 720 | 0 | 518400 |
| identity | -1 | 0 | 0 | 0 |
| both pi/4 | +1 | -180-180i | +90i | 218700 |
| both pi/4 | -1 | 0 | -90 | 8100 |

For the noncommuting rotations and negative flux, M is a purely offdiagonal commutator, so the leading process is a perfect *opposite payload* conditional transfer, with zero mixed-flavor amplitudes as certified by the total norm. What would forbid charge transmission at leading order for scalar links instead performs a selected internal logical flip for the native exchange matrices. Negative flux thus does not merely attenuate a composite's motion; ordered internal transport can convert a scalar cancellation into a logical operation. This is an exact finite mechanism connecting the earlier tree/cotree information and reciprocal gauge architecture. It is not proof of a topologically protected processor: pulse amplitudes, flux eigenstate and leading-order conditioning are supplied; larger times admit other paths. At positive flux noncommuting transport also populates mixed payloads, so universal code protection is not claimed.

## 3. Quantum electric and magnetic dynamics change the result

Independent unitary trajectories include all three-particle configurations, actual quantum flux mixing and native binding/parent interactions. The e=0 model conserves all B_p exactly; at e=.65 electric and magnetic terms fail to commute. Results at time 1.7:

| controls / initial η | e | complete target trion probability | expected electric occupation |
|---|---:|---:|---:|
| scalar / + | 0 | .00359167 | 6.00000 |
| scalar / + | .65 | .00299697 | 3.08531 |
| scalar / - | 0 | .000226721 | 6.00000 |
| scalar / - | .65 | .000931275 | 5.12052 |
| noncommuting / + | 0 | .00186741 | 6.00000 |
| noncommuting / + | .65 | .00191518 | 3.10486 |
| noncommuting / - | 0 | .000134021 | 6.00000 |
| noncommuting / - | .65 | .000654782 | 5.09202 |

Finite-time scalar transmission at negative flux is not zero, because the destructive interference theorem concerns order six only; interactions and higher paths matter. In both negative-flux electric-coupling runs the two initially negative face expectations move from -1 to roughly +.05. Electric occupation responds both to matter hopping and magnetic plaquettes. For scalar negative-flux e=.65 at the measured time, d<E>/dt = -.0782551 (matter) + .272011 (magnetic); for noncommuting negative-flux e=.65 it is -.0721949 + .282312. These are measured in the joint evolving state, not external imposed fields. Current consistency is independently checked: d<N_target>/dt from full H equals the constituent matter-hopping current, while d<E>/dt splits into those matter and magnetic parts. Analytic equalities follow operator commutation with diagonal number/electric terms; numerical residuals below 1e-12. Norm residuals below 1e-13. These are tiny-system coherent reciprocal dynamics, not a confinement–deconfinement threshold, thermodynamic ground-state calculation or massless spectrum. A Z2 link generally has discrete excitations, not a physical Maxwell photon; no fixed-coupling linear pole or continuum limit is demonstrated. No loss-recovery operation was simulated in this eight-cell model; previous two-site Kramers and flagged-loss conditions need not survive arbitrary Wilson loops and composite splitting.
