"""Replicate the independent finite-sampling experiment. Counts per pair of projectors."""
from cloud import trial
import json,numpy as np
def run():
    out=[]
    for b in ([1]*3,[np.sqrt(2)]*3,[2]*3,[.7,1.4,2.1]):
        for h,shots in ((.02,0),(.08,1000000),(.08,100000000),(.02,100000000)):
            r=[trial(i,48,h,b,shots)['scalar'] for i in range(100,150)]
            out.append(dict(b=b,h=h,shots=shots,percentiles=np.percentile(r,[10,50,90]).tolist()))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
