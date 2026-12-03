"""Matched positive spectral witness using paired whole-time path measurements."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


REFERENCE = {
    6: {
        "outside": [(0.001,.02998698085121051),(.999,.09257188646525977),
                    (1.707,.08462931488925671),(2.341,.060441965794273016)],
        "narrow": [(1.414,.24905278399997544),(1.416,.018577364000024577)],
    },
    8: {
        "outside": [(0.001,.014775758903310286),(.504,.041457726615737364),
                    (1.707,.17638264306166346),(2.341,.023886949807990457)],
        "narrow": [(1.412,.19198506614095928),(1.414,.07555238881822174)],
    },
}


def replay():
    folder = Path(__file__).resolve().parents[1]/"data"
    runs = {}
    for line in (folder/"toe_20261203_worldsheet_line_raw.txt").read_text().splitlines():
        row = line.split()
        if row[0]=="L":
            meta = {k:float(v) for k,v in zip(row[::2],row[1::2])}
            blocks = []
            runs.setdefault((int(meta["L"]),meta["T"]),[]).append((meta,blocks))
        elif row[0]=="B":
            blocks.append(list(map(float,row[2:])))
        else:
            raise ValueError(line)

    center,lag = 1.414,.6
    boost = np.exp(center*lag)
    x = np.r_[np.linspace(.001,6,6000),np.linspace(6.02,40,1700)]
    filtered = np.exp(-.6*x)*np.expm1(-.3*x)**2
    witness = lambda x: np.expm1(-lag*(x-center))**2
    dictionary = np.vstack([filtered,filtered*np.exp(-.5*x),filtered*np.exp(-x),
                            np.ones_like(x),x,witness(x)])
    in_band = np.logical_and(x>=1.,x<=1.7)
    outputs = []
    for (side,projection_time),chains in sorted(runs.items()):
        assert len(chains)==2 and {int(meta["seed"])%2 for meta,b in chains}=={0,1}
        moments,details = [],[]
        for meta,raw in chains:
            block = np.array(raw)
            assert block.shape==(20,17)
            q = meta["q"]
            static = block[:,9]/q
            line = static+(-2*boost*block[:,10]+boost**2*block[:,12])/q
            sample = np.c_[.5*(block[:,[0,3,6]]+block[:,[1,4,7]]),static,block[:,13],line]
            moments.append(sample)
            details.append({"seed":int(meta["seed"]),"projection_time":meta["T"],
                            "matched_witness":float(np.mean(line)),
                            "paired_block_sem":float(np.std(line,ddof=1)/np.sqrt(len(line))),
                            "endpoints_changed_fraction":meta["both_ends_changed"]})
        data = np.stack(moments)
        mu = data.mean(axis=(0,1))
        block_sem = np.sqrt(np.sum(data.var(axis=1,ddof=1),axis=0)/(4*data.shape[1]))
        between_sem = data.mean(axis=1).std(axis=0,ddof=1)/np.sqrt(2)
        # Marginal sensitivity only. These intervals omit projection and
        # residual autocorrelation bias and have no simultaneous coverage.
        halfwidth = np.maximum(1.96*block_sem,12.706*between_sem)
        constraints = np.r_[dictionary,-dictionary]
        limits = np.r_[mu+halfwidth,-mu+halfwidth]
        examples = {}
        for tag, objective in [("low",filtered*in_band),("high",-filtered*in_band)]:
            fit = linprog(objective,A_ub=constraints,b_ub=limits,method="highs")
            if fit.success:
                values = dictionary@fit.x
                assert np.all(abs(values-mu)<=halfwidth+1e-7)
                examples[tag] = {"filtered_fraction":float((filtered*in_band)@fit.x/values[0]),
                                 "support":[[float(x[i]),float(fit.x[i])]
                                            for i in np.flatnonzero(fit.x>1e-10)]}
        references = {}
        for label,atoms in REFERENCE[side].items():
            positions,weights = np.array(atoms).T
            references[label] = float(witness(positions)@weights)
        outputs.append({"side":side,"projection_time":projection_time,
                        "chains":details,"mean_matched_witness":float(mu[-1]),
                        "block_sem":float(block_sem[-1]),"between_chain_sem":float(between_sem[-1]),
                        "reference_witnesses":references,
                        "marginal_sensitivity_halfwidth":halfwidth.tolist(),
                        "moment_means":mu.tolist(),"positive_measure_examples":examples})
    assert [row["side"] for row in outputs]==[6,8,8]
    return {"target_speed":center,"scaled_lag":lag,"runs":outputs}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
