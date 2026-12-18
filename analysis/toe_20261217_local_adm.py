"""Local linear Hamiltonian constraints from a four-channel unitary dilation."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import null_space
from itertools import combinations_with_replacement
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
B=np.column_stack([np.ones(4),T])/2
assert np.array_equal(B.T@B,np.eye(4))
E=[]
for i,j in combinations_with_replacement(range(3),2):
    A=np.zeros((3,3))
    A[i,j]=A[j,i]=1
    E.append(A/np.linalg.norm(A))
E=np.array(E)
f=lambda A:np.einsum('aij,ij->a',E,A)
def local(k):
    # Choose a reference channel so all phases live on the difference lattice.
    U=B.T@np.diag(np.exp(1j*((T-T[0])@k)))@B
    a=U[0,0]
    d=U[1:,0]
    M=U[1:,1:]
    s=np.vdot(d,d).real
    g=f(np.outer(d,d))
    m=f(M)
    C=s*m+a.conjugate()*g
    D=(E@d.conj()).T
    # p kinetic, h potential. All entries are finite Laurent polynomials.
    K=np.eye(6)-np.outer(m,m.conj())/2
    V=s*np.eye(6)-2*D.conj().T@D-s*np.outer(m,m.conj())+np.outer(g,g.conj())
    V-=a*np.outer(m,g.conj())+a.conjugate()*np.outer(g,m.conj())
    return a,d,m,s,C,D,K,V
def check(k):
    a,d,m,s,C,D,K,V=local(k)
    assert s>1e-12
    R=C/s
    P=np.eye(3)-np.outer(d,d.conj())/s
    Q=np.einsum('aij,bij->ab',E,P@E@P.T)
    assert np.linalg.matrix_rank(D)==3 and np.linalg.matrix_rank(Q,tol=1e-9)==3
    assert np.allclose(R,Q@m) and np.isclose(np.vdot(R,R),2)
    assert np.allclose(V,s*(Q-np.outer(R,R.conj())))
    assert np.allclose(D@C,0) and np.allclose(V@D.conj().T,0)
    assert np.allclose(K@C,a.conjugate()*f(np.outer(d,d)))
    # The constraint algebra and its preservation are checked without gauge fixing.
    G=np.vstack([D,R.conj()])
    H=null_space(G)
    assert H.shape==(6,2)
    assert np.allclose(V@H,s*H) and np.allclose(K@H,H)
    static=R/(2*s)
    assert np.allclose(np.vdot(C,static),1) and np.allclose(V@static,-R/2)
    assert np.isclose(np.vdot(static,V@static).real/2,-1/(4*s))
    return s,H
def sphere(r,n):
    states=[]
    gap=3.
    for t in np.linspace(0,np.pi,n+1):
        row=[]
        for phi in np.arange(2*n)*np.pi/n:
            v=np.array([np.sin(t)*np.cos(phi),np.sin(t)*np.sin(phi),np.cos(t)])
            s,H=check(v*r)
            x,y,z=v
            J=1j*np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
            L=np.einsum('aij,bij->ab',E,J@E-E@J)
            w,U=np.linalg.eigh(H.conj().T@L@H)
            gap=min(gap,min(abs(w)))
            row.append(H@U)
        states.append(row)
    states=np.array(states)
    def link(a,b):
        z=(a.conj()*b).sum(2)
        return z/abs(z)
    x=link(states[:-1],states[1:])
    y=link(states,np.roll(states,-1,axis=1))
    flux=np.angle(x*y[1:]*np.roll(x,-1,axis=1).conj()*y[:-1].conj())
    ch=flux.sum((0,1))/(2*np.pi)
    assert np.allclose(np.sort(ch),[-4,4])
    return dict(radius=r,n=n,gap=gap,chern=ch.tolist(),max_face=float(abs(flux).max()))
def run():
    rng=np.random.default_rng(125)
    deviations=[]
    for k in rng.normal(size=(512,3)):
        s,H=check(k)
        a,d,m,s,C,D,K,V=local(k)
        deviations.append(float(2-np.linalg.norm(null_space(D).conj().T@f(np.eye(3)))**2))
    assert max(deviations)>.9
    # FFT on the primitive difference lattice, omit the homogeneous mode
    n=128
    z=np.exp(2j*np.pi*np.arange(n)/n)
    symb=1-abs((1+z[:,None,None]+z[None,:,None]+z[None,None,:])/4)**2
    assert np.count_nonzero(symb<1e-12)==1
    symb[0,0,0]=np.inf
    green=np.fft.ifftn(1/symb).real
    # Difference-cell volume 16. Discrete derivative along a primitive vector.
    rows=[]
    for j in [2,4,8,12,16]:
        pred=16/(4*np.pi*np.sqrt(8))*(1/j-1/(j+1))
        rows.append([j,green[j,0,0]-green[j+1,0,0],pred])
    return dict(random_checks=512,naive_trace_defect=max(deviations),green=rows,
                spheres=[sphere(r,n) for r in [.05,.5,1.] for n in [10,20]])
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
