"""Linear stability, collective coordinates and probe threshold on the warped kink."""
import numpy as np,json
from scipy.integrate import quad
from vacuum_landscape import geometry
from graph_flavor import symmetry
import itertools

def run():
    _,H,S,C,chi=geometry()
    T=symmetry(H,S)[0][:,4:,4:]
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    pairs=[(a+1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2)]
    l,r=[[z for z in pairs if np.allclose(chi@z,s*z) and np.isclose(np.linalg.norm((L@z)@z.conj())**2,2)] for s in (1,-1)]
    l=l[0];r=max(r,key=lambda w:np.linalg.norm((C@w)@l))
    def span(z):
        F=T@z
        return np.c_[F.real,F.imag]
    U,V=span(l),span(r)
    assert np.linalg.matrix_rank(U)==np.linalg.matrix_rank(V)==9
    assert np.linalg.matrix_rank(np.c_[U,V])==12
    def penalty(a,b):
        z=a+b
        return np.vdot(a,a).real*np.vdot(b,b).real-np.linalg.norm((C@z)@z)**2/8
    # Restrict alignment penalty to the two vacuum tangent spaces.
    def tangent(M):
        B=np.linalg.svd(M,full_matrices=False)[2][:9]
        return B[:,:16]+1j*B[:,16:]
    B=np.c_[np.r_[tangent(U),np.zeros((9,16))],np.r_[np.zeros((9,16)),tangent(V)]]
    def val(z):return penalty(l+z[:16],r+z[16:])
    def second(u,v,h):return sum(i*j*val(h*(i*u+j*v)) for i in (1,-1) for j in (1,-1))/(4*h*h)
    def hess(h):return np.array([[second(u,v,h) for u in B] for v in B])
    eig=np.linalg.eigvalsh((4*hess(.5)-hess(1))/3)
    assert np.allclose(eig,[0]*12+[4]*6)
    rows=[]
    for g in [1.,3.,9.,12.]:
        def A(y):return -g*(2*np.logaddexp(y,-y)-2*np.log(2)+.5*np.tanh(y)**2)/9
        norm=quad(lambda y:np.exp(2*A(y))*((1+np.tanh(y)**2)/2),0,np.inf)[0]
        ferm=[2*quad(lambda y:np.exp(-A(y)-2*(np.logaddexp(y,-y)-np.log(2))),0,R)[0] for R in [6,12,24]]
        rows.append(dict(g=g,endpoint_norm=norm,unit_probe=ferm))
    return dict(alignment_spectrum=np.round(eig,9).tolist(),norms=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))