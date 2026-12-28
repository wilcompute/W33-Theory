import numpy as np
from shoot import run,score,brentq
import json

def branch(H,R):
    x=brentq(lambda x:score(x,R,H=H),.3,.4,xtol=2.e-14)
    sol=run(x,R,H)
    assert sol.t[-1]==R
    m,w,p,l=sol.y[:,-1]
    k=np.exp(-l)*(1-(1-x**2)**2/H**2)/(2*H)
    return m,k,w,2*(1-2*m/R)*p
def test(R):
    H=2.
    e=.001
    m,k,w,P=branch(H,R)
    left=branch(H-e,R)
    right=branch(H+e,R)
    dM=(right[0]-left[0])/(2*e)
    boundary=P*(right[2]-left[2])/(2*e)
    return dict(R=R,derivative=dM,kappa=k,right_hand_side=k*H,endpoint=boundary,
                residual=dM-k*H-boundary)
rows=[test(R) for R in (40,80,160,320,640)]
assert max(abs(x['residual']) for x in rows)<1e-6
print(json.dumps(rows,indent=2))
