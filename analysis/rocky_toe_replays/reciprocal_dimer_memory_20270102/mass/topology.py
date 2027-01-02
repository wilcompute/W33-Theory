"""Dimer scaling preserves exact target eigenvectors and topology.
Uniform dimer and exchange couplings; free quadratic CAR comparator.
"""
import numpy as np
import json
from pathlib import Path
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1])
def lift(A,t,K=1):
    n=len(A);O=np.zeros_like(A);T=t*np.eye(n);D=K*np.eye(n)
    return np.block([[O,T,O],[T,O,D],[O,D,t*A]])
def root(a,t,K=1):
    w,u=np.linalg.eigh(np.array([[0,t,0],[t,0,K],[0,K,t*a]],float))
    v=u[:,1]
    if v[0]<0:v=-v
    return w[1],v
def berry(a,b,c,d):
    v=np.vdot(a,b)*np.vdot(b,c)*np.vdot(c,d)*np.vdot(d,a)
    return np.angle(v)
def chern(t,N,m):
    V=[];W=[]; diff=0.
    for i in range(N):
        vr=[];wr=[]
        for j in range(N):
            x=2*np.pi*i/N;y=2*np.pi*j/N
            A=np.sin(x)*X+np.sin(y)*Y+(m+np.cos(x)+np.cos(y))*Z
            lam,v=np.linalg.eigh(A); f,r=root(lam[0],t);u=np.kron(r,v[:,0])
            diff=max(diff,float(np.linalg.norm(lift(A,t)@u-f*u)))
            vr.append(v[:,0]);wr.append(u)
        V.append(vr);W.append(wr)
    def flux(P):
        return np.array([[berry(P[i][j],P[(i+1)%N][j],P[(i+1)%N][(j+1)%N],P[i][(j+1)%N]) for j in range(N)]for i in range(N)])
    F=flux(V);G=flux(W)
    assert np.max(np.abs(F-G))<1e-12
    return dict(t=t,N=N,m=m,target_chern=float(F.sum()/(2*np.pi)),lift_chern=float(G.sum()/(2*np.pi)),max_plaquette_error=float(np.max(np.abs(F-G))),max_eigen_residual=diff)
# 4D Wilson slab, three tangential momenta and open extra dimension
aa=[np.kron(Z,p)for p in (X,Y,Z)]+[np.kron(Y,I)];beta=np.kron(X,I)
def slab(p,L,m=-1):
    A=np.zeros((4*L,4*L),complex)
    onsite=sum(aa[i]*np.sin(x)for i,x in enumerate(p))+beta*(m+1+sum(1-np.cos(x)for x in p))
    H=(-beta-1j*aa[3])/2
    for i in range(L):
        A[4*i:4*i+4,4*i:4*i+4]=onsite
        if i+1<L:
            A[4*i:4*i+4,4*i+4:4*i+8]=H
            A[4*i+4:4*i+8,4*i:4*i+4]=H.conj().T
    return A
def wall(t,L,p):
    A=slab(p,L);a,v=np.linalg.eigh(A);ids=np.argsort(abs(a))[:4];ids=ids[np.argsort(a[ids])];R=[]
    for n in ids:
        r,u=root(a[n],t);w=np.kron(u,v[:,n]);H=lift(A,t)
        prob0=(abs(v[:,n])**2).reshape(L,4).sum(axis=1)
        prob1=(abs(w)**2).reshape(3,L,4).sum(axis=(0,2))
        assert np.max(abs(prob0-prob1))<1e-12
        R.append(dict(target=float(a[n]),lift=float(r),center_weight=float(u[0]**2),layer_prob_error=float(np.max(abs(prob0-prob1))),eigen_residual=float(np.linalg.norm(H@w-r*w)),boundary_weight=float(prob1[0]+prob1[-1])))
    return dict(t=t,L=L,p=p,modes=R)
def main():
    C=[chern(t,N,m)for t in (.02,.1,.3)for N in (11,23)for m in (-3.,-1.,1.,3.)]
    W=[wall(t,L,p)for t in (.02,.1)for L in (8,16,32)for p in ([0.,0.,0.],[.1,.12,-.08],[.3,0.,0.])]
    out=dict(chern=C,wall=W,scope='Uniform quadratic dimer lift of supplied target; individual Berry connection and normal localization unchanged, zero nodes preserved. No interacting chiral gauge conclusion.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Chern cases',len(C),'max plaque',max(c['max_plaquette_error']for c in C),'wall cases',len(W),'max resid',max(x['eigen_residual']for c in W for x in c['modes']))
if __name__=='__main__':main()
