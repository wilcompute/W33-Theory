# Reciprocal nonuniform matter and the mixed-loop gate

This is supplied plane-symmetric canonical Einstein gravity with nonlinear scalar matter. It is a continuum closure benchmark and a sharp counterexample to relying on a lapse loop alone, not a derivation from W33. Run `python replay.py` (NumPy). The sampled initial profiles are off-shell; the identities hold there, while these data are not offered as exact GR initial data solving the constraints. `results.txt` is the frozen stdout.

## Canonical benchmark

Use periodic x and unit transverse coordinate area, with spatial metric diag(a²,b²,b²), a,b>0, and 16πG=1. Let (a,A),(b,B),(φ,p) be the canonical pairs. After reducing the usual ADM kinetic contraction and integrating by parts, the normal smearing is

    H_g[N] = ∫ [N(a A²/(8b²) − AB/(4b) − 2b'²/a) − 4N'b b'/a] dx
    D[v] = ∫ v(B b' − a A' + p φ') dx.

For a matter Lagrangian P=P(X,φ), put s=φ'/a, X=(v_n²−s²)/2 and solve p=ab² P_X v_n for normal velocity v_n on an invertible branch. The matter term is H_m[N]=∫N(pv_n−ab²P)dx. Its contributions to the gravitational momentum equations are **+N b²(P+P_X s²)** and **+2NabP**, without setting matter homogeneity. Since the Legendre transform holds p fixed, v_n derivatives cancel when taking these variations. On the reverse channel both a and b enter the scalar equation, carrying nonuniform geometric feedback.

Write W=NM'−MN'. In the gravitational H–H bracket only lapse-derivative curvature terms survive antisymmetrizing. If f_a=aA/(4b²)−B/(4b), f_b=−A/(4b) are the unsmeared momentum derivatives, the resulting integrand after integration by parts is W[(C f_b)'−F f_a−G f_b], where F=4bb'/a², G=4(b'/a−ba'/a²), C=4b/a. Substitution gives W(Bb'−aA')/a². Mixed H_g–H_m terms cancel because H_m has no gravitational momenta or spatial metric derivatives, while the gravitational momentum derivatives carry only undifferentiated lapses. In the scalar bracket the only surviving derivative coefficient is W v_n (b²P_X s)=W pφ'/a². Thus {H[N],H[M]}=D[W/a²] without tuning P. The flow on A includes +2(W/a²)(Bb'−aA'+pφ')/a, from differentiating the metric-dependent smearing. Simply freezing that shift when implementing the flow yields the wrong off-shell momenta.

## Exact falsifier: arbitrary ultralocal configuration potentials are invisible to H–H

Add ∫N U(a,b,φ)dx with no derivatives or momenta. Every H–H contribution from U cancels because it has undifferentiated lapses and pairs only with undifferentiated momentum variations. This proves that even a reciprocal but spatially noncovariant stress can pass the entire continuum H–H generator and its leading canonical loop.

The mixed H–D test filters out these false positives. Under spatial shift v, a varies as (va)' whereas b,φ vary as v b',vφ'. The local potential varies as vU' + v' a U_a, and hence

    {H[N],D[v]} = −H[v N'] + ∫ N v' (a U_a − U) dx.

Thus mixed closure for all smearing profiles and all fields forces U=a F(b,φ) in this ultralocal configuration-only class; the lapse loop did not constrain U at all. In particular U=η b²φ⁴ is not a longitudinal density, giving anomaly −η∫N v'b²φ⁴, while U=η ab²φ⁴ has no anomaly. This does not select a particular covariant stress or derive Einstein gravity.

## Held-out numerical discriminator

Use periodic centered differences and the canonical gradients of the discretized Hamiltonian. The replay checks both Poisson brackets and the leading two-order flow difference by centered directional differentiation of the full vector fields; it is not a large-time integration. The held-out matter law is P=X+.22X²−.15φ⁴. Across 32→512 cells the normal-loop relative defect falls from 5.91% to .0279% (second order); omitting reciprocal matter stress instead plateaus at 11.96%, and freezing the tangential shift when taking its canonical derivative plateaus at 29.48%. These are RMS six-field errors for the fixed profiles in the replay, not general uniform error bounds.

Adding U=.37 b²φ⁴ leaves the normal-loop error unchanged, and the H–H bracket residual is still −6.8231e−6 at 512 cells. But its mixed H–D bracket defect is −.0693363 versus the anomaly prediction −.0693573 (centered-grid differences account for the remaining discrepancy). The uncorrected mixed-loop vector error is 5.099%; including the explicit anomaly brings it to .03390%. The matched covariant control's mixed-loop error is .03160%. Thus reducing lattice error in a lapse–lapse benchmark is insufficient to certify refoliation consistency.

Canonical background: [Teitelboim, path independence and the deformation algebra](https://doi.org/10.1016/0003-4916(73)90096-1).
