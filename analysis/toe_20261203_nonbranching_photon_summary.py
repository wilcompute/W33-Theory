"""Paired-block diagnostics for the wavelength-scaled spin-one replay."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar


DATA = Path(__file__).resolve().parents[1]/"data"


def filter_peak():
    def kernel(x):
        return (np.exp(-.3*x)*(-np.expm1(-.3*x)))**2/x
    apex = minimize_scalar(lambda x:-kernel(x),bounds=(.01,15),method="bounded").x
    return kernel,apex


def summarize():
    file = DATA/"toe_20261203_nonbranching_photon_replay.txt"
    runs = []
    for line in file.read_text(encoding="ascii").splitlines():
        fields = line.split()
        if not fields:
            continue
        if fields[0]=="L":
            meta = {k:float(v) for k,v in zip(fields[::2],fields[1::2])}
            runs.append((meta,[]))
        elif fields[0]=="B":
            runs[-1][1].append([float(c) for c in fields[-11:]])
    kernel,apex = filter_peak()
    reports = []
    for meta,blocks in runs:
        assert len(blocks)==20
        values = np.array(blocks)
        f,m = values[:,:2].mean(axis=1),values[:,3:5].mean(axis=1)
        upper_slack = kernel(apex)*m-f
        windows = []
        for low,high in [(.3,4.),(.6,3.25),(.9,2.2)]:
            outside_locations = [low,high]
            if not low<apex<high:
                outside_locations.append(apex)
            outside = max(kernel(x) for x in outside_locations)
            peak = kernel(np.clip(apex,low,high))
            divisor = peak-outside
            assert divisor>0
            statistic = (f-outside*m)/divisor
            windows.append({"speed_window":[low,high],"normalized_lower_estimator":float(statistic.mean()),
                            "paired_block_standard_error":float(statistic.std(ddof=1)/np.sqrt(len(blocks)))})
        lidar = meta["T"]/meta["dt"]
        reports.append({"side":int(meta["L"]),"seed":int(meta["seed"]),"accept":meta["accept"],
                        "bead_range_over_full_path":meta["range"]/lidar,
                        "static_electric_weight_over_momentum":float(values[:,5].mean()/meta["q"]),
                        "first_moment_over_momentum_squared":float(m.mean()),
                        "positive_filter_estimate":float(f.mean()),
                        "filter_upper_budget_slack":float(upper_slack.mean()),
                        "filter_upper_budget_slack_block_se":float(
                            upper_slack.std(ddof=1)/np.sqrt(len(blocks))),"windows":windows})
    assert sorted(r["side"] for r in reports)==[4,4,6,6,8,8]
    return {"status":"PASS","runs":reports,
            "scope":"Finite-projection correlated block statistics. The error estimates do not bound projection or mixing bias."}


if __name__=="__main__":
    print(json.dumps(summarize(),indent=2))
