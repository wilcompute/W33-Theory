"""Replay the archived design against independent whole-time photon paths."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


def witness(positions,lag,speed):
    state = np.exp(-lag*speed)
    return ((np.exp(-lag*positions)-state)/(1+state))**2


def fixtures(pair,lag,speed):
    values = {}
    for case in ("low","high"):
        x,weights = np.array(pair["positive_measure_examples"][case]["support"]).T
        values[case] = float(witness(x,lag,speed)@weights)
    return values


def replay():
    data = Path(__file__).resolve().parents[1]/"data"
    previous = json.loads((data/"toe_20261203_worldsheet_line.json").read_text())["runs"]
    designs = []
    for lag in np.arange(15,151,5)/100:
        for speed in np.arange(120,151)/100:
            predicted = [fixtures(pair,lag,speed) for pair in previous]
            worst_gap = min(t["low"]-t["high"] for t in predicted)
            designs.append((worst_gap,lag,speed))
    gap,lag,speed = max(designs)
    assert (lag,speed)==(.95,1.5)
    runs = {}
    for line in (data/"toe_20261203_optimized_pair_raw.txt").read_text().splitlines():
        row = line.split()
        if row[0]=="B":
            chain.append([float(v) for v in row[1:]])
        else:
            side,seed,time,warm,draws = map(float,row)
            chain = []
            runs.setdefault(int(side),[]).append((int(seed),time,chain))
    assert sorted(runs)==[6,8]
    x = np.r_[np.linspace(.001,6,6000),np.linspace(6.02,40,1700)]
    kernel = np.exp(-.6*x)*np.expm1(-.3*x)**2
    band = (x>=1.)&(x<=1.7)
    g = np.exp(-lag*x)
    dict_new = np.vstack([witness(x,lag,speed),np.ones_like(x),g,g*g])
    outputs = []
    for side,chains in sorted(runs.items()):
        assert {seed%2 for seed,_,_ in chains}=={0,1}
        blocks = np.array([chain for _,_,chain in chains])
        assert blocks.shape==(2,20,4)
        target = np.exp(-lag*speed)
        np.testing.assert_allclose(blocks[:,:,0],
            (blocks[:,:,3]-2*target*blocks[:,:,2]+target**2*blocks[:,:,1])/(1+target)**2,
            atol=1e-11)
        mu = blocks.mean(axis=(0,1))
        blocked = np.sqrt(blocks.var(axis=1,ddof=1).sum(axis=0)/80)
        parallel = blocks.mean(axis=1).std(axis=0,ddof=1)/np.sqrt(2)
        half = np.maximum(1.96*blocked,12.706*parallel)
        # Test positive-measure feasibility using this new run alone.
        stats = []
        for sign in (1,-1):
            model = linprog(sign*kernel*band,A_ub=np.r_[dict_new,-dict_new],
                            b_ub=np.r_[mu+half,-mu+half],method="highs")
            if model.success and kernel@model.x>0:
                assert np.all(abs(dict_new@model.x-mu)<=half+1e-7)
                stats.append({"filtered_band_fraction":float(kernel[band]@model.x[band]/(kernel@model.x)),
                              "support":[[float(x[i]),float(model.x[i])] for i in np.flatnonzero(model.x>1e-10)]})
        outputs.append({"side":side,"projection_time":chains[0][1],"seeds":[c[0] for c in chains],
                        "estimate":float(mu[0]),"blocked_sem":float(blocked[0]),
                        "marginal_halfwidth":float(half[0]),"positive_measure_examples":stats,
                        "archived_predictions":[fixtures(p,lag,speed) for p in previous if p["side"]==side]})
    return {"lag":lag,"candidate_speed":speed,"worst_archived_gap":gap,"runs":outputs}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
