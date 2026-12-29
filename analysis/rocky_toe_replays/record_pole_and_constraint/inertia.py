"""Reconstruct the inertial term of an isolated band from weak exchange records."""
import numpy as np,json
from world import build
from scipy.linalg import eigh

def test(sector,mu):
    _,D,F=build(3,sector,mu)
    H=(D+F+F.T).toarray()
    E,U=eigh(H)
    v=U[:,0]
    delta=E[1:]-E[0]
    # all matrices act in the Gauss sector
    J=.5j*(F-F.T)
    C=-.25*(F+F.T)
    w=abs(U[:,1:].T@(J@v))**2
    bare=v@(C@v)
    screening=2*sum(w/delta)
    dt=.35
    assert dt*delta.max()<np.pi
    cut=65535
    estimate=0.
    for start in range(1,cut+1,2048):
        n=np.arange(start,start+2048,2)
        D2=(1-np.cos(np.outer(dt*n,delta)))@(w/delta**2)
        estimate+=8*np.sum(D2/n**2)/(np.pi*dt)
    bound=16*np.sum(w/delta**2)/(np.pi*dt*cut)
    assert -1.e-12<screening-estimate<bound
    return dict(E=E[0],contact=bare,screen=screening,record=estimate,
        band=bare-screening,estimated_band=bare-estimate,bound=bound)
if __name__=='__main__':


    rows=[]
    for mu in [.35,.65,.95]:
        a,b=[test(sec,mu) for sec in (slice(0,1),slice(1,6))]
        shift=(b['E']*b['band']-a['E']*a['band'])/(a['band']-b['band'])
        rows.append(dict(mu=mu,singlet=a,five=b,energy_shift_for_equality=shift))
    print(json.dumps(rows,indent=2))
