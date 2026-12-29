"""Solve simultaneously for the spatial potential coefficient and trace weight."""
from record_bracket import trial
import numpy as np,json
def fit(n,seeds=(3,7,10,12),amp=.065):
    rows=[trial(n,s,amp) for s in seeds]
    a=np.array([[r['zero'],2*(r['half']-r['zero'])] for r in rows])
    y=np.array([r['rhs'] for r in rows])
    x,_,rank,sv=np.linalg.lstsq(a,y,rcond=None)
    assert rank==2
    return dict(n=n,amp=amp,coefficient=x[0],trace=x[1]/x[0],minimum=rows[0]['minimum'],
        expected_error=max(abs(a@np.array([1.,.5])-y)),no_volume=max(abs(a[:,0]-y)),
        no_curvature=max(abs(y)),condition=sv[0]/sv[-1])
if __name__=='__main__':print(json.dumps([fit(n) for n in [7,9,13,17]],indent=2))
