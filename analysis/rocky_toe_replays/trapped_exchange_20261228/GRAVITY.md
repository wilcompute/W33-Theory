# Two conditional gravity tests

## Constraint algebra and what sets the radial scale

Assume a smooth canonical spatial metric q in d≥3, symmetric conjugate momentum density p, no boundary terms, and the *undeformed*, off-shell hypersurface deformation algebra. Put Q=det q, P=tr(qp), $T=(\mathrm{tr}[(qp)^2]-λP^2)/Q$ and R equal to spatial scalar curvature. Restrict to

$$H[N]=∫N√Q f(T,R),\qquad D[X]=∫p^{ij}(ℒ_X q)_{ij}.$$

This allows nonlinear mixing but excludes derivative terms in p, other curvature invariants and extra canonical variables. D generates spatial diffeomorphisms, hence DD gives D of the Lie bracket and DH gives H of the advected lapse. For HH put $W_j=N∂_jM-M∂_jN$ and $A^{ij}=p^{ij}+[(d-1)λ-1]P q^{ij}$. Only derivatives of the variation of R survive antisymmetrization. Contract the Hessian minus its trace of $N f_R$ with the momentum derivative $2M f_T(p_{ij}-λPq_{ij})$, exchange smearing functions and integrate by parts once. This gives

$$\{H[N],H[M]\}=2∫W_j[f_T f_R ∇_i A^{ij}+A^{ij}(f_R ∂_i f_T-f_T ∂_i f_R)].$$

Demand $D[q^{-1}W]=-2∫W_j∇_i p^{ij}$ for arbitrary smearing functions. At a generic point in an orthonormal eigenbasis for p, off-diagonal momentum derivatives change its divergence independently of trace and T gradients. Thus $f_T f_R=-1$. Diagonal derivatives at distinct eigenvalues can change the trace gradient keeping T fixed and the divergence unchanged (vary two transverse diagonals). Thus $λ=1/(d-1)$. The independent gradients of T and R now force the ratio of the two partials to be constant. On a connected regular domain the result is

$$f=aT-R/a+c.$$

This is a restricted consistency test in the tradition of [Gomes and Shyam](https://arxiv.org/abs/1608.08236), with a specified algebra. In three spatial dimensions six canonical pairs less four independent first-class generators leave two local configuration degrees of freedom at regular points. This continuum count does not demonstrate propagating tensor modes in a finite exchange network.

`brackets.py` evaluates all three smeared identities on nonconstant off-shell three-torus fields. It uses centered stencils and complex directional differentiation with continuum Lie variations. At 16³ and 32³ the absolute HH errors are 0.000978 and 0.000263. At 32³ changing λ to 0.4 or adding 0.3 T² gives errors +0.0461 and −0.0362. One probe is a regression check. A finite stencil need not obey the exact algebra.

On a time-symmetric slice with c=0, minimal energy density ρ, and $q=dr^2/F+r^2dΩ^2$, the scalar constraint is $R=aρ$. The warped product gives $R=2[r(1-F)]'/r^2$. With regular centre and $m'=4πr^2ρ$, integration gives $1-F=am/(8πr)$. The capacity in $F=1-m/C$ is therefore $C=8πr/a=r/(2G)$ after identifying $a=16πG$. Neither a nor c was fixed by closure. Setting G=1 is a unit choice. **A derivation of G from microscopic exchanges is still missing.**

## Horizon-penetrating continuation of the radial Hamiltonian

Use geometrized units and the magnetic spherical Yang–Mills sector. See [Choptuik, Hirschmann and Marsa](https://arxiv.org/abs/gr-qc/9903081) for existing collapse work. The following test takes the mass law and a continuum geometric reconstruction as inputs. It tests local trapping after the polar coordinate breakdown.

Let $u=2m/r$, b be one inside the cut, cosine-tapered to zero over one unit, and $F=(1-u)/(1-b^2u^2)$ with regular branch $1/(1+u)$ at b=1. Here F is the inverse spatial radial coefficient, while $g^{rr}=1-u$. Use

$$ds^2=-S^2Fdt^2+F^{-1}(dr+SFbu\,dt)^2+r^2dΩ^2.$$

For $x=w'$ and canonical momentum 2p the radial constraint and endpoint sensitivity are

$$m'=K+V,\quad K=F(p^2+x^2+2bupx),\quad V=(1-w^2)^2/(2r^2),\quad (\log S)'=-∂_m K.$$

One check is the spherical mass identity $m'=4πr^2(-T^t_t)$ with the magnetic stress normalized to absorb the gauge and gravitational couplings. The normal energy contributes $F(p^2+x^2)+V$ and shift times momentum contributes $2Fbu px$. Equivalently the two characteristic squares $(p±x)^2/2$ have weights $(1-u)/(1∓bu)$. Vary the endpoint mass at fixed inner mass by the integrating factor S with S(24)=1. Hamilton's equations give

$$w_t=SF(p+bux),\qquad p_t=[SF(x+bup)]'+Sw(1-w^2)/r^2.$$

Differentiating the spatial constraint in time, using these equations and the centre condition gives $m_t=2SF^2(p+bux)(x+bup)$. The code monitors this flux away from the inner boundary, where it becomes boundary data after excision. The radial null speeds are $SF(±1-bu)$ and the expansions of the unit normal plus/minus the unit radial vector have product $-4(1-u)/r^2$. Thus at u>1 in the regular patch both future expansions are negative. At the outer marginal sphere $\dot r_H=2m_t/(1-2m')$ when the denominator is positive. There $m_t=S(p+x)^2/2≥0$.

Initial data are $w=1-A\exp[-(r-8)^2]$, p=x, with vacuum endpoints. Use midpoint spatial mass propagation, backward lapse integration, centered differences, RK4 and fourth-difference damping. Excise at peak u once it exceeds 1.2, retain a fixed inner radius with one-sided derivatives, and stop on loss of outflow. The taper must stay outside trapping. The wall at 24 and finite end time limit interpretation. `area_balance` stores the integrated **radius** rate minus the radius difference over sampled times strictly between 11 and 15.

| intervals | first sampled crossing bracket | outer radius at 16 | max relative mass drift | peak flux defect |
|---:|---:|---:|---:|---:|
|384|10.422–10.438|1.126859|0.01492|0.04184|
|768|10.328–10.336|1.142640|0.00363|0.01106|
|1536|10.301–10.313|1.146220|0.000872|0.002566|
|3072|10.303–10.313|1.147126|0.000211|0.000594|

For A=0.5 the sampled trapped region persists through t=16. Finest radius balance residual is 4.38e-5. At 1536 changing the excision threshold to 1.3 changes the final radius by 0.000015. Changing the cut from 3 to 2 shifts coordinate crossing time by about 0.67 and final radius by 0.000264. Halving the 768 time step changes final radius by less than 2e-9. A=0.3 at 768 shows no crossing through 16. `independent.py` instead iterates a cumulative midpoint constraint up to u>1.2 on two grids. It shares the evolution equations and does not test excision. A trapped surface in this reduced model does not establish a global event horizon or derive the matter law from qubits.
