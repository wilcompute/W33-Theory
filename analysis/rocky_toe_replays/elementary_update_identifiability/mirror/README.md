# Spin(10) mirror boundary coupling: remove an orbital or relocate an edge?

This pass extends the orbit-averaged Spin(10) atomic projector in
[parallel commit ad609b7](https://github.com/wilcompute/W33-Theory/blob/ad609b7/analysis/TOE_20261204_NATIVE_STATE_UPDATE_LAWS.md).
It separates three things: an exact atomic spectral function; an exact
many-body estimate for a coupled dimerized finite-depth control; and
an independently solvable frozen-self-energy benchmark. They are not
a 3+1-dimensional interacting chiral gauge construction.

## 1. Atomic overlap gives an exact one-particle zero

Let P be the orbit average of the BCS state projectors, and scale/shift
the atomic Hamiltonian to h=M(I−P/λ₀). The previous exact diagonalization
gives λ₁/λ₀=8/17: the atomic ground is a unique singlet and the first
collective gap is D=9M/17. Every odd Fock state is in ker P, at energy M
above the ground. Hence every single-fermion addition/removal state has
exact excitation energy M.

Occupations in the ground are exactly half. Indeed the generating
overlap for pair number between directions n and m is proportional to
D(u)=(1+2tu+u²)^8, t=n·m, so D'(1)=8D(1).
Integrate over both directions to obtain total number 16 in 32 modes;
Spin(10)×spin SU(2) invariance makes the one-particle covariance scalar.
The Spin(10) center (phase i on the fundamental chiral spinor) makes
the anomalous covariance zero. The normal zero-temperature Green
function is therefore exactly
`G(z)= I/2·[1/(z−M)+1/(z+M)]=z I/(z²−M²)`.
No low energy one-particle pole coexists with this atomic zero.
The scalar inverse self-energy is M²/z in the convention G⁻¹=z−Σ.

## 2. True many-body gap with nonzero interface hopping

Use SSH fixed-point dimers of strength J across B_j–A_{j+1}. Dress
only the dangling left A1 terminal orbital with the exact atom,
and allow a nonzero weak A1–B1 hopping r in each of its n=32 complex
channels. Each other intracell bond is zero in this solvable control.
All dimers beyond B1–A2 decouple from the single atom-plus-dimer block.
The opposite wall can be left free as a spectator and excluded from
the mirror-sector gap. The result is uniform in thickness and remains
true for a product of arbitrary numbers of these tubes; no transverse
hopping is being included here.

Shift the first dimer Hamiltonian h_d to have positive gap J and
ground energy zero. Let P0 select the atom ground and all dimer states.
For hopping V, P0VP0=0 by atomic parity and v=||V||≤n|r|.
Moreover `||QVP0||²=b²=nr²/2` exactly: equal occupations and zero
anomalous covariance make P0V²P0=(nr²/2)P0. Thus QHQ≥D−v.
Completing the square in the off-diagonal block gives
`H ≥ (h_d−η) ⊕ (D−v−b²/η)` for any η>0. If D−v>J, take
η=b²/(D−v−J). A trial vector gives E0≤0, and min–max gives
`gap ≥ J−b²/(D−v−J)` if the right side is positive.
At M=10,J=1,r=0.1 the gap bound is 0.85376344086. For any fixed r
and J this lower bound tends to J as M→∞. This is a true many-body
inequality on the coupled 32-mode atom, not a Gaussian diagonalization.

An independent perturbation check: provided D>J, the leading ground
shift is −nr²/[2(M+J)] and the gap becomes
`J−r² J/[2(M²−J²)]+O(r⁴)`. A dimer eigenmode of energy e=±J has
one-half its norm on B1. An empty mode yields an atomic-hole virtual
denominator M+e, an occupied one an atomic-particle denominator M−e.
Each numerator is r²/4. The ground fills all e=−J modes. A single
particle/hole changes only one denominator, from M+J to M−J. The
degenerate one-excitation shift is scalar: the normal contraction is
a species identity, anomalous terms vanish, and cross-orbital terms
change dimer energy. Atom parity makes the effective block even in
r. A 4-mode cat atom with the same relevant covariance and odd
excitation energy checks these coefficients by 4096-state sparse ED,
not as a numerical diagonalization of the full Spin(10) Hilbert space.

## 3. Whole-cell strong-coupling rebound, without frozen Dyson

Change only the treatment of the termination: put independent strong
atoms on both A1 and B1 at the fixed-point r=0. Keep the native J bond
from B1 to A2, so A2 is not decoupled at finite M. A1 and the other
bulk dimers are spectators. The active block is now a gapped B1 atom
coupled to a bare A2 of n=32 modes. Its P0H P0 is zero on 2^32 states.
With v=nJ, b²=nJ²/2 and D>v, min–max pins this many eigenvalues at E≤0
and the rest at E≥D−v. This low band is the rebound candidate.

Let B=QVP0, V_Q=QVQ and R0=(QH0Q−E)⁻¹, R=(QHQ−E)⁻¹. On the
range of B all atomic states are odd and have energy M, so
R0B=B/(M−E), B†B=b²I. The resolvent identity gives
`B†RB = b²/(M−E) I + B†R0 V_Q R V_Q R0 B`.
The single-V_Q term drops by atomic parity. The residual is positive
and bounded in norm by C=b²v²/[M²(D−v)] for every E≤0. Feshbach then
implies every low eigenvalue satisfies `−C≤E+b²/(M−E)≤0`.
The scalar function on the middle expression has derivative ≥1.
Thus the entire low band is at most C wide, O(J⁴/M³). For M=1000,
J=1 the bound is 3.29385e−5. In particular the whole-cell pattern does
not preserve a uniform strong-coupling gap: increasing the atomic gap
can relocate almost-free spectral degrees to A2. This gives an upper
bound on any induced gap, not proof of exact finite-M gaplessness or
the quantum numbers of its interacting excitations.

## 4. Exact finite-hopping one-particle contrast

Independently use a uniform SSH control with |r|<J at all depths,
and simply supply the frozen self-energy M²/z where a dressed atomic
orbital lies. Equivalently add an auxiliary zero-energy mode and
hybridize it with that orbital at strength M. This Schur identity is
exact for the enlarged Gaussian system. It is not an assumption-free
Dyson equation for the interacting Spin(10) atoms at finite hopping.

* A1 only, distant B_N present. The offdiagonal hopping block is
  rectangular with diagonal (M,J,...,J) and upper shift r. All
  nonzero singular values are ≥min(M,J)−|r|. The sole zero state lives
  at the opposite wall, with B_j amplitude proportional to (−r/J)^(N−j)
  and exactly zero A amplitudes. At J=1,M=2,r=.35 the first B residue
  drops from 1.61e−3 at N=4 to 4.74e−29 at N=32; the lowest nonzero
  energy at N=32 is 0.65257.
* A1 and B1, isolating the left end by a distant A-only termination.
  The exact zero state moves to A2: A_j is proportional to
  (−r/J)^(j−2) for j≥2; the two dressed physical orbitals have zero
  residue and the B1 auxiliary carries amplitude −J/M relative to A2.
  In the semi-infinite limit A2's pole residue is
  `[1/(1−(r/J)²)+(J/M)²]⁻¹`, approaching 1−(r/J)² at strong
  coupling. At r=.35,J=1 it is 0.875579 for M=20, approaching .8775.

This is a clean reason not to diagnose mirror removal by looking only
at the two-point function of the orbitals that were directly dressed.
The same local Green zero passes that test in both examples. The
discriminating observable resolves the spectral weight layer by layer.
The supplied termination and dimer geometry are essential; there is
no proof that the repo's native chiral bands or gauge-field measure
realize either behavior. See also recent work on domain-wall symmetric
mass generation [arXiv:2608.29963](https://arxiv.org/abs/2608.29963)
and the distinction between propagator zeros and spectrum in
[Golterman and Shamir](https://doi.org/10.1103/PhysRevLett.132.081903).

Replay: `OPENBLAS_NUM_THREADS=1 python mirror_replay.py` (NumPy/SciPy).
