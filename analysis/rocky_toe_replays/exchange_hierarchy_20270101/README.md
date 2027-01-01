# A conditional hierarchy from the exchange return itself

Follow-up to [record_sector](../record_sector_20270101) at 897839dbf. Run python on nodes.py, bands.py, poly.py, selection.py, vacuum.py, bridge.py and window.py in any order with Python 3.11+, NumPy and SymPy. Each writes one JSON (poly writes midpoint). Keep the sibling packet. No particle data enter. All gaps here mean g = |sin(arg W / 2)|, a dimensionless chord for a two-tick unitary. These are neither measured masses nor a selection of three families.

## The product law and its failure modes

Use the previous star swaps and quaternion coins. Call the two real unit amplitude vectors a,b and set M=(a+b)/2, x=(a-b)/2, s=|x|. Thus M.x=0. At k=0 the two real skew factors are orthogonal complex structures. In each d-dimensional record representation the 4d gaps come in quartets (a conjugate pair with even multiplicity from the skew pencil, extended to coincidences by continuity). Count one g per quartet. The absolute Pfaffian of their difference equals 2^(2d) times the squared product of those d gaps. Then

    g_1 = s
    product of the four g in sector 4 = s^4/4        for ANY two unit coins
    product of the five g in sector 5 = s^5/64       when M is uniform.

These are exact at finite amplitude. For example the last identity and the four heavy limits 1,1,1/sqrt(2),1/sqrt(2) imply light g ~ s^5/32. In sector 4 the two heavy limits sqrt(3)/2 and the prior linear branch 2s/3 give light g ~ s^3/2. Thus the reflected model predicts g5*g1/g4^2 -> 1/8 for these particular branches. It also has extra branches and regular-representation multiplicities. The product identities alone cannot discard them.

Proof. poly.py expands the perfect matchings symbolically in the 5- and 6-letter permutation actions, divides out the trivial Pfaffian |a-b|² and changes variables. The 4 polynomial reduces to 16|x|^8 modulo M.x. For 5 see nodes.py at c=1, dividing its raw result by [3(1+r)]^5 with s²=r/(1+r). The general 5 polynomial begins at degree two in x with

    36 |x|² product_{i,j=±1} (|M|² - i M1 M2 - j M1 M3 - ij M2 M3).

Each factor is a sum of three squared pair differences of signed components divided by two. A limiting nonuniform positive midpoint therefore generically restores a linear light gap. More sharply, take raw coins (1+t,1-t,b) and (1-t,1+t,b), divided by N=sqrt(2+2t²+b²). The exact 5 Pfaffian, recovering the earlier split.py x-axis after removing the trivial factor, is

    8 t² [t^4 - 6 (b²-1)t² - 3 (b²-1)(b²+3)]² / N^10.

Here b=1 gives order five, balancing **probabilities** forces b²=1+t² and gives order three. Even b²=1+t^4/12 gives order seven. The positive branch b²= -1-t² + sqrt((2+t²)² + t^4/3) closes the gap exactly for small nonzero t. The latter two examples are sensitivity controls, not vacuum proposals.

## A one-orbit vacuum without a continuous parameter

Assumption 1. Ask for a nonidentity real orthogonal linear response on three amplitudes fixing the uniform vector and commuting with every relabeling. Only the reflection b=(2 11^T/3-I)a works. A commuting matrix has constant diagonal and constant off-diagonal, leaving just a sign on the sum-zero plane. This is the familiar Grover reflection. We restrict both coins to nonnegative amplitudes. Write a,b=(1±w)/sqrt(3+|w|²), sum w=0, |w_i|<=1.

Assumption 2. Penalize the earliest coherent return of the complete localized record, at zero momentum. This is a variational postulate. It does not follow from unitarity. Tr W and Tr W² vanish in the regular record since cyclically adjacent distinct star swaps have no closed identity word of length two or four. Of length six only 12 alternating strings survive (selection.py). The signs multiply positively. Hence

    Tr W³/240 = sum_i (a_i b_i)^3 = sum_i (1-w_i²)^3 / (3+|w|²)^3.

This decreases strictly along each nonzero ray out to its boundary. Up to relabeling and swapping the coins the boundary is w=(1,-u,u-1), 0<=u<=1. With v=u(1-u) the excess over 1/125 is

    3 v (86 v² -145 v +50) / [125 (5-2v)^3].

The parenthesis stays positive for 0<=v<=1/4. The unique minimizing orbit has coins (0,2,1) and (2,0,1) divided by sqrt(5). Without reflection, disjoint supports already give zero. Without the return penalty the reflection admits a continuum. Neither assumption is a fitted parameter, both need a microscopic reason.

## Topology and the actual spectral edge

