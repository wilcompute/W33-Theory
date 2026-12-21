"""Direct 48-component scalar multiplication followed by an invariant projection."""
import numpy as np,json
from frontier_link import D,harmonic
def main():
    tags=[(n,h,j) for n in (1,-1) for h in (1,-1) for j in range(12)]
    V=np.zeros((48,12))
    for j in range(12):
        orbit={(1,1,j):1,(-1,-1,j):(-1)**j,(-1,1,(6-j)%12):1,(1,-1,(6-j)%12):(-1)**j}
        for k,s in orbit.items():V[tags.index(k),j]=s/2
    assert np.allclose(V.T@V,np.eye(12))
    errors=[]
    for p in range(-5,7):
        for q in range(-5,7):
            for h in (0,2):
                M=np.zeros((48,48),complex)
                for col,(n,u,j) in enumerate(tags):
                    if u+h not in [-1,1]:continue
                    k=(j+q)%12
                    M[tags.index((n,u+h,k)),col]=np.exp(2j*np.pi*n*p*(j+q/2)/12)
                got=V.T@M@V
                target=harmonic(p,q,h)
                if h:target=target/2
                errors.append(float(np.max(abs(got-target))))
    print(json.dumps(dict(cases=len(errors),max_error=max(errors))))
    assert max(errors)<1e-11
if __name__=='__main__':main()
