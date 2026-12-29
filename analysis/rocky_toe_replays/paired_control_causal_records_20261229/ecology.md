# Exact compressed local work histories and no-gain reset cycle

Master intake [3aa9aca1](https://github.com/wilcompute/W33-Theory/commit/3aa9aca1d627baefcd1e537ced5167b91312530e), Life v0.14, includes previous local work diagnostic. This pass develops a reversible on-the-fly rank compressor (no per-site flags) and an exact finite optimum for reset with side information, avoiding parallel generic ecology work. Related primary result: [Reeb and Wolf, An improved Landauer principle with finite-size corrections](https://arxiv.org/abs/1306.4352); our identity is a direct specialization of relative-entropy bookkeeping, not a claim of a novel general second law.

## Space-optimal compressed greedy pump

Previous local pump captured the first E thermal bath excitations into ladder L and stored their event indices as n clean flags. Replace flags with one mobile degenerate record R initially zero. Number sites i=0,...,n−1. At site i, conditional on battery L=l<E, bath bit b=1, and R<C(i,l), transpose

(l,1,R) ↔ (l+1,0,R+C(i,l+1)).

The inverse branch at b=0,L=l+1 has C(i,l+1)≤R'<C(i+1,l+1), since Pascal's identity C(i+1,l+1)=C(i,l+1)+C(i,l). Therefore this defines disjoint transpositions, not lossy arithmetic; every unspecified state is fixed. The input record after processing the first i sites satisfies 0≤R<C(i,L), with C(i,0)=1 even for i=0. The source and target have equal energy, and disjoint-transposition Hamiltonians again commute with bare total energy. On a valid forward path, R is the colexicographic rank sum_j C(i_j,j) of the captured positions, and both bath outputs and L agree exactly with the previous flag pump. Reverse traversal requires only the same battery, bath and mobile record. No ancillary flags or irreversible counter.

Required mobile dimension D_rec=max_{0≤l≤E} C(n,l), not the sum over l, because L already holds the branch index. For n=64,E=2 this is 2016 levels (11 binary storage bits by rounding), versus 64 clean record bits previously. The recursion is exact. Gates are local to carrier and bath site, but their internal dimension grows with n and coefficients depend on position labels; no uniform fixed finite-dimensional locality or derived event ordering is claimed. Traversal can be the same sequential neighbor swaps as before. Implementing rank arithmetic in a bounded gate alphabet would cost additional depth and requires its own proof.

This dimension is actually optimal for *any* deterministic energy-ceiling extraction L=min(E,m) that starts with pure records and returns only the specified bath, battery and record. Inputs with exactly l≤E initial excitations (C(n,l) orthogonal states) all produce L=l, zero-energy bath uniquely all-down, so they must map to distinguishable orthogonal record states; no clever rearrangement of positive-energy bath can avoid that lower bound. Greedy rank pump saturates it, even compared to arbitrary nonlocal unitary that obeys the same exact charge requirement.

## Compression cannot eliminate entropy of a time history
Although only a logarithmic size register is used, entropy conditional on battery L and final bath Y is unchanged by the compression: R↔flag pattern bijectively given L. At n=64,E=2,beta=1, H(R|Y,L)=3.498354 nats, battery free energy gain 1.999999. Reversible coding reduces required initial hardware purity but not entropy of the actual record ensemble. The zero-bath branch requires C(n,l) distinguishable records even if the time count itself is known. A run with E=2,n=64 consumes only approximately ln(2016)=7.609 nats of initial pure record capacity, versus 64 ln 2=44.361 nats for distributed flags, but neither can be reset for free.

## Exact best reset among all classical ceiling-extraction maps
Given m initial excitations, input shell A=C(n,m) equally likely states. Required battery l=min(m,E), output bath shell has B=C(n,m−l) possible words. A reversible map can distribute A inputs among those B words using distinct record labels in each fiber. Conditional reset entropy within this shell is ln A−H(Y|m). By concavity the maximum output Shannon entropy is attained by the most balanced integer allocation of fibers, i.e. sizes t=floor(A/B) and t+1 with fractional proportion f=A/B−t. If A≤B, all occupied fibers can be singleton and reset entropy zero. For A>B, the exact minimum is [(1−f)t ln t+f(t+1) ln(t+1)]/(A/B). Because m is recovered from (Y,L), average this over the input Gibbs shell probabilities. Construction: lexicographically index the initial shell, distribute successively across B words (mod B), quotient is record label; pair inputs and outputs, identity elsewhere (for l>0 the supports have different battery states; for m=0 only identity needed). No larger maximum record dimension than D_rec is needed: for m≥E the ratio C(n,m)/C(n,m−E) is decreasing in m, largest at m=E. This is a sharp classical global entropy optimum, not a local protocol; at the same hardware capacity one can improve over greedy by redistributing residual bath configurations. Quantum coherent reset with conditional von Neumann entropy potentially negative is a different optimization; the following cycle bound holds in that formulation too.

## Exact thermodynamic cycle identity

For any closed energy-preserving unitary with pure zero-energy initial record R, pure ground battery L, and Gibbs bath X at inverse beta, global entropy is invariant and E_Y=E_X−E_L. Let Y be final bath and R final history. The battery free-energy gain over its initial ground is DeltaF_L=E_L−beta^−1 S(L). In ideal asymptotic conditional Landauer erasure, with Y,L as side information retained, stipulated reversible erasure cost is beta^−1 S(R|Y,L). Therefore exactly

beta (DeltaF_L−beta^−1 S(R|Y,L)) = −D(rho_Y || tau_X)−I(Y:L) ≤ 0.

Proof: S(R|YL)=S(X)−S(YL); D(rho_Y||tau_X)=S(X)−S(Y)−beta E_L. Substitute. Applies also quantum mechanically if reversible erasure with quantum side information is idealized; actual finite operations need only be more costly. This avoids double-counting bath restore cost. Even best reset cannot make a self-fueling perpetual cycle. If one restores the nonthermal bath too, its free-energy deviation is a resource/cost that must also be tracked, not a negative irreversibility term mistakenly added twice. The Gibbs variational bound at a given depleted mean bath energy yields D≥n d_Bern(p−E_L/n || p), independent of the compression or interaction scheme. Thus strict finite-bath negative net is unavoidable when mean battery gain is positive. This is a precise obstruction to perpetual growth from a closed equilibrated thermal environment; life can grow transiently on initially prepared low-entropy resources.

## Replay
At beta=1,E=2:
| n | compressed levels | battery DeltaF | greedy conditional reset | optimal classical reset | net optimum | universal net upper bound |
|8|28|.786406|2.348527|2.070075|−1.283669|−1.045234|
|16|120|1.742450|3.323177|2.571758|−.829309|−.681978|
|32|496|1.994437|3.495969|2.348514|−.354077|−.335776|
|64|2016|1.999999|3.498354|2.167427|−.167427|−.163128|
|128|8128|2.000000|3.498354|2.082706|−.082706|−.080480|
|256|32640|2.000000|3.498354|2.041684|−.041684|−.039983|

Finite optimum nearly approaches reversible thermodynamics with increasing bath, while greedy history remains about 1.498354 units net loss after conditional reset. Even with exact finite globally optimal balancing, gain stays nonpositive, with finite residual approximately 10.4/n at large n (for E=2,beta=1). The same bound from bath depletion asymptotes to E^2/[2 n p(1−p)]≈10.17/n. Numeric precision is double floating point for probabilities and large combinatorial counts; small exact state inversions and analytic combinatorial identities establish correctness.

JavaScript enumerates all 24,560 bath words across n=2..12,E≤3; checks exact greedy energy target, rank encoding, absence of output collisions, inverse, and numerically verifies the thermodynamic cycle identity directly with joint distributions and KL. Evaluates large n up to 256. The compressed gate is itself the local reversible implementation, not a postprocessing-only compressor. No population growth simulation added, because the exact cycle theorem is a stronger negative result under its Gibbs/pure-memory assumptions. None of this derives a universal biology-specific work cost or physical TOE.

