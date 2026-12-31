# A static Hamiltonian obstruction to a clockless conserving tick

The previous packet implements an 18-dimensional qutrit-system/bus/bit exchange with seven ordered pair swaps. Does one fixed nearest-neighbor Hamiltonian on those same three subsystems generate the tick? No, even if we ask only for the specified basis transitions with arbitrary phases, and allow arbitrary action on unspecified inputs.

## Exact obstruction and quantitative extension

Let S,B have excitation numbers 0,1,2 and Q have energies 0,2. The sole off-diagonal equal-energy B-Q transfer is (0,1)↔(2,0), with arbitrary complex coefficient g, independent of S. An arbitrary time-independent nearest-neighbor Hermitian H=H_SB+H_BQ+onsite commuting with total E can be represented by individually energy-conserving pair terms (twirl each term under the on-site energy group to obtain such a representation). It may have any diagonal interactions.

Within total energy 3, select a=(0,1,1), b=(1,2,0), c=(1,0,1), d=(2,1,0). The causal-comb tick requires a→b and d→c. Simultaneous transfer, with arbitrary output phases, implies |H_ad|=|H_bc| because H commutes with its exponential U. But a,d differ on S and Q, so H_ad=0 on the path, and H_bc has magnitude |g|. Thus g=0. Every term now commutes with the Q occupation, so the required bit-changing transition a→b is impossible. This argument does not assume a permutation completion, a real H, positive energy, or any particular tick duration. A time-independent *nearest-neighbor* Hamiltonian on the same three factors cannot realize even these two rows.

For approximate transfer, let epsilon be the maximum phase-optimized Euclidean error on these two basis transfers and B=||H-cI|| for the optimal real shift c. Then |g|≤2 B epsilon by exact commutation and the triangle inequality. The bit-offdiagonal part of H has norm |g| (three disjoint copies of the same pair transition). Duhamel comparison with the bit-diagonal Hamiltonian gives |U_ba|≤T|g|. Therefore

    1-epsilon^2/2 ≤ 2 T B epsilon.

Equivalently epsilon ≥ sqrt(4(TB)^2+2)−2TB. This is a nonzero uniform finite-action lower bound for the specified two transfers. It is not a bound on all possible architectures with extra ancillas, long-range links or different encodings.

## Exact escape

The specified nine rows admit an involutory permutation completion P: swap every required pair, and fix all remaining basis states. It preserves E. The static generator H3=(pi/2T)(I−P) implements P exactly. This genuinely has a three-body off-diagonal transition (a,b differ on all three factors), and does not resolve microscopic pair locality. The preceding seven-gate path implementation or a supplied history cursor are also possible escapes, but require time ordering/additional degrees of freedom. A direct S-Q edge could evade the simple equality obstruction; this note does not claim a triangle no-go for arbitrary phases or completions.

## Verification and literature

static_tick.py verifies all energy-sector pair generators, four positive permutation completions and their exact off-diagonal commutant dimensions, the direct three-body implementation, and 500 random complex energy-conserving static Hamiltonians against the quantitative bounds. The proof does not rely on these tests. See Godsil, State Transfer on Graphs, https://arxiv.org/abs/1102.4898 for general perfect-transfer spectral constraints. The project-specific result is the two-transition obstruction in our previously certified energy-bank circuit. This separates an autonomous repeated discrete operator from an autonomous local continuous generator; the former does not supply the latter.
