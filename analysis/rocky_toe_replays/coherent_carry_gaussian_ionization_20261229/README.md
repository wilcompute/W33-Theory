# Coherent carry and all-mode Gaussian ionization

Pass 2026-12-29 UTC / 2026-12-28 EST. Baseline 057152fa (Life v0.19); incoming parallel Pass13125 reservation 73a30e74 has identical tree at intake, preserved. Research goal: derive actual information transformations and coupled physical response rather than infer physics from matching counts.

| Research | Evidence | Standalone entry point |
|---|---|---|
| Full cyclic Hensel-code digit factorization; exact 7/9 local-lift bound; nonsplit carry and entangling cubic phase | [carry](carry.md), [census](carry.json), [gate details](digit_gates.json) | `python carry.py`, `python digit_gates.py` |
| GHZ magic extraction, deterministic encoded injection, higher-digit random walk and eight-input phase filter | [control](control.md) | `node control.js` |
| All-slot local event eligibility, active width versus coherent support, semaphore transfer and closed memory accounting | [temporal](temporal.md) | `node temporal.js` |
| Nonlinear spatial holonomy regulator, finite constraint anomaly, smooth convergence and one tensor polarization | [gravity](gravity.md) | `node gravity.js` |
| Infinite all-mode noncompact Gaussian opposite-charge ionization theorem, cluster limit, infrared control and weak attraction bound | [photon](photon.md) | `node photon.mjs`, `node photon.ir.mjs` |
| Exact shared rail collision capture and finite storage boundary | [quiet](quiet.md) | `node quiet.js` |
| Full reachable quantum population graph with competing parents and finite capture fuel; paired controls | [ecology](ecology.md) | `node ecology.js` |

All nine executable entry points were independently replayed on cloud. The root replay fixed an IR quadrature JavaScript wrapper error (explicitly pass delta instead of allowing Array.map to pass index and array as optional quadrature dimensions) and verified all numerical ratios against the stored certificate. The exact all-mode theorem is analytic, not a numerical calculation of the infinite Fock state. The ecology transcript is compact JSON retaining all numerical values. No repository-wide CI or hardware test. Literature provenance and model scopes are in each report.

The central physical result is E2 < Sigma=2E1 for opposite distinguishable charges with fixed number, all noncompact Gaussian modes, specified Peierls exchange and fixed positive photon parameters. Relative minimizing sequences are tight. This is an actual ionization threshold, not finite-box negative energy, not a fixed-total-P mass pole, and not a derivation of the compact finite-spin microscopic gauge phase. The weak-coupling bound is conservative and asymptotic. Equal-sign full-field binding or absence, chiral relativistic matter, mass renormalization and compact convergence remain open.

The central information result is the coherent full-code digit factorization via a shared carry, over cyclic rings rather than finite fields, and a cubic non-Clifford digit interaction. The restricted local phase-lift no-go is not a general local-unitary obstruction; the bare carry phase fault is undetected, and the separate RM filter is ideal phase-only verification, not noisy FT.

## Five next investigations
1. Extend Gaussian binding to a compact rotor or finite-spin gauge sequence with uniform-in-volume spectral/form control and finite matter masses; derive localization and neutral mobile dispersion.
2. Protect the full coherent carry bus via encoded or verified ancillas and phase-only filters; compile non-Clifford digit gates and quantify full correlated circuit-level error and resource costs.
3. Construct a discrete curvature action with an exact constraint algebra using embeddable simplices or metric-adapted shifts, then derive both physical tensor polarizations and signed moving-source response from the same exchange.
4. Derive counter-dependent scheduling/eligibility from the interaction itself, rather than engineered spin-transfer coefficients, while making persistent payload and unrecycled history costs explicit.
5. Grow quantum reproduction beyond five sites using local fuel and shared rail, test finite memory recycling and emergence of conversion grammar, not only supplied gates.
