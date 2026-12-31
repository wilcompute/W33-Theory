# Force from coherent Gauss correction, with finite work-record protection

This packet supplies an actual compact gauge source response, an exact local reversible energy-correcting eligibility rule, and its loop-coherence resource bound. It extends u (energy-current curvature) and v (reciprocal clock conductance) rather than identify abstract syndrome removal with a physical force. Primary context: [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395), [Zohar–Reznik's gauge electric flux tubes](https://doi.org/10.1103/PhysRevLett.107.275301), [Koch et al.'s offset compact rotor](https://doi.org/10.1103/PhysRevA.76.042319). Repo-scoped commit search "syndrome recovery Coulomb force compact" returned no matches, not proof of absence.

## 1. Local charge correction is a physical flux displacement

On a connected directed graph let G be the vertex-edge incidence, with + at the tail, − at the head. Put an opposite fixed charge at vertex 0 and mobile charge at x; the physical states satisfy GE=δ_0−δ_x, E∈Z^edges. Choose any integer unit path p_x from 0 to x, and use a cycle basis B to represent E=p_x+B n. This is a coordinate section, not a physical restriction to one string. A mobile charge hop x→y along oriented link l acts as T_l: |x,E>→|y,E+e_l>, and its inverse lowers link flux. Gauss holds before and after. Around a closed oriented plaquette, the product of these hops returns the charge and inserts the Wilson loop shift S_p. Therefore distinct syndrome-correcting paths are physically different on the loop register, although their terminal charge syndrome agrees.

For the pure electric Hamiltonian H_E=e Σ_l E_l²/2, the exact work identity is

    [H_E,T_l]=T_l e(E_l+1/2).

It is not a function of syndrome alone: transverse loop flux changes the local E_l even with identical GE. In the full compact gauge Hamiltonian H=H_E−KΣ_p(S_p+S_p†)/2−tΣ_l(T_l+T_l†), the matter-controlled contribution to electric power is

    i[H_hop,H_E]=i t Σ_l [T_l e(E_l+1/2)−(T_l e(E_l+1/2))†].

This is the genuine microscopic charge-electric work/current identity; no measurement feedback or gradient force assumption is used. The reverse compensation in the hopping-plus-magnetic energy follows from total H conservation, while magnetic/electric energy interchange is also present. Reversible syndrome transport alone does not determine the amplitude t or energy e.

The executable uses two connected squares, six charge positions, two integer plaquette fluxes and cutoffs M=1,2,3. All physical states and allowed local transitions satisfy Gauss exactly, the clockwise charge path equals the Wilson shift on its initial sector, and every work matrix entry agrees exactly. At M=2 the Hamiltonian has dimension 150; a localized neutral initial state develops nonzero charge-to-electric power .19187936 at evolution time one (e=1,K=.8,t=.35), while its initial charge-position probability drops to .78351853. The power independently evaluated via the bond work formula agrees with the direct commutator to 1e−11 for all tests.

## 2. Energy-sensitive eligibility and battery coherence

Introduce a local battery level b∈{0,...,Bmax} in units e/2. The elementary reversible correction is the disjoint pair swap

    |x,E,b> ↔ |y,E+e_l,b−(2E_l+1)>,

only when both battery levels exist; otherwise act as identity on unmatched states. Each pair has exactly equal H_E+H_b, and preserves Gauss. Thus this fixed unitary is an exact, local-energy-sensitive eligibility test: there is no external evaluation of field energy, and positive electric work requires corresponding available correction resource. It is reversible, and explicitly admits backward corrections. It does not conserve the full magnetic Hamiltonian with battery dressing: whether it retains magnetic coherence is a separate question.

Consider a coherent superposition of two allowed field states with the same x and charge syndrome, but different loop flux changing E_l by one. Both forward corrections shift the battery by odd integer amounts differing by two. If both are allowed throughout an initial battery packet, tracing the battery multiplies that loop coherence by the overlap of its two translated battery states. A sharp initial energy eigenstate makes the overlap zero. Broad coherent battery states can avoid that noise. A packet restricted to L consecutive levels in one parity class, with amplitudes

    f_j=sqrt(2/(L+1)) sin(π j/(L+1)), j=1,...,L,

has overlap cos(π/(L+1)) after their relative two-level shift. This is the maximum modulus for any packet supported on those L consecutive parity-class levels, since the numerical radius of the open shift is the largest eigenvalue of its phase-rotated Hermitian part, the path adjacency/2. The balanced two-loop-state entanglement fidelity relative to the ideal correction is (1+cos(π/(L+1)))/2 versus (1+(L−1)/L)/2 for uniform amplitudes. The battery must have room for both translations; the result makes no claim at charge-conditioned boundaries.

At L=33 the coherence is .9957341763 and balanced fidelity .9978670881; a flat packet gives overlap .96969697. Finite capacity thus has a real backaction cost, quadratically suppressible with coherent energy spread. With M=2 and an eleven-level battery the executable finds exactly 1,390 allowed forward pairs and 425 capacity-blocked pairs; every allowed pair's total electric+battery energy agrees as integers. The battery construction explicitly balances work only, not full electromagnetic or matter kinetic energy, and exact universal conditional field unitary timing is not claimed.

## 3. Static force changes while syndrome rule stays identical

A single N-edge cycle with a magnetic Wilson term provides an analytically reducible compact comparator. For charges separated by r successive links the allowed fluxes are n+1 on the r-link path and n elsewhere. In the n coordinate,

    H_r=(eN/2)(n+r/N)^2−K cos θ + e r(N−r)/(2N).

Let ε(a) be the ground energy of the compact twisted rotor (eN/2)(n+a)^2−K cosθ. Then the static source potential V_r=E_r−E_0 is exactly

    V_r=e r(N−r)/(2N)+ε(r/N)−ε(0).

The first term is the real graph-Green-function Coulomb energy of two charges on a cycle. The second is a compact charge-twist energy. Diamagnetic inequality on the angle circle gives ε(a)≥ε(0), by replacing a wavefunction by its modulus. The normalized untwisted real ground state has ⟨n⟩=0. Using it as the shifted trial state and the exact integer-twist periodicity gives ε(a)−ε(0)≤eN dist(a,Z)^2/2. Consequently at every K≥0,

    e r(N−r)/(2N) ≤ V_r ≤ (e/2) min(r,N−r).

The upper bound is the exact shortest integer string energy at K=0. At large K the offset-rotor twist dependence is suppressed (the same compact rotor mechanism known in the transmon); the graph Coulomb lower is approached. These are exact energy inequalities; the opposite directions of finite differences need not itself obey a pointwise force sandwich.

24 numerical rotor tests N=4,6,8,12 and K=0,.1,1,5,20,100 (M=35) pass both inequalities and reflection symmetry. For N=8,e=1, maximal deviation from Coulomb across all r is 1 at K=0, .59241990 at K=1, .0004274774 at K=20, and 2.42e−10 at K=100 (last number limited by numerical precision). The last force increment before antipodal separation is .5, .210867, .06256261, .062500000035 respectively, compared with the graph-Coulomb increment .0625. Identical Gauss constraint and identical set of legal corrections permit drastically different forces, selected by the actual Hamiltonian. The N-edge loop comparator supplies its Wilson term around the whole polygon; it is not a local refinement of a 3D Coulomb phase.

## 4. Loop excitations are dynamical, not frozen syndrome

On two neutral adjacent squares, H=e/2(3 n_1²+3 n_2²+(n_1−n_2)²)−KΣ(S_i+S_i†)/2. The gauge-invariant source/response commutator [n_2(t),S_1] has zero first-order vacuum-to-(1,1) element, but a nonzero exact second-order coefficient:

    <1,1|[n_2(t),S_1]|0,0> = (eK/4) t²+O(t³).

Indeed [H,n_2]=(K/2)(S_2−S_2†), and the shared electric edge yields <1,1|[[H,[H,n_2]],S_1]|0,0>=−eK/2. This proves actual adjacent plaquette response in the pure gauge dynamics and identifies a loop coherence that must not be erased by the reversible work correction. Three independent truncations confirm it. It is finite-range dynamical response, not an acoustic dispersion or massless photon theorem. The sine battery protects the relevant local coherence for one safe hop, not all repeated histories without replenishment or recovery.

## Conclusion

Gauss correction has the proper algebraic carrier for charge motion, while local electric energy supplies the force/work observable and causal capacity eligibility. The coherent correction has a quantitatively necessary resource to preserve gauge-loop physics, and static force depends on the magnetic dynamics even with identical syndrome. This is a concrete force-as-QEC model, not a claim that all force laws derive from error correction, nor a native spacetime metric. Further work needs a joint energy-conserving battery for the full magnetic+kinetic Hamiltonian, dynamical resource recycling, 3+1 source response and a genuine transverse pole.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
