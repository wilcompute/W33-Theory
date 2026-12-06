# Exact mixed transport with cell-owned lapse germs

This extends the moving simplicial-line benchmark in the previous packet, not the full ADM or Regge algebra. Keep ordered chart vertices x_j and independent proper lengths L_i>0. On each moving cell X_i(s)=x_i+s h_i, h_i=x_(i+1)−x_i, independently assign the polynomial germ p_i(X) of degree ≤r. Its domain is the current cell; adjacent cells need not agree. A jump, if present, moves with the face. Define n_i(s)=p_i(X_i(s)). For local matter density ε_i(s) independent of coordinate x at fixed material data, H[n]=Σ_i L_i∫ n_i ε_i ds. This is smooth in all vertices wherever h_i>0; the inverse map between the germ coefficients and material coefficients is also smooth. A cell-owned 0/1 step has H=B for all positions of the moving face, in contrast to the previous fixed Eulerian jump with unequal one-sided derivatives. Holding n_i fixed instead of the germs gives a zero mixed bracket, not the derivative of a lapse.

## Nonzero exact bracket and closure of the shift transport

Under the coordinate shift δ_v x_j=v(x_j), hold every p_i fixed and vary the pulled-back n_i. Set a_v(s)=((1−s)v(x_i)+s v(x_(i+1)))/h_i. The induced transport is δ_v n_i=a_v ∂_s n_i. Because a_v is affine in s, this precisely preserves DG P_r degree for every fixed r, and

    δ_v H = Σ_i L_i ∫ a_v n_i' ε_i ds = H[a_v n_i'].

For smooth coordinate shifts v,w, put [v,w]=v w'−w v'. Direct differentiation of the numerator and h_i gives

    δ_v a_w−δ_w a_v = a_[v,w]−a_w a_v'+a_v a_w',

where primes on a are material derivatives. Therefore

    [δ_v,δ_w] n_i
      = (δ_v a_w−δ_w a_v+a_w a_v'−a_v a_w') n_i'
      = a_[v,w] n_i'.

Discarding the coefficient variation would fail to give this identity. It is also immediate from the coordinate change (x,p)→(x,n) applied to the usual vector-field commutator acting with frozen p. The cotangent-lift realization uses momenta conjugate to x and the finitely many n coefficients:

    D_ext[v]=Σ_j P_j v(x_j)+Σ_i π_i · coeff(a_v n_i').

With δ_v F={F,D_ext[v]} and the standard canonical sign, {D_ext[v],D_ext[w]}=−D_ext[[v,w]]. The mixed bracket is {H,D_ext[v]}=H[a_v n_i']; proper lengths and matter coordinates are unchanged by these coordinate shifts. One can instead freeze p as external germ labels and write H_p as a differentiable function of x; then its variation under the original D[v] is the same, with a field-dependent output smearing. The pulled-back label momentum just makes the transport explicit. Since the output is generally geometry-dependent, this is closure as a smooth smearing bundle with the lifted shift, not a finite Lie algebra of fixed smearing/profile functions. The calculation leaves {H,H} and physical gauge dynamics unaddressed.

## Checks and tradeoffs

For two half-cells with the earlier tent n_i and shift nodal values (0,1,0), the output traces are +2 and −2. The moving DG bundle represents that exact nonzero mixed output and stays differentiable. For a globally smooth input whose restrictions are germs of the modeled degree, the exact bracket uses v_h, so its difference from H[vN'] is still second order for smooth v; no exact arbitrary continuum multiplication is implied. Compared to an Eulerian DG lapse with independently prescribed fixed jump coordinates, these are different test profiles away from the reference geometry: the jump follows its cell. A global fixed Eulerian jump does not become differentiable by reinterpretation. As in the preceding benchmark, replacing proper L by coordinate h introduces a density variation, and this lift does not repair that different defect.

Run python3 replay.py for exact rational transport, Lie-commutator and tent checks. These calculations demonstrate positive nonzero mixed closure for an explicit kinematic discretization, not a physical theory of emergent gravity.
