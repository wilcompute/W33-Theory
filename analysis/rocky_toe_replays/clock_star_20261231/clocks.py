"""Spectral universality test with prescribed lapse and an energy calibration degeneracy."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'quantum_fibre_20261231'))
from memory import basis,np
from optics import star
def modes(t):
    X,_,_,A,L=basis(t)
    K=A.T@A
    D=L.T@L/len(L)
    R=np.linalg.cholesky(D)
    return np.sqrt(np.linalg.eigvalsh(R.T@K@R))
def run():
    rows=[]
    for t in (.35,.175,.0875):
        a=modes(t)
        for u in (.5,.8,.99):
            b=modes(t*np.sqrt(u))
            ratios=b/a
            spread=ratios.max()/ratios.min()-1
            assert spread>1e-8
            rows.append(dict(t=t,lapse=u,lowest=float(ratios[0]),highest=float(ratios[-1]),
                             spread=float(spread),minimax=float(spread/(2+spread))))
    # M(r)=c*r^3*(1+a-a*r^2)/2, u,h fixed when G*rho is fixed.
    c=.5;a=1.5
    r=np.linspace(.05,1,501)
    u,h=star(r,c,a)
    spectrum=[]
    for G in (.125,1.,8.):
        rho=c*(3*(1+a)-5*a*r*r)/(8*np.pi*G)
        mass=c*r**3*(1+a-a*r*r)/(2*G)
        assert np.allclose(1-2*G*mass/r,h)
        spectrum.append([G,float(mass[-1]),float(rho[0]),float(u[0])])
    return dict(redshift=rows,coupling=spectrum)
if __name__=='__main__':print(json.dumps(run(),indent=2))
