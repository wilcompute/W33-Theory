# Exchange defects, dynamical tests and four-qubit circuits

16 December 2026. See [selection and mass](TOE_20261216_GAP_SELECTION.md) and [cubic memory](TOE_20261216_CUBIC_MEMORY.md).

## Exchange curvature and gravity

For two ordered path maps U and V, run a balanced path interferometer. For input x the dark probability is ||(U-V)x||^2/4. Averaging a complete orthonormal input frame gives (1-Re tr(U*V)/m)/2 in m dimensions. This is a gauge-invariant local exchange penalty. If the relative holonomy is a central phase exp(i phi), it is sin^2(phi/2). On an oriented elementary loop with smooth Abelian transport, phi equals oriented area times the corresponding field-strength component to leading order. Thus the small-loop deficit measures the quadratic curvature term. The sign of phi requires an additional quadrature measurement.

A possible dynamical completion in geometrized units is the continuum action

\[
 S=(16\pi)^{-1}\int \sqrt{-g}\,(R-F_{\mu\nu}F^{\mu\nu})\,d^4x,\qquad F=dA .
\]

The Einstein term, continuous Abelian link field, Lorentzian contraction and coupling normalization are postulates. The finite switch permutations alone do not provide an infinitesimal U(1). An unsigned probability sum alone cannot determine the Lorentzian minus signs. With compactly supported variations, varying A gives divergence-free F. Varying g gives G=2(FF^T with the middle index raised minus g F squared/4). The source is traceless and conserved by the Maxwell equations and dF=0. Both the local clock rate and spatial metric now vary through g. In a static zero-shift chart the lapse is sqrt(-g_tt). The lapse acts as a constraint multiplier in the canonical description.

Two checks in [the tensor calculation](toe_20261216_defect_dynamics.py) use Christoffel symbols, the full Ricci tensor, all Maxwell and stress divergences, and the exterior derivative of F. [Exact outputs](toe_20261216_defect_dynamics.json).

