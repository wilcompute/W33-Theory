# Multiple cutoff channels and the on-shell limit of the FCC quartic completion

The [preceding Einstein cubic calculation](2026-12-01_fcc_einstein_cubic.md) restored a crossed-cutoff quartic Ward identity by eliminating one discarded spacelike continuum graviton and keeping its induced gauge transformation. Here the mechanism works channel by channel, for both fully discarded and partially retained channels. An exact scattering kinematic example and a positive high graviton pole show why the same reduction cannot be a regular contact action for all protected-band inputs.

## Channel-by-channel off-shell completion

Take all four external momenta in the unit-weight chart. For each pair channel \(t=k+p_i\), where \(k\) is the displacement momentum, let \(w=f(t)\) be the single-leg cutoff weight. The product of the two cubic weights is \(w^2\). The usual continuum contribution missing from the naive quartic Ward identity therefore has weight \(1-w^2\). For an off-shell channel choose a fixed gauge complement \(P\) and solve the continuum high-mode equation there,

$$
h_{j\ell}^{\rm high}=-(P K_{\rm FP}(t)P)^{-1}P J_{j\ell}.
$$

The contact variation is the cubic with the linear gauge leg, the remaining low leg, and the high response. The quadratic-action variation from the induced low transformation has two parts: the low projection of the Lie derivative on \(h_{j\ell}^{\rm high}\), and the compensation that keeps the eliminated field inside its gauge slice. Their sum is the missing unfiltered channel variation by the off-shell cubic Noether identity. Multiplying that restoration by \(1-w^2\) and summing over the three pairings proves the identity whenever the chosen high inverses exist. This is a tree-level construction with supplied continuum high propagators. It is independent of whether a mode-elimination prescription for the full FCC lattice would yield those propagators. [Deser, *Self-Interaction and Gauge Invariance*](https://arxiv.org/abs/gr-qc/0411023)

The first control discards two channels simultaneously. Their continuum \(t^2\) values are approximately \(-17.958\) and \(1.212\), one timelike and one spacelike, both off shell. The naive residual is \(5.998\), the contact variations alone reduce it to \(1.470\), and the induced transformations reduce it further to \(2.9\times10^{-12}\). The second control keeps \(1/64\) of one channel. Its naive residual \(0.5134\) goes to \(2.0\times10^{-13}\) after the complementary contact and transformation. These are contractions of the actual polarized Einstein cubic and quartic expressions, with arbitrary off-shell tensor polarizations in the tested configurations.

## A protected-band pair can produce an on-shell high recoil

Use the [smooth FCC dispersion](2026-12-01_fcc_smooth_exact_cone.md). The incoming spatial covectors

$$
p_1=(0.75,0.08,-0.08),\qquad
p_2=(0.75,-0.08,0.08)
$$

are both in the protected cubic region. Look for outgoing covectors \(x e_1\) and \((1.5-x)e_1\). Continuity of the dispersion and the energy equation give a physical lattice solution with \(x=1.52959049\ldots\). The second leg remains protected and the first has zero cubic filter weight. No Umklapp is involved. For comparison, the continuum solution has \(x=1.51129276\ldots\), with nonzero gravitational scalar exchange factor \(su/t+st/u+tu/s=0.1152\). Thus removing the outgoing high branch is an interaction assumption. It is not a kinematic conservation law for the underlying dispersion.

## The discarded graviton still carries a genuine pole

At \(p_s=(1.3,0,0)\), the FCC cubic filter is zero but the free tensor poles remain, at positive phase \(0.14042448\ldots\) and its negative. The replay inverts the full edge quadratic action on a gauge complement and uses two conserved transverse stress probes from the simplex source construction. At detunings \(\pm5\times10^{-5}\), multiplying the source response by the phase detuning gives positive eigenvalues approaching \(0.06283\) and \(0.06595\). This is a rank-two propagating pole in a discarded mode, not a shape variable or a gauge singularity.

Consequently elimination in a theory where that high mode has a nonzero physical coupling produces a pole in the effective kernel. With retarded boundary conditions the high oscillator propagates an impulse for arbitrarily many time steps through the factor \(\sin(n\theta)/\sin\theta\) for \(n\ge1\). Regular instantaneous quartic terms cannot represent that contribution. One must keep the high states, retain the appropriate energy-dependent exchange and boundary conditions, or impose an exact selection rule that removes their physical residues. The stress probe certifies the free pole. It does not assert that the supplied compactly supported cubic already couples to it.

The [replay](toe_20261201_fcc_cutoff_channel_completion.py) reproduces the [quartic, kinematic and high-pole certificate](../data/toe_20261201_fcc_cutoff_channel_completion.json).
