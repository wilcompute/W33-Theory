# A signed collision changes the Pascal hierarchy and produces three spatial translation directions

## Context

This extends the tetrahedral edge-record/Fano ladder from the preceding hierarchy packet, alongside the parallel A5 six-return, full-rank gapped walk report (b1f9172). The parallel walk uses a positive integer reflection (1,3,2)/(3,1,2) and proves a fully gapped but anisotropic three-direction spectrum. Here the starting object is instead the other native 96-state directed ladder, with a different coherent collision law. We change only the path for a particular relational event, not elementary hop magnitudes, Fano amplification, or fitted mass coefficients. That same event produces a nontrivial signed mass ratio and a genuine rank-three graph voltage lattice. A further conditional common-cone completion can retain an existing matching doublet rather than add an independent spin carrier.

Repository context checked: previous hierarchy report and verifier; b1f9172 exchange_rank README; searches for q-binomial mass, coherent Pascal, frustrated ladder and cycle-space spatial dimension, including prior QPascal history QCA, tetrahedral charge shared matter, Pascal/fracton and exchange spatial cover reports. These contain related structures; this is not a comprehensive priority audit. No measured quantity is used to select the collision.

## 1. One relational fermionic collision modifies the positive ladder

Recall the raw 96 records (S,e), S a subset of four anonymous labels and e an unordered marked edge. The simultaneous label permutation quotient has the nine (a,b) states, where a=|S intersect e| and b=|S intersect complement(e)|. The previous directed raise changes one unoccupied bit and has real positive unit amplitudes. Fano address compression supplies coefficient 3 and a two-flag matching supplies coefficient 1. The positive projected gap family had ratio g_small g_large/g_mid² >= 1/6 for a single common ladder amplification.

Now impose the rule: **when the first complementary bit is recorded, exchange the two endpoint occupations of the already marked edge.** Use the local fermionic permutation on that two-mode pair. It swaps the bits and carries a minus sign only for both occupied. (The selected pair may be placed adjacently in its local fermionic chart; this is a record-level fSWAP operation, not a derivation of a globally CAR-covariant four-fermion creation representation.) The rule is applied for every marked edge and every complement label with no distinguished tetrahedral vertex. All other bit additions remain exactly the same. There is no change in grade on the spectator swap, so the earlier one-unit reference charge eligibility continues to hold at the addressed-hop level.

In particular on the symmetric occupation counts, the swap on exactly one occupied endpoint has positive compressed amplitude, but on both occupied it gives a negative phase. The projected N is therefore the same 3x3 count raising graph with unit entries except the vertical step (2,0)->(2,1), which carries -1. The actual coefficient is lambda=3 sqrt(2), as before. The elementary count square at lower-left (1,0) alone has pi flux. Its complementary transpose is isospectral. This flux is an operator effect of the supplied collision, not an arbitrary sign inserted separately in each spin sector. All 192 raw raises, 240 label-transposition links and 4,704 signed Fano hops (252 negative) are explicitly constructed. Simultaneous S4 relabeling commutes with the raw onsite raising map.

The count operator is no longer a sum of commuting spin ladders; it generally breaks the spin Casimir. The rank sequence of N^j remains (9,6,4,2,1,0), exactly equivalent to nilpotent Jordan lengths 5,3,1. Thus the previous odd-order gap hierarchy survives, even though separately conserved spin labels do not. The three smallest positive singular values of D=I+3 sqrt(2) N are

    0.000744908134518,
    0.0840213150677117,
    0.405202322096088.

The next is >4.39. The scale-free ratio 0.0427558645993 is substantially below the old positive-Pascal bound. It is also below, not equal to, the empirical charged-lepton comparison from the previous packet (~0.08134); there is no claim of fitting observed masses.

## 2. Exact asymptotic ratio from complementary minors

For D=hI+N (unit N weights), det D=h^9. The Smith valuations over the local ring at h=0 are determined by the Jordan chains: 5,3,1 and six zeros. Let g1<=g2<=g3 be the three small singular values. Then the leading coefficients of the operator norms of wedge^k D^-1 are c1 h^-5, c2 h^-8, c3 h^-9 for k=1,2,3. Complementary-minor identity gives the coefficients as matrices of integer minors of D at orders h^4,h^1,h^0 respectively. Every leading matrix has rank one (verified exactly), so its operator norm equals Frobenius norm. The code enumerates the exact integer complementary-minor coefficients by diagonal-subset expansion and checks rank-one outer-product identities.

| case | c1² | c2² | c3² | ratio limit |
|---|---:|---:|---:|---:|
| flat signs | 36 | 36 | 36 | 1/6 |
| single off-diagonal pi flux | 16 | 4 | 36 | 1/48 |

Indeed g1~h^5/c1, g2~(c1/c2)h^3, g3~(c2/c3)h. Thus the limit of g1 g3/g2² is c2³/(c1³ c3), independent of common amplification. The coherent exchange gives exactly an eightfold relative ratio suppression compared with the positive flat case. The middle and largest light gaps also reorganize; this is not simply increasing the constructive amplitude of the longest history.

