"""Correlated spectral-window diagnostics for hot-path refresh pilots."""
import json
from pathlib import Path

import numpy as np

from toe_20261203_nonbranching_photon_summary import filter_peak


def replay():
    folder = Path(__file__).resolve().parents[1]/"data"
    runs = []
    for line in (folder/"toe_20261203_tempered_photon_full_refresh.txt").read_text().splitlines():
        row = line.split()
        if row[0]=="L":
            runs.append(({key:float(value) for key,value in zip(row[::2],row[1::2])},[]))
        else:
            runs[-1][1].append([float(value) for value in row[-11:]])
    assert len(runs)==3
    kernel,apex = filter_peak()
    results = []
    for meta,blocks in runs:
        assert len(blocks)==20 and meta["ref_refreshes"]>0
        values = np.asarray(blocks)
        f,m = values[:,:2].mean(axis=1),values[:,3:5].mean(axis=1)
        bounds = []
        for low,high in [(.3,4.),(.6,3.25),(.9,2.2)]:
            outside = max(kernel(low),kernel(high))
            assert low<apex<high
            statistic = (f-outside*m)/(kernel(apex)-outside)
            bounds.append({"window":[low,high],"lower_estimate":float(statistic.mean()),
                           "paired_block_standard_error":float(statistic.std(ddof=1)/np.sqrt(len(f)))})
        slack = kernel(apex)*m-f
        results.append({"side":int(meta["L"]),"seed":int(meta["seed"]),"rungs":int(meta["replicas"]),
                        "full_path_redraws_at_hot_rung":int(meta["ref_refreshes"]),
                        "minimum_neighbor_swap_acceptance":meta["min_swap_accept"],
                        "round_trips":int(meta["round_trips"]),"projection_time":meta["T"],
                        "static_electric_weight_over_momentum":float(values[:,5].mean()/meta["q"]),
                        "filter_upper_slack":float(slack.mean()),"filter_slack_block_error":float(
                            slack.std(ddof=1)/np.sqrt(len(f))),"bounds":bounds})
    return {"status":"PASS","runs":results}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
