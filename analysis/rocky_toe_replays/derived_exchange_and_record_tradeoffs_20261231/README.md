# Derived exchange and record tradeoffs
Base: 2458d2e6898a96241fe77c813a6cf5274da905dc (includes parallel Pass13167).
Eight independent proofs/computations: clock, exchange, space, photon,
arithmetic, control, monitor, repair. Each has the standalone Python
verifier, frozen JSON, and a derivation and assumptions in Markdown.
Run `python verify.py` using NumPy, SciPy and SymPy. Replays use isolated
temporary directories and compare exact integers and floating-point tolerance.
These are finite models, mathematical theorems and conditional mechanisms,
not an experimentally validated theory of everything.
