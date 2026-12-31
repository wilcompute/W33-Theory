# Causal exchange and quantum records
Base: Life v0.142, 74f4220be225c83d67e88eb7ddf8514d124d98eb; includes the incoming parallel Pass13168 reservation.
Eight standalone investigations: causality, clock, exchange, space, photon,
arithmetic, repair, exchange_outer. Read the Markdown reports for proofs, exact scopes,
references and open issues. Run `python verify.py` using NumPy, SciPy,
SymPy and mpmath. All simulations are finite mathematical comparators, not
an experimentally validated theory of everything.

Cross-platform validation: all eight experiments agree on Windows and Linux (exact or numerical tolerance). A local variable in the arithmetic verifier had accidentally overwritten the serialized mediator error bound with a floating-point Wilson residual; the analytic bound and proof were unchanged. The field now preserves the exact rational 404/207, and the corrected arithmetic replay passes on Windows. The replay runner also closes all subprocess streams before comparison to prevent Windows cleanup errors.
