# Can exchange records generate gravity?

**Conditional result.** A family of two-qubit record measurements supplies enough independent variables to represent a Lorentzian metric and to vary every component locally. A specific symmetry requirement on a quadratic coframe action fixes its gravitational coefficients up to one common factor. Independent variation of the exchange amplitudes reproduces the Einstein equation with a minimally coupled massless scalar in the continuum under the assumptions below. An alternative clock choice loses a source equation. This is an inverse construction and tests a possible effective theory. There is no evidence yet that an isolated spin network chooses this action.

Run `python -B verify.py` with NumPy and SymPy. It reruns eleven scripts and compares the JSON files within numerical tolerances. All tests are simulations or algebra. There are no observational data. See [experiments and limitations](TESTS.md).

## 1. What is measured?

Start with [the earlier quiet-bond identity](../trapped_exchange_20261228/README.md). One independently prepared bond suffices for the calibration used here. Use the product state $(1,1)⊗(1,i)/2$ with $H=j(XX+YY)+h ZI$. Sum the two one-site linear entropies, giving four times the absolute square of the determinant of the coefficient matrix. On the odd sector the generator squares to $(4j^2+h^2)I$. Its exact propagator gives

$$R_h(t)=4j^2(4j^2+h^2)\left[\frac{\sin(t\sqrt{4j^2+h^2})}{\sqrt{4j^2+h^2}}\right]^4.$$

Thus $Q(j)=\lim_{t→0}(R_1-R_0)/(4t^4)=j^2$. Single-bond data of this kind are blind to sign even at long times. With a coherent known exchange reference r,

$$j=[Q(j+r)-Q(j-r)]/(4r).$$

This operation requires a calibrated reference sharing the generator, along with a fixed phase convention. Measuring a sum requires amplitudes to add coherently before measuring entropy. The scripts use separate bond preparations, with no assumption that overlapping bonds factorize in an interacting many-body state. Entropy here quantifies local impurity. It does not imply durable classical memories.

## 2. Why two independent channels matter

Supply four local coordinate directions and a density convention. For each displacement v take two ports of amplitudes p and q, with measured moments $s=p+q$, $w=p^2+q^2$. Define the positive contravariant tensor density K and current density J in a cell by

$$K=Σ_v w_v vv^T,\qquad J=Σ_v s_v v.$$

Density factors are absorbed in cell weights, which must be transported with the coordinate volume. The numerical chart has unit reference measure. These formulas by themselves do not recover dimension, embedding or a preferred density from abstract graph data.

The local Jacobian of $(s,w)$ has determinant $2(q-p)$. For $2w>s^2$ the inverse is $(s±√{2w-s^2})/2$. At fixed s one can move w by opposite perturbations of the two channels. Take the four axes and all twelve sum and difference face diagonals. The axes and six sums already span symmetric tensors because subtracting the two diagonal terms from each sum gives one off-diagonal pair. Hence there are ten independent variations of K holding J fixed wherever the channels are unequal. This also preserves any conservation constraint on J alone. It need not preserve other microscopic constraints on the ports.

**Signature postulate.** Assume positive definite K and nonzero J. Keep the transverse quadratic form and reverse its sign along the current in the whitened frame, preserving the absolute eigenvalue there. Define

$$W=K-2JJ^T/(J^TK^{-1}J),\quad g=\sqrt{-\det W}\ W^{-1}.$$

Whitening makes this a single reflection. Its determinant is minus that of K and $J^TW^{-1}J=-J^TK^{-1}J$. The same formula applied again at fixed J gives K. It is a smooth involution on the corresponding domains. In four dimensions $W=\sqrt{-g}\,g^{-1}$ with $\sqrt{-g}$ denoting the volume density. The mapping onto metrics is therefore locally of full rank. A scalar clock, a differentiation of the reflection axis through a global minimization and an independent background lapse are unnecessary here. J gives a time orientation but need not be hypersurface orthogonal. A Lorentzian signature and equality of the reflected magnitude are assumptions. An arbitrary negative longitudinal eigenvalue would also give one time direction.

## 3. Why the three coefficients?

Factor $g=E^TηE$ and define the closure failure of the coframe on infinitesimal parallelograms,

$$T^ρ{}_{μν}=(E^{-1})^ρ{}_a (∂_μ E^a{}_ν-∂_ν E^a{}_μ).$$

