"""Dimensionless potential on the unit 20-sphere ambient space (target S^19)."""
import numpy as np,json
from pathlib import Path
from scipy.linalg import null_space
from scipy.integrate import quad
D=json.loads(Path(__file__).with_name('toe_20261217_e6_frame.json').read_text())
R=np.array(D['roots_in_ovoid_order'])
H=R@np.array(D['cartan'])@R.T
M=(3*H**2-2)/10
w,U=np.linalg.eigh(M)
Y=U[:,-20:]*np.sqrt(1.8)
assert np.allclose(Y@Y.T,M)
v=np.poly1d([1,0])
f=(v+.2)**2*(v-.1)**2*(1-v)
g,h=np.polyder(f),np.polyder(f,2)
def spectrum(i):
    s=M[:,i]
    Q=null_space(Y[i:i+1])
    grad=g(s)@Y
    assert np.linalg.norm(Q.T@grad)<1e-10
    K=Y.T@(h(s)[:,None]*Y)-np.eye(20)*(s@g(s))
    return np.linalg.eigvalsh(Q.T@K@Q)
A=np.array([spectrum(i) for i in range(36)])
assert np.allclose(A,A[0]) and A.min()>0
paths=[]
for t in [-.2,.1]:
    i=0
    j=np.where(M[0]==t)[0][0]
    theta=np.arccos(t)
    def energy(x):
        s=(np.sin(theta-x)*M[i]+np.sin(x)*M[j])/np.sin(theta)
        return max(0,float(f(s).sum()))
    paths.append(dict(dot=t,peak_sample=max(energy(x) for x in np.linspace(0,theta,501)),
                      tension_bound=quad(lambda x:np.sqrt(2*energy(x)),0,theta)[0]))
print(np.unique(A[0].round(8),return_counts=True),paths)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(tangent=A[0].tolist(),paths=paths),indent=2)+'\n')
