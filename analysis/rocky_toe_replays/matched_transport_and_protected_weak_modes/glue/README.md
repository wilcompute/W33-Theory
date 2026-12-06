# Always-on finite glue: exact synchronized transport

This continues the pinned two-link S4-sector selector, not the unpinned junction. Keep the glue penalty H_g = Delta times the projector onto c(g1) != c(g2), Delta>0, on continuously. In addition to the S4 group ancilla p use a neutral three-state stage register s. While leaving p unchanged, turn on two equal-amplitude local controls:

- J |1><0| ⊗ controlled L_p on link 1, plus adjoint.
- J |2><1| ⊗ controlled L_p on link 2, plus adjoint.

Each term touches one link and the joint stage/group ancillary register; the two terms operate concurrently and share that ancilla. Each term is gauge equivariant, since the p register transforms by conjugation and the stage is neutral. They separately commute with the remote right probe actions. They are supplied coherent hopping controls, not an autonomous Hamiltonian or calibrated hardware compilation.

## Exact transport at both glue detunings

For fixed p,a,b the invariant three-state chain is |0,p,a,b>, |1,p,pa,b>, |2,p,pa,pb>. These chains partition the full 3*24^3 reduced space. On initially glued links a,b the two outer chain vertices have glue energy zero because the affine action of p takes equal labels to equal labels. The middle energy d is either zero or Delta. This is the whole penalty, not a perturbative elimination.

The dark endpoint combination (|0>−|2>)/sqrt(2) is stationary. The bright combination and middle vertex have matrix [[0,sqrt(2)J],[sqrt(2)J,d]]. Set n=2r+1, k=2r(r+1), m=k+1 for any integer r>=1, choose J=n Delta/(2 sqrt(2) k), and let T=2 k pi/Delta. For d=0 the Rabi angle is n pi and the bright component returns with sign minus. For d=Delta the Rabi angle is m pi, and the overall bright return phase is (-1)^m exp(-i k pi)=-1. There is no middle occupation at the end in either case. Thus either direction between endpoints is an exact coherent swap with minus sign, independent of p,a,b,d. The correction does not rely on suppressing all off-shell amplitudes perturbatively.

Prepare p uniform and start at stage zero. Apply this transport, perform the on-p reflection I−2|u><u| at stage two with the hopping disabled, and apply the same transport again. Glue stays on even during the p reflection (stage-two links are always glued). The two transport signs cancel. If P is the simultaneous left-group average, the old exact compression argument applies: link state transforms by I−2P and both ancillary registers return clean. All nine left/right probe-tag tests from the original selector are preserved.

## Exact tradeoff

For any glued input link vector, 3 of the 24 group choices preserve its shared middle label (the stabilizer has order 3). Consequently exactly 7/8 of the initially initialized norm lies on detuned chains. During one pulse the wrong-glue probability is exactly (7/8)(J/Omega)^2 sin^2(Omega t), with Omega=sqrt(2J^2+Delta^2/4). The second traversal has exactly the same probability function: after the on-p reflection, the p branch is U_p(I−2P) applied to the original link vector, since U_p P=P. Thus both traversals have peak probability 7 n^2/(16 m^2), and endpoint leakage vanishes *exactly*. Examples: r=1 gives 0.1575, Delta T=8 pi; r=4 gives approximately 0.02108, Delta T=80 pi; larger r trades time proportional to r^2 for peak probability proportional to 1/r^2. This realizes finite-penalty transport with a precisely controlled transient mismatch rather than the impossible hard-glue/one-link path. It is only a particular family of square pulses, not a globally optimized leakage-time bound.

If Delta or J is miscalibrated additively by deltaDelta or deltaJ, Duhamel bounds the unitary error per transport by T(|deltaDelta|+sqrt(2)|deltaJ|); multiplying by two bounds the complete ideal-reflection error when the on-p control is exact. Endpoint wrong-glue probability is at most the square of that bound (capped at 1). No claim is made of noise protection, wall-geometry deformation, or exact performance off calibration.

## A matching speed versus leakage scaling bound for three-state transports

For any controls on a detuned three-state chain that do not directly touch both endpoints, let |J_12(t)|<=Jmax be the magnitude of the final link hop and let p_middle(t)<=L on [0,T]. In the frame removing a possible diagonal endpoint energy, the final amplitude is the time integral of −i J_12(t) times the middle amplitude. Starting from zero final amplitude, its magnitude at time T is at most Jmax T sqrt(L). Therefore transfer probability at least 1−eta requires T>=sqrt(1−eta)/(Jmax sqrt(L)). In the calibrated resonant family above the conditional L=n²/(2m²), Jmax=J, and JT sqrt(L)=pi n²/(2m) approaches pi. Thus it reaches the lower bound's leakage–time scaling up to a constant in this restricted architecture, rather than merely exhibiting an asymptotic small-leakage example. This is not a bound for arbitrary augmented control architectures.

## Replay

Run node replay.js. It reconstructs the actual cocycle and link labels, enumerates all 1,728 glued-start chains and their 216 flat/1,512 detuned middle states, checks partition of the full space, exact Pythagorean conditions and numerical endpoint amplitudes for both detunings, and compares exact reflection/probe amplitudes underlying the group-controlled transport. The analytic three-state identities are exact; the displayed floating residual is only a replay check. The same script checks the previous 13,824 gauge-equivariance identities and 1,728 raw reflection amplitudes.