We checked all 16 sign-holonomy classes of the four count plaquettes. The unconditioned half-filled onsite negative-band vacuum still prefers flat flux (energies -36.8061419624 vs -36.3659869303 for the desired single off-diagonal flux). The sign rule is therefore not selected by bare energy minimization; it must arise from physical exchange statistics and the supplied collision eligibility. It is especially important not to presume the familiar flux-phase theorem automatically supplies this sign: the relevant bipartite flag hopping graph, with identity matching and grade-raising hops, is not the planar square-lattice geometry of that theorem.

Since the spin Casimir no longer commutes, there is no automatic assignment of independent Chern bundles of charges 1,3,5 to these three light branches. In the chiral off-diagonal block the total determinant winding is nine; separate branch topology requires an additional gap decomposition across control parameters.

## 3. The SAME spectator collision generates an FCC voltage lattice

Associate the four actual tetrahedron signs X=(+++,+--,-+-,--+) to labels. Give each new bit record its displacement X_i, and no displacement to the spectator exchange of already recorded occupations. This is a supplied local interpretation of the elementary bit addition as physical transport. Define the occupation potential f(S)=sum_(i in S) X_i.

Without spectator exchange every raising displacement is exactly f(S')-f(S), hence a coboundary: all closed paths carry zero displacement. There is no transport dimension at all in this lift, regardless of the mass hierarchy or number of vertices. Retaining the relative voltage d=X_i-[f(S')-f(S)] is a change of Bloch gauge.

With spectator exchange, take a marked edge (i,j) and any complementary label l. The two routes

    empty -> {i} -> {j,l},
    empty -> {l} -> {j,l}

are legitimate microscopic histories. The first newly records i,l and swaps the prior i occupation to j; the second records l,j with no spectator transport. Their relative displacement is X_i-X_j, even though their final record agrees. Their signs agree (the spectator marked edge was singly occupied), so the path diamond generates a pure translation rather than only a phase.

Take all six marked edges and allow the preexisting simultaneous-label link transport. In occupation-potential gauge the latter links have zero voltage; they are not an independent supplied source of displacement. The actual connected 96-state graph has cycle voltage vectors exactly the twelve nonzero scaled FCC roots plus zero, for the spanning-tree chosen by the verifier. The lattice is generated by the three vectors (0,2,2),(2,0,2),(2,2,0), index 16 in Z³. Every cycle is in that lattice and each displayed generator arises already in a two-raise diamond. The ordinary no-collision graph has all cycle voltages zero even with the same label links. This demonstrates an exact rank-three translation lift conditional on the tetrahedral displacement assignment, not autonomous selection of a physical continuum geometry.

The same collision simultaneously gives the non-Pascal mass ratio and the source of nonintegrable spatial transport. No extra hopping directions are inserted after computing the mass.

## 4. Bare projected spatial dynamics has a falsifiable failure

At momentum k, relative spectator swaps at a=1,b=0 contribute the conjugate phases of the six different edge displacements. Compressing onto the supplied S4 invariant and balanced Fano sectors gives exactly one momentum-dependent matrix entry: N_(1,1),(1,0) is multiplied by

    r(k)=(1/6) sum_e cos(k dot d_e).

All other entries remain fixed. Since sum_e d_e d_e^T=16I, r(k)=1-(4/3)|k|²+O(|k|^4). Thus the local response is exactly isotropic at quadratic order, not fitted separately across axes. 25 actual raw-vs-projected matrix comparisons pass. The projection is a supplied local gauge constraint; the full momentum-dependent raw graph does not commute with a fixed global label projection.

The characteristic polynomial of D^T D at h=1 is calculated over integers after diagonal similarity removes sqrt(2). Rational root isolation and interval signs of implicit derivatives establish the exact signs of the light-branch squared-energy curvatures at k=0:

| gap | coefficient of |k|² |
|---|---:|
| .0007449081 | +7.1919234e-7 |
| .0840213151 | -0.0182113627 |
| .4052023221 | +0.3591055742 |

The middle branch has a local maximum rather than minimum. Hence the bare projected collision is not a shared relativistic cone. This is a useful failure: rank, isotropy and hierarchy do not ensure common propagation.

## 5. Native existing matching doublet gives a conditional shared cone

The raw graph already retains three perfect matching labels M=e union complement(e). Consider all (a,b,M) states: these form a 27-dimensional reducing onsite subspace, since the spectator collision preserves M and the same count operator acts in each. Integer orbit compression is exact. The trivial matching factor reproduces the earlier 9D subspace; the centered matching doublet gives 18D. It does not require enlarging the 96 raw record states.

