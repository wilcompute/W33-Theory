"""Counterpropagating localized probe pair with a core mass and a winding control."""
import numpy as np,json
from scipy.linalg import eig_banded
def run():
    rows=[]
    for h in [.04,.02,.01]:
        x=np.arange(-14+h,14,h)
        t=np.tanh(x);u=1-t*t
        for g in [0,.03,.1,.5,1]:
            # H=-i sigma2 d/dx + sigma1*t + sigma3*g*u. Solve H^2.
            D=np.zeros((3,2*len(x)))
            D[0]=np.repeat(t*t+(g*u)**2+2/h**2,2)-np.outer(u,[1,-1]).ravel()
            D[1,::2]=-2*g*u*t
            D[2]=-1/h**2
            e=eig_banded(D,lower=True,eigvals_only=True,select='i',select_range=(0,3))
            assert e[1]>.9
            rows.append(dict(h=h,g=g,low_square=float(e[0]),next=float(e[1])))
    for j in range(5):
        ext=(4*rows[10+j]['low_square']-rows[5+j]['low_square'])/3
        rows[10+j]['extrapolated_gap']=float(np.sqrt(max(0,ext)))
    assert abs(rows[11]['extrapolated_gap']/.03-2/3)<.001
    # Loop in possible mass space, single complex block vs conjugate partner.
    phase=np.exp(1j*np.linspace(0,2*np.pi,401))
    def winding(z):return int(round(np.angle(z[1:]/z[:-1]).sum()/(2*np.pi)))
    test=[winding(z) for z in (phase**3,phase**3+.3,phase**3+1.2,phase**3*phase.conj()**3)]
    assert test==[3,3,0,0]
    return dict(gaps=rows,conditional_determinant_windings=test)
if __name__=='__main__':print(json.dumps(run(),indent=2))