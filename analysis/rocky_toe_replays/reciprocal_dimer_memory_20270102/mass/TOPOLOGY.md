# Supplement: topology survives the physical dimer vacuum lift exactly

The primary mass packet proved the exact local zero-energy Schur complement and tested cubic excitation stress. This additional calculation connects the **same** parent to the earlier Chern and 4D Wilson interface program.

For spatially uniform t,K>0 and any finite Hermitian target A, the physical one-body dimer parent factors into A eigenspaces. For an eigenpair A v=a v its three-state matrix is

    h(a) = [[0,t,0],[t,0,K],[0,K,t a]].

All three eigenvalues are simple (irreducible real Jacobi matrix); the central eigenvalue f(a) is strictly between −t and t by strict interlacing with the first two sites' block, so the low target sector is spectrally separated from the upper/lower dimer branches for bounded A. Hellmann–Feynman gives f'(a)=t |r_far(a)|²>0, since no eigenvector can have zero far-end component. At a=0 the central eigenvalue is exactly zero and r=(K,0,−t)/sqrt(K²+t²). The slope is t³/(K²+t²). The map is odd (conjugate by diag(1,−1,1) and change a to −a). Thus all differences of signs, zeros and band ordering are preserved without requiring t/K infinitesimal.

An exact eigenvector of the lifted parent is r(a)⊗v, with the real ancillary component chosen smoothly and with positive central amplitude (nonzero by irreducibility). For any isolated smooth target band, its normalized Berry connection is unchanged:

    i <r⊗v | d(r⊗v)> = i <v|dv> + i r^T dr = i <v|dv>.

The full low-branch target bundle is obtained by an exact smooth isometric embedding, so arbitrary composite-band Chern classes remain unchanged (we do not assert equality of all non-Abelian local connection matrices). The complete negative dimer band is a trivial bundle over momentum as it copies the whole target orbital space using a smooth matrix-functional-calculus isometry. The filled sea can therefore retain the target's nontrivial low-band topological response without adding net Chern classes from the filled negative auxiliary branch. This is a free-fermion topological statement and not an absolute vacuum stress cancellation.

For a target with an open domain wall and uniform physical dimer couplings, the exact same tensor product holds in the real-space normal direction: summing the probability over the three auxiliary layers returns the original target's normal localization profile. Opposite wall modes persist; their mixing is compressed by f but is not removed.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python topology.py`. 24 QWZ lattice Chern controls (three hopping strengths, two mesh sizes, four masses), max lattice Berry plaquette difference 5.99e-16. 18 actual 4D Wilson slab controls, up to 32 normal layers, two hopping strengths and three tangential momenta, maximum full dimer eigenpair residual 5.11e-17; every probability profile matches to numerical precision. At t=.1,L=32,p=(.1,.12,−.08), the wall mode of target energy 0.1751687 has physical energy 0.0001734339, while boundary weight 0.9997633 remains exactly the same. At zero tangential momentum both boundaries persist exactly for m=−1.

Prior repository: the finite-step Wilson and Weyl wall investigations (`native_duality_frontiers` / previous native chiral interface passes) supply target topology; the primary packet's `mass/dimer_vacuum.py` supplies the physical dimer medium. Standard mathematical background is the Chern class/band Berry connection and domain-wall fermion method, e.g. [Kaplan, A method for simulating chiral fermions on the lattice](https://arxiv.org/abs/hep-lat/9206013). The chosen target, extra dimension and uniform dimers are supplied. No anomaly cancellation, mirror gapping, interacting chiral continuum, measured masses or actual gravity claim follows.
