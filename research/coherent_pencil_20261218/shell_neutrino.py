"""Use the unchanged Pass 13015 residual and fitting algorithm on two shell blocks."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0,str(Path('../../analysis').resolve()))
import toe_pass13015_nu as nu
import numpy as np

def work(i):
    z=json.loads(Path('shell_selector.json').read_text())
    L=nu.leptonside(i)
    forms={k:np.asarray(z[k],float) for k in ('polar','axial')}
    forms.update({k:v for k,v in nu.forms(L).items() if k!='none'})
    rows={}
    for name,Q in forms.items():
        hits=nu.best(L,Q,16,716+i)
        rows[name]=hits[0] if hits else None
    return rows
if __name__=='__main__':
    with Pool(4) as pool:cases=pool.map(work,range(4))
    Path('shell_neutrino.json').write_text(json.dumps(cases,indent=2,default=float))
    print([{k:round(v[0],3) if v else None for k,v in r.items()} for r in cases])
