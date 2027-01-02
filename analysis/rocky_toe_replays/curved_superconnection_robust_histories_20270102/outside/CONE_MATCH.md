# Cross-front supplement: two internally derived cones are not yet a common physical cone

The main mass packet constructs a genuine nonflat reciprocal joint differential and the main gauge packet gives a controlled sequential large-spin limit from heavy-charge microscopic exchange. It is tempting to combine these and the earlier dimer regulator immediately into a common relativistic cone. This exact leading-scale comparison shows why that does not follow.

On the same supplied lattice spacing and with the same primitive t, strong scale Delta, use the earlier native massless dimer target with slope two. The exact uniform dimer branch derivative at its zero is

    c_f = 2 t³/(Delta²+t²).

The new microscopic charged spin-S sequential limit has leading speed

    c_gamma = sqrt(10)(48/49) S² t³/Delta².

Their ratio in the respective stated controls is

    c_gamma/c_f = [sqrt(10)(48/49)/2] S² [1+(t/Delta)²].

For the controlled gauge scaling t/Delta=S^{-p}, 4/3<p<2, this diverges as S². Both physical speeds tend to zero in these units, but their ratio is not one. A mere common rescaling of time or space cannot repair the ratio. This excludes the naive identification of the primitive exchange amplitudes and geometry of these two specific approximations; it is not a general impossibility for a unified microscopic law.

If the dimer hopping t_m is allowed to be independently enhanced, exact matching to the leading gauge cone requires

    t_m/t_g ∼ [sqrt(10)(48/49)/2]^(1/3) S^(2/3).

This can still be weak hopping for the gauge scaling window. But it requires a nontrivial derived enhancement (e.g. a coherent multiplicity or different physical hopping representation), not an independent parameter chosen to match c. Alternatively different physical spacings of the same ratio would have to be justified, rather than assumed as a shared metric.

There is a second cross-front consequence. In the curved joint supercharge let the ordinary gauge energy scale g be proportional to the emergent photon scale S²t_g³/Delta², and let epsilon be the actual representative positive cubic dimer gap. The compulsory curvature correction has strength proportional to g/sqrt(epsilon); its corresponding stiffness scale divided by g is proportional to g/epsilon. With the same primitive t this relative stiffness grows as S², even if the absolute coupling can decrease. Under the required matter enhancement epsilon~g, all these scales can be comparable. Thus the newly derived photon speed and supercharge correction select a concrete shared scaling requirement. It does not remove the exact parity pairing or produce a physical common cone.

Run `OPENBLAS_NUM_THREADS=1 python cone_match.py` for 32 finite scale comparisons in Delta=1 units with four exponents and eight spin values (multiples of seven). The script compares analytic dimer slope and the leading gauge formula, solves for the hopping ratio via monotone root finding, and checks a stable cubic gap against a direct matrix eigenvalue. At S=896,p=1.9 the speed ratio is about 1.24346e6, while matching needs a matter hopping about 107.53 times larger than primitive gauge hopping. This is a mathematical comparison of the controlled formulas, NOT a computed finite-S physical photon mass or experimental Lorentz violation. The main gauge and mass READMEs contain the full assumptions and primary literature.
