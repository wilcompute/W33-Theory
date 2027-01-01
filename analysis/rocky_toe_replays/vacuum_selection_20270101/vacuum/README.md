# Graph selection by competing microscopic matter vacua

Independent continuation of the Fano routing model, now allowing arbitrary simple finite regular bipartite graphs, with no incidence graph or plaquette table in the interaction. The massless graph energy extremum is established mathematics: Van Dam, Haemers and Koolen, https://arxiv.org/abs/1210.8273, JCTB 107 (2014), prove projective-plane incidence graphs attain maximal regular graph energy density (with their degree-two exception). The positive-mass/finite-temperature extension, quantitative connected-component defect, and competing-vacuum selection of generalized quadrangles are the derivations here. Background spectra of the generalized quadrangle are standard (Brouwer and Haemers, https://aeb.win.tue.nl/2WF02/spectra.pdf). No priority claim for the finite graphs.

## Massive and thermal matter selects projective planes

Let B be a 0/1 incidence matrix of any d-regular bipartite graph with n vertices per side, d>=2. Put A=[[0,B],[B^T,0]], Gamma=diag(I,-I), H=m Gamma - h A, m,h>0. H²=m²I+h² A². If X=B B^T, its eigenvalues x lie in [0,b], b=d². Half filling chooses one negative-energy mode per singular value; per point-line pair the fermionic vacuum energy is -mean f(x), f(x)=sqrt(m²+h² x). At chemical potential zero and T>0 the paired grand potential is -f_T(x), f_T=2T log[2 cosh(sqrt(m²+h²x)/(2T))]. Equal local couplings, half filling and the bipartite mass sign are supplied.

Tr X/n=d and Tr X²/n=2d²-d+4 C4/n where C4 counts four-cycles. Let a=d-1, b=d². Quadratic Hermite interpolation P matching f(a), f'(a), f(b) gives
    f(x)-P(x)=f'''(ξ)(x-a)²(x-b)/6 <= 0.
Its quadratic coefficient p2<0 by concavity. Thus mean f(X)<=p0+p1 d+p2(2d²-d). Equality forces no C4 and spectrum contained in {a,b}. In a connected component Perron-Frobenius makes b simple, trace gives n=d²-d+1, and X=aI+J gives the incidence of a projective plane of order d-1 (degree two six-cycle). Disjoint unions attain the same density. For T>0 the standard cosh product on odd Matsubara zeros gives f_T=constant+2T Σ log(π²T²(2l+1)²+m²+h² x), hence f_T''<0 and f_T'''>0. This selects planes at every nonzero h and positive m, all fixed finite temperatures, for matter free energy on a fixed graph; not the thermal distribution of a quantum graph.

## Connected-space obstruction and a degree comparator

The Hermite loss is bounded below by c (X-a)^2(b-X), c=h^6/[16(m²+h²b)^(5/2)] at T=0 or c=2T h^6/[3(π²T²+m²+h²b)^3] at T>0 (first Matsubara term alone). Write Y=X-aI. Since X has constant row sum b, bI-X is a graph Laplacian on point-side common-neighbor weights. Thus

    Q=Tr(Y(bI-X)Y)=Σ_{i<j} X_ij ||Y_i-Y_j||².

Every point of a nonplane component has some neighbor with different Y row. If all adjacent rows equal the source row, their mutual supports are identical, each X_ij=Y_ii=1, and the closed neighborhood is an isolated projective-plane component. Distinct rows are integer of equal row sum, so squared difference >=2. Consequently Q is at least the number of points in nonplane components, and the plane gain-density deficit satisfies

    F_plane - mean f(X) >= -4 p2 C4/n + c Q/n.

Any connected graph other than one plane has energy density at least c above the plane optimum independently of its size. This explicitly shows a fragmentation problem for this microscopic matter law. Tests compare connected rewired sets of 2,3,5,10 native planes, arbitrary random degree-preserving switches, and exact projective planes through order five; 93 graph controls and 558 vacuum comparisons.

