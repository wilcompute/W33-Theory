# Abelian locking preserves ring motion, but usually not Casimir protection

This deforms the [independent SU(2) ends](https://github.com/wilcompute/W33-Theory/blob/89088e2e013f94a547b0d0319a1c45023dc8fb5a/analysis/rocky_toe_replays/robust_clock_and_guard/matter/README.md). Retain the two endpoint spin-S matrices and onsite matter vacuum plus spin-one triplet. Impose **only** their U(1) Gauss generators, then supply an energy M(J_L^z+J_R^z)^2 per link, M>0. This penalty explicitly breaks the transverse endpoint SU(2)s. It is not a projection inside a fixed SU(2)-singlet Hilbert space: local gauge constraints are changed to their U(1) restrictions first. This matters because the old SU(2) endpoints cannot obey the opposite-flux identity as operators. The link scalar interaction V and triplet energy Delta are otherwise unchanged. The finite-graph low band has vacuum matter and opposite link weights (m,-m), with exact integer Gauss conservation on the retained m. General context: [Chandrasekharan–Wiese quantum links](https://arxiv.org/abs/hep-lat/9609042); effective-Hamiltonian convention: [Bravyi–DiVincenzo–Loss](https://arxiv.org/abs/1105.0675).

## Finite-lock second-order obstruction

Put u=1/[S(S+1)], d=2 Delta. At one end, the probabilities of the return channels from m are

    p_0=u m²,     p_±=(1-u m(m±1))/2.

They sum to one, but the right end starts at -m so its channels are reversed. A hop changing the two end weights by a,b has cost d+M(a+b)^2. The second-order diagonal energy is -h² sum_e R_m, where

    R_m = (p_0²+p_+²+p_-²)/d
         +2p_0(p_++p_-)/(d+M)+2p_+p_-/(d+4M).

For a simple graph, different links cannot return to vacuum in two steps. The m^4 coefficient of R_m is exactly 6 M² u²/[d(d+M)(d+4M)], strictly positive. Hence for every finite M>0 and S≥2 the return cannot be constant on all at least three distinct m² values. For S=1 and 3/2 the two return-level differences also have fixed positive signs (see replay). For S=1/2, m² has only one allowed value, so H2 is flat.

In the strict M→∞ lock, only the first term survives and its numerator is

    1/2 + (-u+u²/2)m² + (3u²/2)m⁴.

Besides S=1/2 it is constant at S=1 on the three allowed levels -1,0,1 (an exact low-spin coincidence, not a symmetry protection for arbitrary S). S=3/2 and all S≥2 are not flat even there. For S=1 the finite-M difference R_1-R_0=3M/[2(d+M)(d+4M)] is O(1/M) at large M, so at fixed Delta a supplied double scaling M≫h^-2 makes the leading flux splitting smaller than the fourth-order dynamics. A tuned quadratic/quartic electric counterterm would also cancel the H2 dispersion but is not symmetry protection.

## The ring survives all finite positive locks

On a cyclically oriented simple square, a transition between vacuum m and m+1 must act once on every edge at order four. Any edge visited with a locking defect cannot return to the target, because that edge is not revisited. Thus all 24 contributing histories have exact zero locking cost for every M>0. There are 16 with two adjacent first edges (triplet costs 2,2,2 in units Delta) and eight with opposite first edges (2,4,2). Their denominator sum is 5/(2 Delta³). The locked link amplitude is [1-u m(m+1)]/2 (a product of two spin ladder factors, not a single spin-ladder square root). The fourth-order ring is therefore

    <m+1|Heff|m> = -(5h⁴/(32 Delta³)) [1-u m(m+1)]⁴ + O(h⁶)

for allowed adjacent flux levels. The folded fourth-order terms cannot affect this offdiagonal because the two-step vacuum return is diagonal. Odd orders vanish on the square by sublattice matter parity. The exact ring stays nonzero at strict lock, in particular giving a three-electric-level Abelian comparator at S=1 where H2 is flat. The strict-lock square's H4 in units h⁴/Delta³ has S=1 diagonal (-1/32,1/8,-1/32) and nearest offdiagonals -5/32. One direct path-organized formula for its diagonal is (3/2)(sum_q w_q)^2 - 2 sum_q w_q² - (5/2)(u m²)^4, with w_q=p_q². The last term is the four-neutral cycle. This does not reproduce the previous one-end microscopic neutral operator, nor explain why the deformation is selected, and is not a proof of continuum deconfinement or a photon.

The replay constructs exact U(1)-Gauss basis supports with 1,296 (S=1/2) and 10,000 (S=1) states before strict lock, then diagonalizes the sparse physical Hamiltonians and uses the polar unitary of the vacuum-band overlap to compare the effective matrices. At M=1,4 and h=.015, numerical errors in the scaled spin-1 ring are below 5.4e-5 and fall quadratically with h. The strict models have 82 and 152 physical states, respectively; their spin-1 diagonal matches within 3.8e-5 at the same h. These are finite-sector checks of the exact path sums, not uniform perturbation estimates in volume.

Replay: `OPENBLAS_NUM_THREADS=1 python abelian_lock.py` (NumPy, SciPy, SymPy).