The preexisting label exchange sum L=sum_(i<j)(I-P_ij) acts on matching amplitudes by 6I-2J. Thus this doublet lies in the exact L=6 eigenspace (dimension 20, with two additional states isolated by N and N^dagger, gap h). The doublet supplies a two-dimensional degeneracy of every signed mass. On it two nonidentical S3 transpositions A,B are real Hermitian involutions with {A,B}=-I. Set sigma1=A, sigma2=(2B+A)/sqrt(3), sigma3=i sigma1 sigma2. They obey the full Pauli anticommutation identities. This is algebraic spin control, not yet the actual rotational spinor representation.

The voltage lattice can provide record-independent shifts from the same microscopic graph. Treat addressed edge transitions as partial isometries. An elementary diamond on marked edge e yields T_de times a rank-one initial-record projector. Connect its initial record to any other raw record by a graph path; conjugating with that addressed path translates the projector while its forward/backward voltage and phase cancel. Summing the 96 mutually orthogonal diagonal path products gives T_de times identity on the raw record space. All 576 conjugated path identities, six generators times 96 records, are checked with exact integer voltage and sign. The same shifts compensate voltage on every raw raising path, recovering the onsite signed mass operator. This step requires coherent signed linear combinations and address control (not yet a single unconditionally executed native walk).

Define

    v(k)=(1/16) sum_e d_e sin(k dot d_e),
    W(k)=sum_e [1-cos(k dot d_e)]²,
    D(k)=[h+W(k)] I9 +3 sqrt(2) N,

and let K(k)=sum_j v_j sigma_j. The finite-range Hamiltonian on the existing two flags, count ladder and centered matching factor is

    H(k) = [ I9 tensor K(k)       D(k) tensor I2 ]
           [ D(k)^dagger tensor I2  -I9 tensor K(k) ].

The flag sign anticommutes with the off-diagonal mass because K acts independently on the matching doublet; therefore its exact squared spectrum is |v|² plus singular(D)². Using the six actual FCC voltages in a symmetric current sum gives v(k)=k+O(k³), W(k)=O(k⁴); thus the three signed light branches keep their exact previous k=0 gaps and

    E_g(k)² = g²+|k|²+O(k⁴).

There is no per-species velocity fitting. At h=0, D is singular iff W=0 because N is strictly graded nilpotent, and W=0 iff k is reciprocal to all six FCC voltages. Hence no nongenuine corner zeros occur anywhere in the FCC Brillouin torus. For h>0 all bands are globally gapped, but a global minimum theorem for each massive signed branch is not claimed. This is a Hamiltonian comparator, not an exact fixed-depth discrete tick or interacting chiral gauge theory. The Wilson stencil and coherent assembly remain physical choices.

50 full Hamiltonian checks give max squared-spectrum residual 1.54e-12; numerical small-momentum curvature controls corroborate the common cone. All translation and mass ingredients use existing raw record modes, but this does not mean the preferred vacuum naturally retains the centered matching sector.

## 6. Two major remaining obstructions (checked rather than assumed away)

**Spatial spin covariance:** The Klein V4 subgroup of tetrahedral rotations fixes all three perfect matchings, hence acts trivially on the centered matching adjoint. On the actual tetrahedral displacement vectors the three nontrivial V4 elements are pi rotations with zero common fixed subspace. Any vector-to-matching-adjoint equivariant linear map must therefore vanish. The algebraic Pauli frame above needs an additional spinorial lift or physical frame mechanism before it can realize rotationally covariant spin-one-half matter. This exact obstruction is distinct from isotropic dispersion.

**Autonomous sector selection:** The bare normalized filled negative-band energy per record at k=0 favors L=0, not the desired L=6 irrep (-4.0406652 versus -3.7365987); scanning projected actual FCC bands on 3³,5³,7³ uniform Brillouin grids also prefers L=0 (at 7³, -3.93441116 versus -3.65151482). The signed off-diagonal phase similarly loses to the unrestricted onsite flat flux comparator. A supplied conserved marked edge and physical fSWAP collision select the route locally, but autonomous thermodynamic selection of the spin sector and the complete dynamical law remain unresolved. No observed particle mass or absolute clock scale has been predicted.

## Primary literature context

* Kivlichan et al., [Quantum Simulation of Electronic Structure with Linear Depth and Connectivity](https://doi.org/10.1103/PhysRevLett.120.110501): fermionic swap gate and local exchange networks; the occupation-conditioned collision here is a new modeling choice.
* Lieb, [Flux Phase of the Half-Filled Band](https://doi.org/10.1103/PhysRevLett.73.2158), https://arxiv.org/abs/cond-mat/9410025: energy-based flux selection under specified lattice conditions; does not supply our signed ladder phase.
* Bialynicki-Birula, [Dirac and Weyl Equations on a Lattice as Quantum Cellular Automata](https://arxiv.org/abs/hep-th/9304070): local continuum spinor comparator. Our signed record graph and native extraction are independent.

## Replay

Python 3, NumPy and SymPy. Run `python -B verify.py` in this directory. This runs flux.py, spatial.py and native_dirac.py, each writing a frozen JSON certificate. No extra repo dependencies are required.