Even degree can vary across regular competitors with a supplied positive chemical edge cost. In units m=h=1, kappa=6/25, rational square-root interval evaluation for degrees 0..5 selects degree three; the Jensen upper gain bound sqrt(1+d)-kappa*d decreases for d>=6 and is already below the Fano optimum at d=6. This selects 14-site Heawood components among the union of all regular bipartite graph families, not arbitrary irregular graphs. The chemical cost and regularity are inputs.

The matter filling matters too. At fractional occupancy f of negative states, for f>=1/d projective-plane and complete-bipartite K_d,d gain densities are f E_a+(E_b-E_a)/n0 and f m+(E_b-m)/d, n0=d²-d+1. Their exact crossing is above 1/d. In a nonempty range the complete bipartite comparator wins before half filling. No global filling-dependent phase diagram claimed.

## Competing bosonic and fermionic vacuum selects W(3,3)-type quadrangles

Use the same graph and degree, with positive gapped oscillator vacuum +mean sqrt(m_B²+h_B² X) after overall species normalization, and filled negative fermion branch -mean sqrt(m_F²+h_F² X). In units m_B=h_B=1 choose g(x)=sqrt(1+x)-w sqrt(m_F²+x). w is a supplied relative energy scale (equivalently simultaneous rescaling of fermion mass/hop, not necessarily multiple species). Put a=2(d-1), b=d².

Tr X³/n >= d(5d²-6d+2), the regular tree-cover count of closed length-six walks; additional nontrivial closed walks exist iff a four- or six-cycle exists. Both lower moments are attained at girth >=8. Let P be cubic Hermite interpolation at 0,a,a,b. When g''''<0,
    g(x)-P(x)=g''''(ξ) x(x-a)²(x-b)/24 >= 0.
If p2,p3>0 then mean g(X)>=p0+p1*d+p2*d(2d-1)+p3*d(5d²-6d+2). Equality forces girth >=8 and X spectrum {0,a,b} (contained in this set). On a connected component b simple, X²-aX=dJ from its spectrum and diagonal, n=d(d²-2d+2). With no 4/6-cycle every point has d(d-1) distinct collinear neighbors and d(d-1)² distinct nonincident lines at length three. Their number equals n-d, so every nonincident point-line pair has exactly one three-edge path: the generalized quadrangle axiom. Conversely a regular generalized quadrangle of order (d-1,d-1) realizes these moments and spectrum, hence attains the lower bound. This identifies the family, not necessarily one symplectic graph.

Rational interval sign certificates give p2,p3>0 for (d,mF,w)=(3,4,21),(4,8,128),(6,16,512). Integer inequality w²(1+b)^7 < (mF²+b)^7 certifies g''''<0. For d=4 the explicit W(3,3) attains the bound over all regular bipartite graph competitors, without placing its incidences in the microscopic interactions. Random switched graphs and finite-field constructed symplectic quadrangles W(2,2),W(3,3),W(5,5) independently test the moment and defect estimates. The loss estimate is positive excess second/third moments plus c Tr[X(X-a)^2(b-X)], with explicit derivative lower bound. Positive bosonic vacuum with a supplied sufficiently large square penalty also selects quadrangles; the competing vacuum instead generates the necessary polynomial signs from dispersion without inserting that term.

## Three geometric phases in one energy family

At w=1 and m_F>1, g strictly concave, so its lower endpoint chord and fixed mean d select spectrum {0,b}; each connected rank-one B B^T gives complete bipartite K_d,d. At the certified intermediate scales the generalized quadrangles are selected. At large w>m_F^5, g'''<0 and g''>0, so quadratic Hermite at d-1 repeated and b gives lower bound with positive quadratic coefficient; projective planes minimize. Thus three rigorously selected geometric families in a supplied two-species spectral energy law. The sufficient parameter regions are not exhaustive boundaries or measured couplings. All three favor finite cells, so selecting a connected spacetime needs further physics. The prior local routing model acts on the selected Heawood geometry, but combining both interactions in one fully reciprocal quantum graph-plus-matter Hamiltonian remains open.

Replay: OPENBLAS_NUM_THREADS=1 python vacuum.py; OPENBLAS_NUM_THREADS=1 python quadrangle.py (NumPy only). The latter imports the former's graph controls. All tests passed. Universal bounds prove the optimum; switched graph tests are numerical checks, not exhaustive topology optimization.
