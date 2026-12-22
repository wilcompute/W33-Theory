# An exactly solvable exit that fails to freeze tensors

The dec22s p=2,W=3 branch has an exactly tilted-flat leading scalar/tensor spectrum but decays before exit. Can ordinary reheating plus stabilizing the mediator save it? In the supplied Einstein sigma system, if the triplet remains a circle-valued winding and f is strictly positive at the stabilized s, then its energy is C/a², C=(3/2)f(s_*)A²>0. Smooth evolution preserving target circle and regular fields cannot remove the integer winding, by homotopy invariance. A radiation fluid with independently conserved post-exit energy R/a⁴ therefore becomes subdominant. This is a no-go for the indicated exit, not for unwinding by enlarging or changing the target, a rolling f, or a different stress sector. For bounded f≥f_min>0 the ratio to radiation is bounded below by a constant times a²; to maintain radiation domination asymptotically with winding intact, at minimum f(a)=O(a^-2), and to make the winding subdominance tend to zero requires o(a^-2). A stabilized finite positive target metric cannot do either.

## Exact radiation-plus-winding control and matching

In a healthy stabilized excursion take V(s_*)=0, V_s(s_*)=0 and f_s(s_*)=0, so s=s_* solves its post-exit equation (rather than holding a nonzero matter force externally). Introduce conserved perfect radiation R/a⁴. If an idealized instantaneous exit matches a,H and the homogeneous winding energy while transferring all *other* pre-exit energy into radiation, C=3 t_e² and R=9 t_e^6, since a_e=t_e², total density 12/t_e² and winding density 3/t_e². This assumes a supplied instantaneous transfer; no microphysical scalar or radiation perturbation junction is derived. The post-exit fluid evolution itself is exact. Winding equals radiation at a/a_e=√3, only ln(3)/2≈0.5493 e-folds after the exit, despite maximal radiation at this bounded-f matching.

The conformal-time Friedmann equation is a'^2=(Ca²+R)/3, solved by a=√(R/C)sinh(bη), b=√(C/3), with shifted conformal origin, η_e=asinh(1/√3)/b. The tensor mass is still 4ρ_w/3. Consequently
```
γ''+2a'/a γ'+(q²+4C/3)γ=0,
v=aγ/2 ⇒ v''+(q²+C)v=0.
```
This is exact at all wavelengths. For the idealized junction with no tensor surface stress, γ and γ' match, and so do v,v' because a,a' match. Write ω=√(q²+C); then v(η)=v_e cos[ω(η−η_e)]+v'_e sin[ω(η−η_e)]/ω. The exact q→0 solution oscillates and decays as a^-1, not frozen. In the inherited long-wave branch γdot_e≈−γ_e/t_e, hence v'_e≈t_e v_e (since a'H conformal conversion gives v'/v=a(H+γdot/γ)). Therefore the q=0 explicit transfer is
γ/γ_e=(a_e/a){cos[√C(η−η_e)]+(1/√3)sin[√C(η−η_e)]}.
This is a physical comparator in supplied GR, not an observational relic spectrum. Replacing the triplet instantaneously by a shear-free fluid instead would produce a constant long-wave component, but is not realized merely by converting energy in s to radiation.

Primary comparators: [Endlich, Nicolis and Wang, Solid Inflation](https://arxiv.org/abs/1210.0569), whose post-inflation medium differs, and [Kofman, Linde and Starobinsky, Reheating after Inflation](https://arxiv.org/abs/hep-th/9405187). Master checked 0caa56f0daeb36f30ec9e71bd3da46f31bb4002d (separate mass-ladder/pass update). Scalar matching and scalar horizon-transfer amplitudes remain open. Replay checks 96 background and tensor cases.