A directed sum along a short loop measures the numerator at leading order in area. If closure components have been coherently encoded as bond amplitudes, Q measures their squares and polarization measures products. `witness.py` tests this second readout separately. It requires the coframe calculation and coherent control. Raw bond entropies do not themselves contain a measured torsion scalar.

Restrict the local action to a constant-coefficient, parity-even quadratic in T contracted only with the metric, with no independent spin connection or additional current couplings. The three invariants are

$$I_1=T_{abc}T^{abc},\quad I_2=T_{abc}T^{cba},\quad I_3=T^a{}_{ac}T^b{}_b{}^c.$$

For definiteness $I_3=v_c v^c$ with $v_c=T^a{}_{ac}$. The coframe carries orientation information absent from W. Demand invariance of the integrated action under changing that local frame, up to boundary terms, **holding the zero connection convention fixed**. If a separate inertial connection is transformed too, invariance does not select these coefficients.

A short necessary test uses a Euclidean unit derivative along axis 0. Put $M_{ai}=∂_0 E^a{}_i$ for spatial i and let B be its spatial block, u its time row. At the flat frame the three forms reduce to

$$I_1=2(|u|^2+|B|^2),\quad I_2=|u|^2+\mathrm{tr}(B^2),\quad I_3=|u|^2+(\mathrm{tr} B)^2.$$

Rotating the spatial frame shifts the antisymmetric part of B. Rotating through the 0 axis shifts u. Their coefficients in $aI_1+bI_2+cI_3$ require $2a-b=0$ and $2a+b+c=0$. Lorentz boosts give the same relations. The line is **(1,2,−4)**. The other direction is exact at finite amplitude. With the curvature convention of `nonlinear.py`, decomposing the flat coframe connection into Levi-Civita connection plus contorsion gives the established identity

$$\sqrt{-g}R=\sqrt{-g}(-I_1/4-I_2/2+I_3)+2∂_μ(\sqrt{-g}v^μ).$$

Periodic domains or compactly supported variations remove the divergence. This is the teleparallel equivalent of GR. See [Itin, Hehl and Obukhov](https://arxiv.org/abs/1611.05759), [general quadratic teleparallel gravity](https://arxiv.org/abs/1909.09045) and [the symmetry caveat](https://arxiv.org/pdf/1810.12932). The symmetry selection is established physics. This experiment tests its use with observable exchange variables. An unsigned sum of nonnegative record rates cannot give the indefinite quadratic form even in Euclidean signature. For B proportional to identity and B symmetric traceless the signs are opposite.

## 4. Matter and the variational implication

Let $u=dφ$. The positive raw probe cost is $u^TKu=Σ_v w_v(u·v)^2$. Give this probe the same current reflection as gravity. Its signed Lagrangian density becomes

$$L_m=-u^TKu/2+(J·u)^2/(J^TK^{-1}J)=-W^{μν}∂_μφ∂_νφ/2.$$

Assume stationarity of the sum of this matter action and λ times the gravitational action in section 3. Vary φ freely. For independent compactly supported opposite port perturbations the metric variations span every symmetric tensor, so stationarity implies

$$∂_μ(W^{μν}∂_νφ)=0,\qquad λG^{μν}=T^{μν}/2.$$

Conversely these field equations annihilate the port variations when all port dependence factors through W. There are redundant port directions. If microscopic matter couples to them directly or imposes extra constraints, the equivalence need not hold. The variational postulate, common probe reflection, absence of higher derivatives and omission of a cosmological term have not been derived from the two-spin unitary.

## 5. Newton normalization

For a static weak metric $ds^2=-e^{2Φ}dt^2+e^{-2Ψ}d\mathbf{x}^2$, the quadratic bulk action after integration by parts has density $λ[-4∇Φ·∇Ψ+2|∇Ψ|^2]-ρΦ$ with an externally specified rest source. Thus $4λΔΨ=ρ$ and $Δ(Φ-Ψ)=0$. Matching the Poisson equation gives $G_{eff}=1/(16πλ)$ in these conventions. Multiplying λ by two leaves the record-to-metric map and the vacuum symmetry test untouched and halves the sourced response. This exhibits a continuous ambiguity for the stipulated kinematic data. A dynamical measurement of backreaction in independently normalized microscopic units could resolve it.