The earlier charge-five result was local. At diagonal momentum k=(κ,κ,κ), let c=cos(2κ), w=(x+y,-x+y,-2y), r=|w|²/3, h=(w1 w2 w3)^2 <= r³/2 by the cubic discriminant. nodes.py proves sign reversal for BOTH 4 and 5 on the entire punctured disk 0<r<=1/50. The raw Pfaffians at c=1 are 1296r^4 and 243r^5/4. They are strictly negative at c=1/3 and -3/4 respectively, by coefficient bounds. Therefore each has an exact zero somewhere on the line. Uniform shifts of all momenta by π/2 negate W so the same issue occurs at the opposite quasienergy. These additional zeros invalidate a global mass inference in that regime. This does not classify all defect charges. For the Pfaffian sign method compare [Agterberg et al.](https://arxiv.org/abs/1608.06461), a different physical setting.

At the selected orbit the situation changes. A has no x matching. B has no y matching. Diagonal congruence by exp(i X_y k_y) removes the y phases of SAS and leaves B unchanged. The x phases already cancel. Only k_z remains, so the entire spectrum equals its restriction to the diagonal. This loss of two propagation axes is exact.

bands.py computes Pf(SAS−λB) on unnormalized integer coins (stripping the common imaginary unit), dividing by λ^m for an m-letter representation. It certifies a polynomial in c and E=(2−λ−1/λ)/4 by interpolation over 2m+1 points per variable. Indeed a Pfaffian term has 2m pairs, with at most m negative powers of z=exp(2iκ) from port zero, and at most m net positive powers since every unused port-zero index consumes a constant pair. Thus the Laurent support is [-m,m] in each variable. nodes.py additionally uses degree <=2m in each raw amplitude coordinate. All interpolation checks are rational.

For each band polynomial isolate the smallest endpoint root in E. For its lower bound a and endpoint w=±1 substitute c=w(1−x)/(1+x), E=ay/(1+y). Clearing denominators leaves only positive nonzero coefficients, including positive constants at either c endpoint at E=0. This excludes lower roots throughout the zone. The endpoint root gives an upper bound within 1e-16 in squared gap.

| sector | global minimum g |
|---|---:|
| 5 | 0.00448764019 |
| 4 | 0.11417863209 |
| 3 and 3' combined | 0.20922383275 |
| 1 | 0.63245553203 |

The signed six-axis action certifies the union of both triplets. No branch has been removed. This hierarchy belongs to the model only.

## Independent tests against parallel work

* [Reciprocal carrier](../reciprocal_vacuum_geometry_20270101/reciprocal) and [new dynamical links](../native_exchange_eligibility_20270101/gauge). Use the static π-flux carrier K=2 sum Γ_i cos k_i, hopping one, and Q=(I-W(0))/2. Put K and -K on the diagonal of a doubled Hamiltonian and Q,Q† off diagonal, acting on separate factors. Squaring cancels the cross term. Every band obeys E_phys²=4 sum cos² k_i + g². bridge.py checks the complete spectra. This preserves the selected minima since all sectors or their union minimize at c=1. It gives a common fermion speed 2 in the gapless limit. The algebraic separation works for arbitrary Hermitian spatial hopping acting independently of the record, but the explicit dispersion assumes static flux. The doubling, energy normalization, link background and tensor separation are supplied. No photon velocity equality, mirror removal or solution of the new interacting link problem follows. For context see [cubic Dirac bands](https://arxiv.org/abs/1305.5031).
* vacuum.py compares a different action, the mean filled negative energy of this doubled model, weighted by regular multiplicities. Rows contain radial fraction to the boundary, angle, onsite energy and N=8,16,24 periodic mesh energies. The 31 by 13 reflected grid at N=16,24 favors (0,1,1)/sqrt(2) versus (4,1,1)/sqrt(18), up to labels. The coarse grid and onsite action favor the shortest-return orbit. Controls at N=64 in order are shortest return, the competing endpoint, unrestricted orthogonal coordinate coins, uniform. The competitor wins over shortest return by about 2.26e-7 and removing reflection allows a still lower trial energy. This is numerical quadrature, not an extremum proof. Hence there is genuine vacuum dependence.
* Exact record mixing. A symmetry-preserving interaction cannot connect inequivalent sectors. In bridge.py use central projectors P for 1,4,5, D marking a fixed slot, B marking an invariant two-slot set, L left multiplication by a three-cycle. Ranks for 1–4,4–5,1–5 are (1,9,0) for D and (1,5,1) for B. The real perturbation D+B gives zero imaginary cyclic trace. Adding i(BL−LᵀB) gives Im Tr(P1 V P4 V P5 V)=1/30, with sign reversed by conjugation. The code scales each P by 60. This demonstrates an available complex phase after explicit symmetry breaking. No physical CP transformation or mixing angle has been selected.
* [Heawood proof](../record_sector_20270101/geometry.md). window.py reruns the same rational bound through length 18. Among 536592 marked closed walks, 7104 need the fallback. The sufficient large-J threshold for a locally tree-like near-ground sequence drops from 0.008945 to 0.008868 (outward rounding). Below 0.007906 the previous obstruction remains. No transition point claimed.

Parallel intake through 9ac36faee included Life 0.210 and two numerical replay corrections. The key remaining problem is whether a microscopic dynamical law enforces reflection and the first-return penalty while retaining three independent translations. Neither the exact product theorem nor the static completion establishes that.
