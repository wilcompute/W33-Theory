# papers/toe: the main paper

One paper that carries the programme's central argument. It is **not** a finished theory of everything, and it says so.

- `toe.tex`, `toe.pdf`: the paper.
- `claims.json`: every claim with its status, evidence file and what would refute it. The table in the paper is generated from it.
- `figures.py`: figures, drawn only from committed data.
- `build.py`: checks the ledger, draws the figures, compiles. Run `py -3 papers/toe/build.py`.

## Rules

1. Nothing enters the text without a line in `claims.json` and an evidence file. The build fails otherwise.
2. Status words mean what Section 1 of the paper says. Upgrade a claim only with new evidence.
3. A withdrawn claim stays in the ledger.
4. Side results go to the other papers, not here.

## Gates before the paper may be called a theory of everything

| gate | what must exist | now |
|---|---|---|
| 1 one spectrum | couplings and flavour use the same particle content | flavour kept, hypercharge link dropped (v0.2); ordinary SO(10) unification works with two moderate thresholds (v0.3); the common value is unexplained |
| 2 origin of S | partner matrix computed from a geometry, including its diagonal | partly: Tian-Yau with three line bundles is out, with its tangent bundle it gives the right form for D and leptons (v0.3); data require up masses ~ S^-1, which the induced Higgs there does not give (v0.5): an up-type partner or another n = 1 source is needed; B-L flux along a root gives exactly three, and the fit works with them (v0.6), but in another geometry; elliptic surfaces give them masses without the right ratios, and the Tian-Yau couplings contain no large hierarchy (v0.7); loops spread the vacuum values but not the partner masses, and shared fibres give M_D/M_U = 1/2, which is excluded (v0.8); the required 1e-4 is the square of the bottom/top suppression, and mirrors do not rescue the loop mechanism (v0.9); one driving field with a Z6 symmetry forces nearly equal steps but not their size (v0.10), and a further Z3 separates down- from up-type partners (v0.13); steps open, loop mechanism for vacuum values proposed |
| 3 vacuum | one stabilised vacuum with quantised coefficients | open; last candidate withdrawn |
| 4 gravity | Einstein's equations from the microscopic rule, with the right coefficient | open; benchmarks and no-go results only; size of Newton's constant right in order of magnitude by a known relation (v0.10) |
| 5 blind test | one number predicted before it is measured, then confirmed | waiting: gamma, delta_CP, m_u/m_c |

## Before submission

- [x] Author: Wil Dahn
- [ ] Acknowledgements
- [ ] Referee-style read by someone outside the project
- [x] Two-loop running in the flavour fit (gauge, QCD, Yukawa and mixed terms, main fit, v0.16; quartic couplings neglected)
- [ ] Novelty check of the theorems in Sections 4 and 6 against the literature
