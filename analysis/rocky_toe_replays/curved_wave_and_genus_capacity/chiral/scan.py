import numpy as np
from scipy.linalg import svdvals
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
from native_strong_toron import native,rect
from scipy.sparse import eye,kron,coo_matrix,csc_matrix
import wilson_wall_reference as w
q=6; L=16
sites=((0,0),(0,1),(0,2),(0,3),(1,0),(1,1))
ids=np.array([2*((4*x+u)*L+4*y+v)+a for x,y in w.xy for u,v in sites for a in (0,1)])
flip=kron(eye(16*len(w.boundary),dtype=complex),1j*w.Jz.conj().T).tocsc()
def embed(A):
    E=coo_matrix(flip@A)
    return coo_matrix((E.data/8.,(ids[E.row],ids[E.col])),shape=(512,512)).tocsc()
raw,taps=native(q)
pad=np.ones(256);pad[ids[::2]//2]=0
N=embed(raw)+kron(csc_matrix(np.diag(pad)),w.kspin[0]).tocsc()
Nab=[(embed(a),embed(b)) for a,b in taps]
R,Rab=rect(q,L)
R=R.tocsc();Rab=[(a.tocsc(),b.tocsc()) for a,b in Rab]
rng=np.random.default_rng(917)
def endpoint(xyz,base,taps):
    A=base.copy()
    for t,(p,m) in zip(xyz,taps):
        z=np.exp(1j*t)
        A=A+z*p+z.conjugate()*m
    return A.tocsc()
def mixed(v, phase, gen=0):
    s,x,y,z=v
    return (1-s)*endpoint((x,y,z),N,Nab)+s*phase*endpoint((x,y,z),R,Rab)
vec=(rng.normal(size=512)+1j*rng.normal(size=512));vec/=np.linalg.norm(vec)
def predict(v,phase):
    if not .0<v[0]<1.:return 2.+min(abs(v[0]),abs(v[0]-1))
    F=splu(mixed(v,phase))
    a=vec
    for _ in range(4):
        a=F.solve(F.solve(a),'H');a/=np.linalg.norm(a)
    return 1/np.linalg.norm(F.solve(a))
if __name__=='__main__':
 p=np.array([.5547310744713924,-1.8305008114425958,-.25837384742226066,-.010004807112317375])
 for j in range(1,17):
    theta=2*np.pi*j/16;phase=np.exp(1j*theta)
    oo=minimize(lambda v:predict(v,phase),p,method='Nelder-Mead',options={'maxiter':650,'xatol':1e-10,'fatol':1e-12})
    p=oo.x
    print(j,theta,oo.fun,p.tolist(),flush=True)
