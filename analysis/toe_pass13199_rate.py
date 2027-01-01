"""Pass 13199 G: size of the remaining proton coupling in the paired class.  one of the three Q must be the heavy doublet, so it reaches the proton only through the small heavy part of the light quarks (V_ts = .042 in s, V_td = .0086 in d).
 bound: kappa_eff / 1.2e16 GeV times the partner loop; usual limit 1e-7 / M_P at partners and gauginos of 1 TeV, scaling m_scalar^2 / m_gaugino.  the factor (5 / tan beta)^2 used in pass 13198 belongs to exchange of triplets with Yukawa couplings and is wrong for this gaugino loop; it is removed here."""
import json
import numpy as np
MP, M = 2.4e18, 1.2e16; lim = lambda ms, mg: 1e-7 * M / MP * (ms / 1e3) ** 2 / (mg / 1e3); need = lambda k, mg: 1e3 * (k * (mg / 1e3) / (1e-7 * M / MP)) ** .5; need_eq = lambda k: 1e3 * k / (1e-7 * M / MP)
if __name__ == "__main__":
    o = dict(rows=[dict(kappa=k, mixing=e, scalar_for_1TeV_gaugino=float(need(k * e, 1e3)), scalar_if_gaugino_equal=float(need_eq(k * e))) for k in (1, .1, .01) for e in (1, .042, .0086)]); print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13199_rate.json", "w"), indent=1)
