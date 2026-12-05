# Local Pascal order, fixed-detuning gauge response, and autonomous controls

Extends [20a6088](https://github.com/wilcompute/W33-Theory/commit/20a60882a80f5c1a63e752d07543846073f9f4e3) and retains the independent [Gaussian incidence code](https://github.com/wilcompute/W33-Theory/commit/7e40565). The 35-line incidence code, 105-edge genus-31 code, and 105-edge triangulated three-torus code are different systems.

| Front | Result | Scope boundary |
|---|---|---|
| [Local q-Pascal gluing](order/) | Eight bad orders are indistinguishable from every good order by additive symmetric consecutive-pair energies. Seven forbidden consecutive-triple classes select exactly the four good orders. | Frobenius forbids choosing a unique classical order equivariantly; the motif table is constructed. |
| [Correlated faults and noisy checks](noise/) | The square torus lowers the leading joint MAP failure coefficient by 5.45× at matched location rate and 33.43× at matched expected faults. Paired-only, one-round noise is cubic for Császár but no worse than quartic for the square. | Phenomenological check digit noise, ideal terminal closure. |
| [Physical outgoing syndrome](syndrome/) | 2,239,140 new single fault assignments. Repeated checks remove all harmful mixed-timing conflicts; the one-round comparator has 7,140. Late faults can still leave an invisible singleton. | Clean input per test, single listed fault, prior carrier gauge restriction. |
| [Time-independent neutral clock](clock/) | Exact endpoint transfer and coherent reset in all 688,128 mask/root/inlet inputs using a static, on-site/edge-local single-carrier Hamiltonian. | Supplied root, static layers and weights; not permanent capture or endogenous geometry selection. |
| [Fixed-detuning magnetic response](photons/) | Nonperturbative Gaussian domination of the Euclidean transverse correlator supplies a two-sided finite speed band with a uniform lower bound on normalized magnetic weight. | Finite speed band, not a sharp pole or a derived microscopic electromagnetic law. |

Extra: the simple rank-four adjacent-swap quantum model puts a uniform coherent state on the four protected orders after projection, with computed leading virtual tunneling matrix entries and a finite-coupling leakage bound. That is distinct from choosing one explicit order by fiat.

Focused replays only; not full repository CI.
