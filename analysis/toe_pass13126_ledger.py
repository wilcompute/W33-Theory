"""Pass 13126d: could the heat of written records be the dark energy?  Balance rule with energy leaking from matter: the leak adds up as energy of empty space (unimodular form, Josset et al. 2016).
N records per baryon at redshift z cost N kT(z) ln 2 each.  Also: bits on the cosmic horizon."""
import json, math
K, T0, NB, RHO = 8.617e-5, 2.725, .25, 3.35e9                     # eV/K, K, baryons per m^3, dark energy eV per m^3
need = {str(z): RHO / (NB * K * T0 * math.log(2) * (1 + z)**4) for z in (0, 10, 1100, 3000, 10**4, 4 * 10**8, 10**9)}
out = dict(records_per_baryon_that_give_dark_energy=need, horizon_bits=math.pi * (1.6e26 / 1.616e-35)**2 / math.log(2))
json.dump(out, open("data/toe_pass13126_ledger.json", "w"), indent=1); print(out)
