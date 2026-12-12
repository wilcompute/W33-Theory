"""All local intertwiner channels on a four-link non-Abelian dipole.
Exact rational recoupling and invariant Wilson-like two-link loop operators."""
from itertools import combinations,product
from fractions import Fraction as F
from math import sqrt
import numpy as np
import sympy as sp
from scipy.linalg import expm
import toe_20261211_e8_full_intertwiner_optimal as net

# Each term: rational coefficient, delta pairs, oriented normalized f vertices.
def add(*args):return sum((list(x) for x in args),[])
def scale(t,a):return [(c*a,d,f) for c,d,f in t]
def raw(dims,cs):
    d=net.d
    P=[(F(1,d),[(0,1),(2,3)],[])]
    I=[(F(1),[(0,2),(1,3)],[])]
    S=[(F(1),[(0,3),(1,2)],[])]
    A=[(F(1),[],[(0,1,4),(2,3,4)])]
    Q=[(F(1),[],[(0,2,4),(1,3,4)])]
    QS=[(F(1),[],[(0,3,4),(1,2,4)])]
    Ps=add(scale(add(I,S),F(1,2)),scale(P,-1))
    if len(dims)==3:return [P,A,Ps]
    Pm=scale(add(scale(add(Q,QS),F(1,2)),scale(P,-1),scale(Ps,-cs[3])),1/(cs[2]-cs[3]))
    return [P,A,Pm,add(Ps,scale(Pm,-1)),add(scale(add(I,scale(S,-1)),F(1,2)),scale(A,-1))]
def remap(t,slots,offset):
    def m(x):return slots[x] if x<len(slots) else offset+x
    return [(c,[tuple(map(m,p)) for p in d],[tuple(map(m,p)) for p in f]) for c,d,f in t]
def contract(a,b,delta=[],fs=[]):
    return sum(x*y*net.net(d+e+delta,f+g+fs) for x,d,f in a for y,e,g in b)
def one(name,dims,cs,sg,cas):
    d=dims[1]
    net.d=d;net.DIMS=dims;net.CS=cs;net.SIGNS=sg;net.REF=[net.tracegraph(n,t) for n in (3,4) for t in (False,True)];net.reduce.cache_clear()
    P=raw(dims,cs)
    G=sp.Matrix([[contract(remap(a,[0,1,2,3],10),remap(b,[0,1,2,3],20)) for b in P] for a in P])
    assert G==sp.diag(*dims)
    H=sp.Matrix([[contract(remap(a,[0,1,2,3],10),remap(b,[0,2,1,3],20)) for b in P] for a in P])
    T=G.inv()*H;assert T*T==sp.eye(len(P)) and T.T*G*T==G
    S=sp.diag(*sg);assert (T*S)**3==sp.eye(len(P))
    Fmat=np.array(H,float)/np.sqrt(np.outer(dims,dims))
    # all admissible vertex invariant basis vectors for vacuum/adjoint links
    occ=[s for s in product((0,1),repeat=4) if sum(s)!=1]
    def tensors(s,slots,off):
        a=[x for x,y in zip(slots,s) if y];n=len(a)
        if n==0:return [([(F(1),[],[])],1)]
        if n==2:return [([(F(1),[tuple(a)],[])],d)]
        if n==3:return [([(F(1),[],[tuple(a)])],d)]
        return [(remap(t,a,off),m) for t,m in zip(P,dims)]
    bases=[(s,i,j) for s in occ for i in range(len(tensors(s,list(range(4)),10))) for j in range(len(tensors(s,list(range(4)),10)))]
    ix={b:i for i,b in enumerate(bases)};N=len(bases);assert N==11+len(P)**2
    def local(old,new,edges):
        if any(old[k]!=new[k] for k in range(4) if k not in edges):return None
        if any(not (old[k] or new[k]) for k in edges):return None
        a=tensors(old,list(range(4)),10);b=tensors(new,list(range(4,8)),20)
        delta=[];fs=[]
        for k in range(4):
            if k not in edges:
                if old[k]:delta.append((k,k+4))
            elif old[k] and new[k]:fs.append((8,k,k+4))
            elif old[k]:delta.append((8,k))
            else:delta.append((8,k+4))
        # label 8 connects exactly two acted edges.
        return np.array([[float(contract(t,u,delta,fs))/sqrt(m*n) for t,m in a] for u,n in b])
    Ws=[]
    for edges in combinations(range(4),2):
        W=np.zeros((N,N))
        for old,new in product(occ,repeat=2):
            A=local(old,new,edges)
            if A is None:continue
            for i,j,k,l in product(range(A.shape[1]),range(A.shape[1]),range(A.shape[0]),range(A.shape[0])):
                W[ix[new,k,l],ix[old,i,j]]=A[k,i]*A[l,j]/d
        assert np.allclose(W,W.T) and abs(W[ix[tuple(int(i in edges) for i in range(4)),0,0],ix[(0,0,0,0),0,0]]-1)<1e-12
        Ws.append(W)
    E=np.diag([sum(s) for s,i,j in bases]);W=sum(Ws);rows=[]
    for g in (.25,1,4):
        Ham=E-g*W;ev,V=np.linalg.eigh(Ham);p=abs(V[:,0])**2
        rows.append(dict(g=g,ground=float(ev[0]),gap=float(ev[1]-ev[0]),four_flux_probability=float(sum(p[i] for i,(s,j,k) in enumerate(bases) if sum(s)==4))))
    # projection to only one four-flux channel is not invariant
    keep=[i for i,(s,j,k) in enumerate(bases) if j==k==0];drop=sorted(set(range(N))-set(keep))
    leak=float(np.linalg.norm(W[np.ix_(drop,keep)],2));assert leak>1e-8
    # identical supplied dimensionless coupling, group-dependent recoupling
    Ham=E-W;ev=np.linalg.eigvalsh(Ham);errs=[];v=np.eye(N,dtype=complex)[:,ix[(0,0,0,0),0,0]]
    for dt in (.1,.05,.025):
        U=expm(-1j*dt*E/2)
        for A in Ws:U=U@expm(1j*dt*A/2)
        for A in Ws[::-1]:U=U@expm(1j*dt*A/2)
        U=U@expm(-1j*dt*E/2)
        assert np.linalg.norm(U.conj().T@U-np.eye(N))<1e-11
        errs.append(float(np.linalg.norm((U-expm(-1j*dt*Ham))@v)))
    assert all(a/b>7 for a,b in zip(errs,errs[1:]))
    return dict(group=name,adjoint_dimension=d,channels=list(dims),full_physical_dimension=N,raw_crossing=[[str(x) for x in row] for row in H.tolist()],orthogonal_crossing=Fmat.tolist(),one_channel_leakage=leak,scan=rows,macrostep_errors=errs)
if __name__=='__main__':
    import json
    configs=[('SU2',(1,3,5),(F(1),F(1,2),F(-1,2)),(1,-1,1),2),('E6',(1,78,650,2430,2925),(F(1),F(1,2),F(1,4),F(-1,12),F(0)),(1,-1,1,1,-1),12),('E8',(1,248,3875,27000,30380),(F(1),F(1,2),F(1,5),F(-1,30),F(0)),(1,-1,1,1,-1),30)]
    print(json.dumps([one(*x) for x in configs],indent=2))
