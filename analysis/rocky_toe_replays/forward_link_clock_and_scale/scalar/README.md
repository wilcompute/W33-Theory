# Common mass scaling is not quantum protection; a compensator Ward identity is

This sharpens the previous dynamical-scalar soft-charge test. Two stable matter species have separate number symmetries, masses M_i(χ)=m_i A(χ), and positive light mediator mass μ(χ) below both probe masses. The scalar background can be held by a source. Its kinetic term is K(χ)(∂χ)^2/2, K>0; the same local canonically normalized scalar s sees ds/dχ=√K. Here and below charge means the static soft response ∂_s log(M_1^pole/M_2^pole) at a fixed background, not emission of an on-shell massive scalar at zero energy. No graviton is quantized.

## Nonanalytic answer and a kinetic criterion

The heavy-probe self-energy from one light scalar was +μ g_i²/(8π) at leading nonanalytic order in μ²; the local canonically normalized vertex is g_i=∂_s M_i=m_i A'/√K. Hence its contribution to the mass ratio is

    δ log(M_1^pole/M_2^pole) = (m_1−m_2) μ A'^2/(8π K A)

and its contribution to the difference of normalized soft charges is ∂_s of this result. In particular, imposing common scaling μ=κA only reduces the right side to κ(m_1−m_2) A'^2/(8πK). This term remains non-universal unless A'^2/K is locally constant in background space (assuming unequal masses and κ>0). On a nonstationary interval, that condition means A is affine in canonical field distance. The criterion is invariant under smooth scalar coordinate changes with the physical kinetic normalization transformed accordingly.

- Counterexample: K=1, A=e^(aχ), μ=κA. The linear-μ contribution to the split is 2a³ μ(M_1−M_2)/(8π), **twice** the value with μ held fixed at that background. The full subtracted two-Yukawa-vertex graph gives 8.61767320070509e−8 for a=.1, m=(2,1), κ=.001 and χ=.4, compared with 8.62052458039971e−8 from the leading term. The exponential seagull is normalized by M_i and common between species, so it cancels at this order. As before, analytic hard matching terms are not fixed.
- Positive control: K=1, A=χ for χ>0, so M_i=c_iχ, μ=κχ and g_i=c_i. A homogeneous scalar potential V=κ²χ⁴/12 gives that curvature for the same canonical scalar. The mass-subtracted two-vertex graph divided by the probe mass depends only on κ/c_i and c_i². It can shift the ratio by a constant, but its charge difference vanishes exactly, not just at leading linear order in μ. The seagull vanishes. The same control in another scalar coordinate has K proportional to A'^2.

## Quantum scale Ward versus changing a subtraction label

For the canonical linear control, assume the renormalized theory and matching obey an **exact dilatation Ward identity**, χ is the sole dimensional order parameter, and any homogeneous fixing source is transformed with its scaling dimension. Then changing χ→tχ and all energies by t yields covariant pole positions: M_i^pole(tχ)=t M_i^pole(χ). Any overall field anomalous rescalings of the inverse two-point functions do not move their poles. Consequently pole mass ratios are independent of χ, and the normalized static soft difference vanishes to all orders under these assumptions. This Ward implication is not an existence proof of an exact anomaly-free quantum theory or a stable spontaneously broken vacuum; in exact spontaneous breaking without external fixing the flat dilaton direction would instead be massless. Extra gravity scales, nontransforming sources, and dimensional transmutation violate the premises.

An explicit one-loop check contrasts two choices of hard matching. The finite on-shell two-vertex part after subtraction contains

    δ log M_i = c_i²/(16π²) ∫₀¹ (2−x)
                log{χ²[c_i² x² + κ²(1−x)]/Q²} dx .

Here Q is the subtraction scale and the derivative compares fixed microscopic parameters. With fixed Q the logarithm gives

    Δα_log = 3(c_1²−c_2²)/(16π²χ).

This is one source of a split from the quantum scale dependence, even though classical ratios and the nonanalytic threshold ratio are constant. With exact Ward-compatible compensator subtraction Q=zχ and appropriate matching, the dimensionless log is constant. In the numerical fixture c=(.06,.03), χ=2, κ=.001, the fixed-Q contribution is 2.56469246094667e−5 versus zero for the explicit co-scaling logarithm. Replacing Q by zχ while also running the original theory couplings does **not** remove a physical split: it redistributes it into running or finite matching. The compensator prescription may define different finite interactions, including operators from evanescent couplings, so the vanishing logarithmic contribution alone does not establish the Ward identity of a full model.

Replay `python scale_guard.py` (SymPy and mpmath). Primary context: [Nitti and Piazza, metricity and matter loops](https://arxiv.org/abs/1202.2105); [Ghilencea, manifestly scale-invariant subtraction and new interactions](https://arxiv.org/abs/1508.00595); [Ghilencea, quantum implications of scale-invariant regularisation](https://arxiv.org/abs/1712.06024). No experimental prediction, physical graviton loop, or W33 mechanism is implied.
