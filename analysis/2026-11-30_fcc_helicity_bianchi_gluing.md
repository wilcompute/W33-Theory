# FCC helicity turns require coherent spin-two gluing

The [full magnetic normal transfer](2026-11-30_fcc_normal_magnetic_spectrum.md) treats each spatial edge as a separate normal-frame problem. This calculation tests a proposed identification of its \(m=\pm2\) sectors with the two transverse tensor polarizations of that edge. Carrying that pair through every intermediate edge fails, even in a finite transport test. Carrying the full rest-frame spin-two tensor and summing a positive resolution of the internal edge label preserves the ordered transport identity. The [parallel Lorentz-frame transfer](2026-11-30_covariant_Lorentz_frame_transfer.md) constructs a positive boundary kernel retaining several reference normals. Here the test concerns the spin amplitudes across changes of axis and the effect of discarding the axis label.

## The loss when an edge turns

Let \(X\) be a symmetric trace-free tensor in the Euclidean rest space of a future time normal. For spatial unit axis \(e\), write \(P_e=I-ee^T\). The orthogonal projector onto the two transverse tensor polarizations is

\[
\Pi_e X=P_e X P_e-\frac12P_e\,\operatorname{tr}(P_e X).
\]

For rest-frame axes separated by angle \(\theta\), the map from one transverse subspace into the other has singular values \((1+\cos^2\theta)/2\) and \(|\cos\theta|\). In circular polarizations the two overlaps have magnitudes \(\cos^4(\theta/2)\) and \(\sin^4(\theta/2)\), giving the same result. The replay checks the characteristic polynomial of \(\Pi_e\Pi_f\Pi_e\) for all 36 ordered pairs of the six unoriented closest FCC axes. A \(60^\circ\) turn has singular values \(5/8\) and \(1/2\). A \(90^\circ\) turn has singular values \(1/2\) and zero. Even an otherwise unitary transport can therefore lose one polarization under an intermediate FCC-edge projection. [Tensor polarizations and transverse projection](https://dcc.ligo.org/public/0127/P1600242/002/stochastic_v2.pdf)

There is no common \(|m|=2\) subspace shared by all six axes in any finite-dimensional unitary rotation representation. The FCC axes obey \(\sum_e ee^T=2I\). A state with \(J_e^2=4\) for all six axes would have total rotation Casimir \(J^2=12\), so it would lie in spin three. On homogeneous harmonic cubics the six exact equations \(J_e^2=4\) have zero common kernel. The certificate checks the combined equations over the rationals. This identifies a restriction on a fixed common polarization space. It leaves momentum-dependent transverse projections and bundles of edge states available.

## A positive resolution and the Lorentz triangle identity

The six FCC transverse projectors sum to \(9/4\) on the two diagonal trace-free tensors and \(5/2\) on the three off-diagonal tensors. The three coordinate-axis projectors give \(3/2\) and \(1\) on the same subspaces. Therefore

\[
\frac13\sum_{\mathrm{FCC}}\Pi_e+\frac16\sum_{\mathrm{axis}}\Pi_e=I_5.
\]

In FCC lattice coordinates the coordinate axes correspond to the next spatial shell. Including them is a choice. The identity supplies a positive resolution of spin two with explicit weights. The six closest axes alone cannot give an identity resolution with scalar weights. Averaging a putative resolution over the cubic rotations would make its six weights equal, while the two eigenvalues of the equal-weight sum differ. [Tight frames of subspaces](https://www.sciencedirect.com/science/article/pii/S1063520310000850)

For Lorentz transport \(U\), use standard boosts \(B(n)\) from unit time to the current normal \(n\). The rest-frame rotation is \(W(U,n)=B(Un)^{-1}UB(n)\). Its cocycle follows by cancellation of the intermediate boost. Transporting both the normal and the five-component tensor gives a unitary spin action between the rest spaces. The replay tests it using six rational Lorentz links on a tetrahedral cell. Two sequences of face holonomies obey \(F_{012}F_{023}F_{031}=U_{01}F_{123}U_{10}\) and give exactly the same tensor map. Inserting the weighted resolution at each intermediate step preserves that equality. Inserting selected edge projectors gives two different maps. The test is kinematic. It does not claim a five-polarization graviton. A physical tensor pole can still have two polarizations after the bulk constraints. [Parallel exact Bianchi control](2026-11-30_topological_flavor_rotor_gap_Bianchi_contours.md) · [Wigner little group and graviton helicity](https://www.physik.uni-hamburg.de/th2/ag-fredenhagen/dokumente/desy97-107.pdf)

## Recording the axis changes the quantum channel

The positive resolution can be implemented by the isometry \(v\mapsto\bigoplus_e\sqrt{w_e}\Pi_e v\). Keeping the label coherent and reversing the isometry recovers \(v\). Discarding the axis label gives instead the unital, trace-preserving channel

\[
\mathcal E(\rho)=\sum_e w_e\Pi_e\rho\Pi_e.
\]

The replay computes its exact characteristic polynomial on the 25-dimensional operator space. The normalized identity is its unique trace-one fixed point, and the next eigenvalue is \(11/16\). Thus each such discarded label can contract traceless tensor information even when the amplitude resolution is exact. In the rational Lorentz fixture, inserting the channel on both Bianchi paths gives different final density matrices with squared Hilbert–Schmidt distance \(6.82\times10^{-4}\). Summing amplitudes and ignoring a measured label therefore implement different dynamics. An interacting construction must specify how the geometry carries the axis information and whether that information is retained in the gluing Hilbert space. The full magnetic kernels and bulk constraints have yet to be combined with this spin transport.

Replay with python analysis/toe_20261130_fcc_helicity_bianchi_gluing.py.
