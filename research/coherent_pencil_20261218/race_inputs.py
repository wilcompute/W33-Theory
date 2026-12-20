"""Read the Pass 13006 central mass ratios and fitted CKM angles with their metric."""
import sys,json,os
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'analysis'))
from toe_pass13006_texture import target,LM,SM
import numpy as np
v,w=target(0)
data=dict(ratios=np.exp(LM).tolist(),errors=SM.tolist(),sines=np.exp(v[:3]).tolist(),delta=v[3],weight=w.tolist())
print('INPUTS',json.dumps(data))
json.dump(data,open(Path(__file__).with_name('race_inputs.json'),'w'),indent=2)