* In a static electrovacuum use ds^2=-U^-2 dt^2+U^2 dx^2 and A=dt/U. Any positive harmonic U works away from sources. The symbolic check uses a general local second-order Taylor polynomial with trace-free Hessian. It gives R_tt=|grad U|^2/U^6 and R_ij=(delta_ij |grad U|^2-2 U_i U_j)/U^2. With U=1 plus inverse distances from (+/-1,0,0) of strength 1/8 each, R_tt at (0,1,0) is 0.00294188489. This is the known Majumdar-Papapetrou balance with extremal charges. It changes both the source and the metric law relative to the [failed two-center vacuum model](TOE_20261216_CLOCK_TESTS.md). The lapse N=1/U gives coordinate speed N^2, distinguishable from the previous N(1+N)^2/4. Local light speed remains one in either model.
* For a dynamical null pulse use ds^2=-2 du dv+dx^2+dy^2+H du^2, F=du times the antisymmetric differential product with E(u) dx+B(u) dy. Take H=-(E^2+B^2)(x^2+y^2)+A(u)(x^2-y^2)+2 C(u)xy. All four profile functions are arbitrary. The only Ricci entry is R_uu=2(E^2+B^2). The A and C terms carry independent source-free tidal polarization. Thus measuring exchange energy does not determine the full tidal field. See [Einstein-Maxwell waves](https://arxiv.org/abs/gr-qc/0009016).

These are consistency tests against established physics. They do not derive the field equations from a discrete exchange network.

## Experiment A. Interfere the two braid orders

Use [orientation](toe_20261216_orientation.qasm) and [sheet](toe_20261216_sheet.qasm). Root labels (0,0,1) in the repository indexing lie in an A2 subsystem. The three root lines encountered are classically predictable for each path. Each remaining label requires only one qubit. The fourth qubit coherently chooses 121 or 212 in one-based strand notation. Every local phase is compiled separately by the Walsh expansion of its controlled diagonal. Each local output bit is computed by a controlled affine update and a controlled swap. No terminal oracle inserts the relative sign.

The orientation version retains the raw pulse phases. The sheet version follows the conjugated switches with the two odd quadratures and updates the internal bit. The raw interference bit is one with ideal probability one. The sheet bit is zero with ideal probability one. [Compiler](toe_20261216_coherent_braid.py) and [Qiskit verification](toe_20261216_coherent_braid.json) compare all eight input columns including relative phases, up to a single global phase. Depth before hardware routing is 59 and 39 with Toffoli treated as a primitive. Four qubits are minimal for this direct three-bit data plus coherent path layout. A fixed known-answer bit alone would be a weaker task.

## Experiment B. Transfer and erasure recovery

Use [raw transfer](toe_20261216_raw.qasm), [lifted transfer](toe_20261216_lifted.qasm) and [double fault](toe_20261216_lifted_fault.qasm). These compile the calculated phase difference into a two-route diamond. Experiment B tests the transfer consequence of the phase, while A computes the braid words themselves.

In logical order (a,b), use H0=XI+IX and Hpi=XI+ZX. The four vertices are 00,01,10,11. H0 transfers 00 to 11 at pi/2, saturating the bandwidth bound with W=4 and d=2. For Hpi the two terms anticommute, so Hpi squared is 2I and the opposite amplitude vanishes at every time. Its exponential is synthesized by conjugating a single rotation using YX. Each half step lasts pi/4.

Encode a,b in the uniform sum over t of (t,t+a,t+b,t+a+b) over the binary field. This realizes the [[4,2,2]] code. In the middle, reset one known physical qubit and ignore it. Three surviving binary forms recover a,b and the erased bit by an invertible linear circuit. The latter label is uniformly random and decoupled from the logical state. The second half runs after decoding. In the control, Z on the first two physical wires before loss is logical Z on a, producing the wrong endpoint. This protects a known erasure at a specified boundary. It does not protect arbitrary errors during compilation or recovery. Four qubits are the minimum to encode two qubits against one erasure by the quantum Singleton bound.

[Generator and custom simulation](toe_20261216_exchange_demo.py) cover all four lost locations and both fault choices with a density-matrix reset. [Outputs](toe_20261216_exchange_demo.json). [Independent Qiskit parser](toe_20261216_qasm_replay.py) checks the actual three exported circuits including reset. [Replay](toe_20261216_qasm_replay.json) reports probabilities in a,b order. OpenQASM assigns a to c[0] and b to c[1], so an interface printing c[1] first shows 10 for the logical 01 control.

| Circuit | Ideal logical output | Ideal P(11) | P(11) at p=.005 |
|---|---|---:|---:|
| Raw | 00 or 01 or 10 | 0 | .04797 |
| Lifted | 11 | 1 | .91946 |
| Lifted with double fault | 01 | 0 | .05358 |

The illustrative channel replaces the acted-on subsystem by maximally mixed with probability p after each non-reset gate. It excludes readout, reset errors, routing and hardware correlations. For a physical check, use equal shot counts on the five files, report binomial intervals, and retain individual outcomes rather than postselecting. A suggested comparison is 4096 shots per circuit. Contrasting depth and device noise must be calibrated before attributing a difference to a pulse implementation. These are simulations only.

## Replay

Run from analysis with NumPy, SciPy and SymPy. The two Qiskit scripts were tested with Qiskit 2.6.3. Assertions must remain enabled. Earlier repository modules supply the root indices, phase table and signed cubic. Each script writes its adjacent JSON. The circuit generators also write the QASM files.

```sh
python toe_20261216_extremal_gap.py
python toe_20261216_gap_potential.py
python toe_20261216_cubic_memory.py
python toe_20261216_defect_dynamics.py
python toe_20261216_coherent_braid.py
python toe_20261216_exchange_demo.py
python toe_20261216_qasm_replay.py
```
