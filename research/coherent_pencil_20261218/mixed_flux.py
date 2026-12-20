"""Spin index test on S2 x S4 and interferometric readout of the ray phases."""
import numpy as np,json,itertools
from color_transport import rays
def run():
    rows=[]
    for n in range(1,9):
        charges=list(range(-n,n+1,2))
        index=sum(q*q for q in charges)//2
        assert index==n*(n+1)*(n+2)//6
        rows.append(dict(n=n,instanton=index,untwisted=[q*index for q in charges],with_tangent=[(q+2)*index for q in charges]))
    assert rows[0]['with_tangent']==[1,3]
    assert all(sum(r['untwisted'])==0 and 3 not in r['untwisted'] for r in rows)
    R=rays();B=R.conj()@R.T
    w=np.array([B[i,j]*B[j,k]*B[k,i] for i,j,k in itertools.permutations(range(12),3)])
    w=w[abs(w)>1e-8]
    assert np.allclose(w.real,.25) and np.allclose(abs(w.imag),.25)
    # Balanced two-arm test with cyclic projectors in one arm, matched reference.
    u=abs(w)
    rng=np.random.default_rng(317)
    sim=[]
    for sigma in [0,.1,.3]:
        theta=rng.normal(0,sigma,(4096,1))
        power=abs(u[None,:]+1j*w[None,:]*np.exp(1j*theta))**2/4
        sim.append(dict(sigma=sigma,positive=float(power[:,w.imag>0].mean()),negative=float(power[:,w.imag<0].mean())))
    return dict(mixed_flux=rows,port=sim)
if __name__=='__main__':print(json.dumps(run(),indent=2))