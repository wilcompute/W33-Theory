# A finite observer sky has an exact operational tomography tax

The prior repository PASS11831_11833_FINITE_ADS4_OF_TWO_QUTRITS
identifies each of 36 Kramers classes with a ten-context celestial
spread, and proves locality in 15 of 45 factor splits. The prior
TOE_20261215_TEMPORAL_NATIVE_PROCESS.md gives optimal arbitrary
unital-channel tomography by eight mixed contexts, three complete
mixed covers, and a different blindness theorem for nonunital output
translations. The present question is constrained: if an observer
keeps all six entangled contexts of its own sky, how much extra
measurement is required? This yields a direct operational distinction
between Kramers observers relative to a supplied single-qutrit
input/output decomposition.

Enumerate all 40 projective Pauli points, 40 isotropic lines,
36 spreads in F3^4. The fixed 3×3 split has eight local and 32 mixed
projective rays. The 24 entangled contexts consist of four mixed
rays each; each of the 16 product contexts contains two local and two
mixed rays. Every spread contains six entangled and four product
contexts (standard bipartite Pauli MUB fact, see Lawrence,
https://digitalcommons.dartmouth.edu/facoa/2961/ ).

The six entangled contexts measure 24 of the 32 mixed rays; each
ray contributes two real Hermitian coordinates, leaving an exactly
16-dimensional blind subspace even for unital TP channels. The
following is stronger than a dimension count. Each of the four
product bases consists of nine Choi product projectors, which
form a classical channel via a permutation p:

    J_p=(1/3) sum_j |a_j><a_j| ⊗ |b_(p(j))><b_(p(j))|.

The input vectors are conjugated when interpreted as physical
preparations. Every such Choi state is positive, TP, unital and
entanglement breaking; every projector in the six entangled
contexts gives probability exactly 1/9, by MUB. Within one product
basis, the three cyclic assignments have pairwise disjoint Choi
support, trace distance one, hence diamond distance two (maximal).
They are also perfectly distinguishable by an ordinary input
basis state and output measurement. The sky's entangled probes
alone utterly miss this distinction. Across all skies checked 864
channels and 432 perfectly distinguishable pairs. The 24 centered
classical channels in each sky span all 16 missing directions.

## Minimal supplemental contexts and Kramers equivalence

For every spread keep its six entangled bases fixed. Enumerate covers
of the eight missing mixed rays using only extra entangled contexts
(the original free optimum of eight could discard initial bases).
There are exactly two types:

* 12 skies: two unique extra contexts cover the missing eight rays,
  so the global eight-context optimum remains attainable. The other
  16 candidate contexts each cover one missing ray.
* 24 skies: each useful context covers exactly two missing rays (12
  such contexts; six cover none), so at least four additional
  contexts are needed, and there are nine optimal completions.
  Thus keeping this sky's six probes requires ten mixed contexts.

Reconstruct each Kramers J by J=Omega^-1 B, B alternating,
J^2=-I, modulo sign. Exactly 36 such classes; the ten J-invariant
Lagrangians recover precisely the enumerated spreads. The 12 skies
admitting the eight-context completion are EXACTLY those for which
J interchanges the two factor planes. The other 24 are nonlocal
relative to this chosen input/output decomposition. This realizes
the earlier 15-of-45 locality relation as a tomography resource
criterion rather than merely counting finite geometric objects.
A Choi tomography setting needs a trusted input reference or an
equivalent experimental protocol. No physical continuous observer
symmetry, acausal signaling, or cosmological photon claim follows.

All counts exact; matrix projectors and Choi trace checks residual
less than 3e-16. Prior optimal tomography and complete MUB theory
are explicitly not claimed as new.
