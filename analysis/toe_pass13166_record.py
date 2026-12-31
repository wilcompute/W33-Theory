"""Pass 13166 C: what does it cost to make a memory?  From the other track's record formula (Life L1737, L1738):
two opposite pushes +-alpha on an oscillator of pitch w at warmth kT; overlap F = exp(-4 n tanh(w/2kT)), energy n w.
Smallest reading error P: F = 4P(1-P).  So energy >= (w/4) L / tanh(w/2kT) >= kT L/2 with L = ln 1/(4P(1-P))."""
import json
import numpy as np
from scipy.special import erfc
from scipy.optimize import brentq
kB, hbar, NA = 1.380649e-23, 1.054571817e-34, 6.02214076e23
floor = lambda w, P: w / 4 * np.log(1 / (4 * P * (1 - P))) / np.tanh(w / 2)          # in kT
def ruler(w, P):  # simplest reading: look at the place of the oscillator once.  error = erfc(sqrt(2 n tanh))/2
    n = brentq(lambda n: .5 * erfc(np.sqrt(2 * n * np.tanh(w / 2))) - P, 0, 1e6); return n * w
def main():
    out = dict(rows=[[w, P, float(floor(w, P)), float(ruler(w, P))] for P in (1e-2, 1e-5, 1e-10) for w in (.01, .1, 1, 10, 100)])
    kT = kB * 310
    out["life"] = [dict(step="choosing a letter", error=1e-5, floor_kT=float(np.log(1 / 4e-5) / 2)), dict(step="after proofreading", error=1e-10, floor_kT=float(np.log(1 / 4e-10) / 2)),
                   dict(step="energy a cell pays per letter (ATP to AMP, 46 kJ/mol)", kT=46e3 / NA / kT)]
    out["time_where_speed_takes_over_s"] = hbar / kT
    json.dump(out, open("../data/toe_pass13166_record.json", "w"), indent=1); return out
if __name__ == "__main__": print(json.dumps(main()))
