# An operational fourth-order exchange-order witness

An autonomous tick candidate needs an operational distinction, not a change of stroboscopic frame. Cyclically shifting factors conjugates the full tick, so changes that amount only to this operation do not change its normalized trace or spectrum. See [Bukov, D'Alessio, Polkovnikov, Floquet frame](https://arxiv.org/abs/1407.4803).

Take two elementary reversible gates A,B. The words AABB and ABAB have identical multisets of all proper deletion subsequences modulo cyclic shifts, at lengths 1, 2 and 3. This is an intentionally limited information model: time-anchored subword experiments or the labelled order trivially distinguish them. It means no cyclic-invariant statistic on the deletion deck can decide which full update ran. Four is the shortest two-letter example, for a fixed gate inventory, by exact enumeration.

The coherent comparison echo is exact in any finite unitary dimension: AABB(ABAB)^-1 = A [A,B] A^-1 with group commutator [A,B]=ABA^-1B^-1. A controlled echo, with a maximally mixed target (or half of a maximally entangled pair), gives reference X expectation Re tr([A,B])/d. This equals 1−||AB−BA||_F²/(2d) by unitary norm invariance. It is independent of the choice of target frame; the physical comparison must still keep the two implemented paths and control reference fixed.

For SU(2) rotations with half-angles a,b and axes n,m, the normalized trace of the blocked word minus that of the interleaved word is exactly 2 sin²(a)sin²(b)[1−(n·m)²]. It is also one minus the echo signal. Near the identity this scales quartically at fixed angle ratio, unlike tests based on a raw second-order change of basis. Equal spectra of lower-order cyclic controls and the same first-order generator therefore fail to select the elementary scheduler. Special controls: zero rotation or parallel axes give no effect. The verifier uses exact rational quaternion rotations (729 tests). This is a candidate experimental discriminator for matched compositions, not a claim that the commutator identity or the underlying Floquet gauge is new, and not an observed spacetime effect.

Replay: python word/replay.py.
