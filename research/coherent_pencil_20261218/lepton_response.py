"""Pass 13010 rate sensitivity keeping the baseline neutrino rotation fixed."""
import sys,io,contextlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'analysis'))
with contextlib.redirect_stdout(io.StringIO()):
    import toe_pass13010_rates as r
import numpy as np,json
def run():
    rows=[]
    variants=[v for v in json.load(open('null_threshold.json')) if v['scale']==v['scalar']==1 and v['c']==3]
    for e,d,U in r.solutions():
        if e!=0 or not 180<d<220:continue
        sg=tuple(r.J[e][1]);x=np.array(r.J[e][2],float)
        old=r.Ue_of(3.,sg,x);O=old@U
        m=np.sqrt(.0061**2+np.array([0,7.49e-5,2.513e-3]))
        for frac in [0.,*[v['fraction'] for v in variants]]:
            y=x.copy();y[1:4]*=1+frac
            V=r.Ue_of(3.,sg,y).conj().T@O
            # Eigenvector row phases cancel in the electron projector.
            a,b,*_=r.final(V,(1,1,1),m,1.,5e15)
            rows.append(dict(delta0=int(d),fraction=frac,angles=r.ang(V).tolist(),ratio=a/6.1e-10,reshuffled=b/6.1e-10))
    assert rows
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
