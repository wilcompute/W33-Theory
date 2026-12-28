"""Pass 13114, idea 4: how much room is left for a gravity that cannot entangle?

(a) Threshold of arXiv:2603.26075 eq. (26): entangling is proved if the measured force noise is below
    S_FF = 4 G hbar m^2/d^3, i.e. an acceleration noise S_aa = 4 G hbar/d^3, whatever the mass.
(b) Heating by that noise if it acts down to distance d: P/M = S_aa/2 per axis (one-sided spectrum: dE/dt = S_FF/(4m)).
All experimental inputs are quoted, not derived; sources in 'src'.
"""
import json, math
G, hb = 6.67430e-11, 1.054571817e-34
thr = lambda d: 4 * G * hb / d**3
EXP = [  # name, acceleration noise m/s^2/rtHz, separation used in the experiment (m), source
    ("LISA Pathfinder (2 kg cubes)", 1.74e-15, 0.376, "PRL 120, 061101"),
]
out = {"threshold_1mg_1mm_N2_per_Hz": thr(1e-3) * 1e-12, "paper_value": 2.8e-47}
assert abs(out["threshold_1mg_1mm_N2_per_Hz"] / 2.8e-47 - 1) < 0.02
rows = []
for n, a, d, src in EXP:
    rows.append(dict(name=n, S_aa=a * a, threshold=thr(d), orders_short=math.log10(a * a / thr(d)),
                     distance_at_which_this_noise_would_decide_m=(4 * G * hb / a**2)**(1 / 3), src=src))
out["experiments"] = rows
# smearing length: lower bounds quoted, upper from the no-smearing theorem combined with Newton tests
low = {"force noise, LISA Pathfinder": (4.01e-14, "arXiv:1606.03637"), "heat flow of Neptune": (3.7e-12, "quoted in search summary of a heating paper; not checked"),
       "spontaneous radiation, Majorana Demonstrator": (2.54e-10, "arXiv:2202.01343")}
newton = 52e-6   # Lee et al., PRL 124, 101101 (2020): inverse-square law holds down to 52 micrometres
best = max(v[0] for v in low.values())
out["smearing_window"] = dict(lower_m={k: v for k, v in low.items()}, upper_m=newton, decades_open=math.log10(newton / best))
# noise needed at each end of the window
out["noise_at_ends"] = {("%.2g m" % d): dict(sqrt_S_aa=math.sqrt(thr(d)), heating_W_per_kg_3axes=3 * thr(d) / 4) for d in (best, 1e-6, newton)}
# what experiment would close the window: force noise needed for a sphere of density rho touching its twin
rho = 19300.0
out["touching_gold_spheres"] = {("%.0e m" % d): dict(mass_kg=rho * math.pi / 6 * d**3, force_noise_N_rtHz=math.sqrt(thr(d)) * rho * math.pi / 6 * d**3,
      thermal_Q_over_T_needed_per_K_at_1Hz=4 * 1.380649e-23 * 2 * math.pi / (thr(d) * rho * math.pi / 6 * d**3)) for d in (1e-5, 1e-4, 1e-3, 1e-2)}
# touching spheres: threshold S_FF/m = 4 G hbar rho pi/6, independent of size
out["size_independent_S_FF_over_m"] = 4 * G * hb * rho * math.pi / 6
out["Q_over_T_needed_any_size_1Hz"] = 4 * 1.380649e-23 * 2 * math.pi / out["size_independent_S_FF_over_m"]
json.dump(out, open("data/toe_pass13114_noise.json", "w"), indent=1); print(json.dumps(out, indent=1))
