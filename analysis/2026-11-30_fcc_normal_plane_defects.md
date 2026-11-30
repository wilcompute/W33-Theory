# Edge confinement and intersecting FCC planes in spin-2 normal space

The [spin-normal heat calculation](2026-11-30_fcc_spin_normal_heat.md) takes a future unit normal on curvature-minus-one $H^3$ and a spin-2 STF tensor in its tangent space. Its holomorphic plane Landau subspace has the exact radial rough Laplacian $-\partial_r^2+3$ after multiplying the field by the volume factor $\cosh r$. Here an attractive plane perturbation produces a positive-weight pole in that subspace. At intersections, the same attraction can drive the collective generator below zero even while its isolated-plane pole remains positive. The perturbation strength is supplied as a model parameter.

## Single-plane boundary response

Let $\Sigma_e=\{n\cdot e=0\}$ for a unit spacelike vector $e$. On the full STF bundle use the quadratic form

$$
q_g(F)=\|\nabla F\|^2-g\sum_e\|\Pi_e F|_{\Sigma_e}\|^2_{L^2(\Sigma_e)} .
$$

For each plane, $\Pi_e$ is either the identity or the combined projector onto the two charges of magnitude two about its normal. The projectors are covariant under joint Lorentz transformations of the data. Fermi coordinates and the one-dimensional trace bound below make this a closed lower bounded form on $H^1$. The general framework is that of hypersurface delta interactions. The separated calculation below, including the noncompact plane, follows directly from the radial jump. [Behrndt, Langer and Lotoreichik, hypersurface delta interactions](https://arxiv.org/abs/1210.4709)

On the protected Landau subspace the perturbation is $-g\delta(r)$ for either projector choice. A continuous radial field satisfies $u'(0^+)-u'(0^-)=-g u(0)$. The plane-to-plane response of $L_g-z$ on that subspace is

$$
G_g(z)=\frac{1}{2\sqrt{3-z}-g},
$$

with the root positive for real $z<3$. This follows by solving the bulk equation on two half-lines and adding their outgoing Dirichlet-to-Neumann values. For $g>0$, the normalized bound profile is $\sqrt{\kappa}\exp(-\kappa|r|)$ with $\kappa=g/2$. The pole at $E_0=3-g^2/4$ has positive spectral weight $\kappa$ in the convention $\kappa/(E_0-z)$. It is an exact full-bundle eigenfield on the single plane when multiplied by an $L^2$ plane Landau section and divided by $\cosh r$. The spectral bottom across all other sectors is a separate question.

For $E>3$ the plane spectral density is $2\sqrt{E-3}/[\pi(g^2+4(E-3))]$. The replay integrates the pole and continuum contributions against the resolvent and the heat weight. At $g=2\sqrt 3$, $G_g(-\omega^2)^{-1}=\omega^2/\sqrt 3+O(\omega^4)$ at small real $\omega$. This is a Euclidean-frequency expansion of a normal-space boundary response. The time and source variables of a spacetime Regge propagator have yet to be derived from it.

## Crossings lower the energy, including with helicity projection

Use the exactly bound state on one plane as a trial field for the operator on all planes. Its Landau factor is the normalized spin-two coherent section centered at the common rest normal. If $d$ is its base distance to the center, its intrinsic norm density is $[3/(4\pi)]\cosh^{-8}(d/2)$. This integrates to one on the plane. Its radial norm density is $\kappa e^{-2\kappa |r|}/\cosh^2 r$ with respect to ambient volume.

Let the acute unoriented angle between the plane normals be $\theta\in[0,\pi/2]$. Take Fermi coordinates $u,v$ inside the new plane around the common geodesic, with area $\cosh v\,du\,dv$. The point's time component is $\cosh v\cosh u$. Its signed distance $r$ from the old plane and the base distance $d$ of its foot satisfy

$$
\sinh r=\sin\theta\,\sinh v,\qquad
\cosh d=\frac{\cosh v\cosh u}{\cosh r}.
$$

Write $I_\theta(\kappa)$ for the integral of the trial norm density over the new plane. At a right angle $r=v$ and $d=|u|$. The two integrals separate, giving the following expression in the digamma function $\psi$:

$$
I_{\pi/2}(\kappa)=\frac{48\kappa}{35\pi}
\left[\psi(\kappa/2+3/4)-\psi(\kappa/2+1/4)\right].
$$

For a projected defect, use $I_\theta^{\rm proj}$ with the extra factor $[1+6c^2+c^4]/8$ inside the integral, where $c=\cos\theta/\cosh r$. In fact, $c$ is the angle cosine between the transported original polarization axis and the new one. The transported axis is $(e+(n\cdot e)n)/\cosh r$, and the new plane normal lies in $T_nH^3$. The projection of a spin-2 circular vector onto both extreme charges has squared norm $((1+c)/2)^4+((1-c)/2)^4$, by pairing the two symmetric tensor factors. At a right angle the projected trace is exactly $I_{\pi/2}/8$.

The variational energy is $E_0-g\sum_{\rm other\ planes}I_\theta$, with the projected traces used for the projected operator. Any other plane with nonzero trace lowers the trial energy. One FCC plane meets one of the other nearest-direction planes at a right angle and four at acute angle $\pi/3$.

- Two perpendicular unprojected planes at $g=3$ have spectral infimum at most $0.75-3I_{\pi/2}(1.5)=-0.455579759\ldots$.
- The six unprojected planes have a simple analytic negative upper bound at $g=2$. For $\kappa\ge1$, write $C=\cosh v\cosh u$ and $a=\cosh|r|$. The $r$-dependent integrand is proportional to $e^{-2\kappa|r|}a^2/(a+C)^4$. Its logarithmic derivative in $|r|$ is at most $2-2\kappa$, so $I_\theta\ge I_{\pi/2}$. At $g=2$ this gives $2-10[48/(35\pi)](4-\pi)=-1.747285185\ldots$.
- With all six defects restricted to their own extreme-helicity projectors, $I_\theta^{\rm proj}\ge I_\theta/8$. At $g=3$ this still gives the analytic upper bound $0.75-(15/8)I_{\pi/2}(1.5)=-0.003487349\ldots$. The inequalities $\pi<22/7$ and $\log 2<0.6932$ suffice to certify its sign with rational arithmetic. Full angular quadrature sharpens the trial value to $-1.006429675\ldots$.

The centered trial expectations cross zero numerically at $g\approx1.39530$ for the unprojected model and $g\approx2.52172$ for the projected model. They give variational upper estimates on the first instability couplings. The calculation allows bands at the crossings because their common geodesics are noncompact. Negative spectrum produces amplification in the normal heat operator and obstructs interpreting it as a contraction with the unperturbed zero of energy.

For comparison, a sufficient nonnegative region follows from a trace bound. For unit $\|F\|$, put $A=\|\nabla F\|^2\ge3$ using the full spin-2 normal-space spectrum. In coordinates for any plane, $V=\cosh r\,F$ has $\|\partial_r V\|^2=\|\nabla_r F\|^2-1\le A-1$. On the line the two half-line derivative identities and Cauchy–Schwarz give $\|V(0)\|^2\le\|V\|\|\partial_r V\|$. Thus $q_g(F)\ge A-gN\sqrt{A-1}$ for $N$ planes. With $N=6$ this is nonnegative through $g=3/(6\sqrt2)$ since $A/\sqrt{A-1}$ increases for $A\ge3$. This bound also applies with the helicity projectors.

## The same coupling binds other integer spins

The exact radial lift extends from quadratic differentials to holomorphic differentials of degree $j$ for each integer $j\ge1$. In an orthonormal upper half-plane frame the top-weight tensor is $y^j f(x+iy)(1,i,0)^{\otimes j}$. Its intrinsic energy is $j$, by the magnetic Cauchy–Riemann condition. Its first-order bending term vanishes by the same condition. The sum of the two bending generator squares acts with negative sign and magnitude $j(j+1)-j^2=j$. Consequently $j\operatorname{sech}^2r+j\tanh^2r=j$, and radial unweighting again adds one. This extends the hyperbolic Landau construction in the FCC normal geometry. [Comtet, *On the Landau Levels on the Hyperbolic Plane*](https://doi.org/10.1016/0003-4916(87)90098-4)

A spin-independent attractive defect gives the pole $j+1-g^2/4$ on every such protected subspace. At the coupling for a zero spin-2 pole on a single plane, the spin-1 pole is already at $-1$ if that bundle and coupling are present. A successful gravity model needs both a dynamical choice of the tensor sector and a collective stability test. The normal-space calculation supplies quantitative checks for either choice.

Run the [Python replay](toe_20261130_fcc_normal_plane_defects.py) to reproduce the [certificate](../data/toe_20261130_fcc_normal_plane_defects.json).
