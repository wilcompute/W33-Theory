"""Full E8 four-adjoint intertwiner space and exact Casimir-ceiling attainability.
Normalized alternating f has sum_bc f_abc f_a'bc = delta_aa'.
Closed diagrams use antisymmetry, double-edge and triangle contraction,
and exact untwisted/twisted split-Casimir traces for residual cubic graphs.
"""
from itertools import combinations,permutations
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
import networkx as nx
import sympy as sp
from scipy.linalg import eigh
from scipy.optimize import brentq

DIMS=(1,248,3875,27000,30380)
CS=(F(1),F(1,2),F(1,5),F(-1,30),F(0))
SIGNS=(1,-1,1,1,-1);d=248
pairs=list(combinations(range(5),2))
def sign(v):return (-1)**sum(v[i]>v[j] for i in range(len(v)) for j in range(i+1,len(v)))
def graph(fs):
    G=nx.Graph();G.add_nodes_from(range(len(fs)));owners={}
    for i,f in enumerate(fs):
        for e in f:owners.setdefault(e,[]).append(i)
    assert all(len(x)==2 for x in owners.values())
    for e,(i,j) in owners.items():G.add_edge(i,j,label=e)
    return G
def tracegraph(n,twist):
    a=list(range(n));b=list(range(n,2*n));l=list(range(2*n,3*n));fs=[]
    for i in range(n):
        j=(i+1)%n
        fs.extend([(l[i],a[i],b[j] if twist and j==0 else a[j]),(l[i],b[i],a[j] if twist and j==0 else b[j])])
    val=sum(m*c**n*(s if twist else 1) for m,c,s in zip(DIMS,CS,SIGNS))
    return fs,graph(fs),val
REF=[tracegraph(n,t) for n in (3,4) for t in (False,True)]
def signmatch(fs,G,rs,R):
    gm=nx.algorithms.isomorphism.GraphMatcher(G,R)
    if not gm.is_isomorphic():return None
    m=gm.mapping;sg=1
    for i,f in enumerate(fs):
        edges=[]
        for e in f:
            j=next(j for j in G[i] if G[i][j]['label']==e);edges.append(R[m[i]][m[j]]['label'])
        sg*=sign([rs[m[i]].index(e) for e in edges])
    return sg
def canonical(fs):
    mp={};return tuple(tuple(mp.setdefault(x,len(mp)) for x in a) for a in fs)
def net(delta,fs):
    labels=set(sum((list(x) for x in delta+fs),[]));par={x:x for x in labels}
    def root(x):
        while par[x]!=x:x=par[x]
        return x
    for a,b in delta:par[root(a)]=root(b)
    fs=[tuple(root(x) for x in v) for v in fs];labels={root(x) for x in labels};allf=set(sum((list(x) for x in fs),[]))
    return d**len(labels-allf)*reduce(canonical(fs))
@lru_cache(None)
def reduce(fs):
    if not fs:return F(1)
    if any(len(set(v))!=3 for v in fs):return F(0)
    for i,j in combinations(range(len(fs)),2):
        a,b=fs[i],fs[j];common=sorted(set(a)&set(b))
        if len(common)>=2:
            c=common[:2];ar=next(x for x in a if x not in c);br=next(x for x in b if x not in c)
            sg=sign([a.index(x) for x in c+[ar]])*sign([b.index(x) for x in c+[br]])
            return sg*net([(ar,br)],[v for k,v in enumerate(fs) if k not in (i,j)])
    G=graph(fs)
    for i,j,k in combinations(range(len(fs)),3):
        if not (G.has_edge(i,j) and G.has_edge(j,k) and G.has_edge(k,i)):continue
        e0=G[i][j]['label'];e1=G[j][k]['label'];e2=G[k][i]['label']
        a=next(x for x in fs[i] if x not in (e0,e2));b=next(x for x in fs[j] if x not in (e0,e1));c=next(x for x in fs[k] if x not in (e1,e2))
        sg=sign([fs[i].index(x) for x in (a,e2,e0)])*sign([fs[j].index(x) for x in (b,e0,e1)])*sign([fs[k].index(x) for x in (c,e1,e2)])
        return F(sg,2)*reduce(canonical(tuple(v for l,v in enumerate(fs) if l not in (i,j,k))+((a,b,c),)))
    for rs,R,val in REF:
        if len(rs)!=len(fs):continue
        sg=signmatch(fs,G,rs,R)
        if sg is not None:return sg*val
    raise ValueError(('unhandled graph',fs))
def tensor(i,slots,offset):
    if i<10:
        p=pairs[i];return [(slots[p[0]],slots[p[1]])],[tuple(slots[j] for j in range(5) if j not in p)]
    a,b,c=list(permutations((1,2,3)))[i-10]
    return [],[(slots[0],slots[a],offset),(offset,slots[b],offset+1),(offset+1,slots[c],slots[4])]
def matrices(perm=(0,1,2,3,4)):
    mats=[[] for _ in range(5)]
    for i in range(16):
        rows=[[] for _ in mats];a,fa=tensor(i,list(range(5)),10)
        for j in range(16):
            b,fb=tensor(j,list(perm),12);rows[0].append(net(a+b,fa+fb))
            p=[1 if x==0 else 0 if x==1 else x for x in perm];b,fb=tensor(j,p,12);rows[1].append(net(a+b,fa+fb))
            p=[5 if x==0 else 6 if x==1 else x for x in perm];b,fb=tensor(j,p,12);rows[2].append(net(a+b,fa+fb+[(7,0,5),(7,1,6)]))
            p=[6 if x==0 else 5 if x==1 else x for x in perm];b,fb=tensor(j,p,12);rows[3].append(net(a+b,fa+fb+[(7,0,5),(7,1,6)]))
            b,fb=tensor(j,p,12);rows[4].append(net(a+b+[(0,1),(5,6)],fa+fb)/d)
        for m,row in zip(mats,rows):m.append(row)
    return list(map(lambda x:np.array(x,dtype=object),mats))
def exactmat(a):return sp.Matrix(a.tolist())
def run():
    G,S,Q,QS,P=matrices()
    Pa=(G-S)/2;P248=Q-QS;P30380=Pa-P248;Ps=(G+S)/2-P;Qsym=(Q+QS)/2-P
    P3875=(Qsym+Ps/30)/F(7,30);M=np.array([P,P248,P3875,Ps-P3875,P30380])
    assert np.all(M.sum(0)==G) and np.all(sum(c*m for c,m in zip(CS,M))==Q)
    g=exactmat(G);assert g.rank()==16 and g.is_positive_definite
    H=exactmat(matrices((0,2,3,4,1))[0]);T=g.inv()*H
    assert T**4==sp.eye(16) and T.T*g*T==g
    phase_dims=[len((T-z*sp.eye(16)).nullspace()) for z in (1,-1,sp.I,-sp.I)]
    assert phase_dims==[3,3,5,5]
    B=np.zeros((16,3),int);B[:4,0]=1;B[[4,6,9],1]=1;B[7,1]=-1;B[11,2]=1;B[14,2]=-1
    b=sp.Matrix(B.tolist());assert T*b==b
    A=[b.T*exactmat(m)*b for m in M];assert sum(A,sp.zeros(3))==b.T*g*b
    assert sum((sp.Rational(c)*a for c,a in zip(CS,A)),sp.zeros(3))==b.T*g*b/4
    # Exact rational enclosure of the Casimir optimizer.
    lo=F(992886084810,10**12);hi=F(992886084811,10**12)
    def weights(t):return [F(m,d*d)/(1-t*c)**2 for m,c in zip(DIMS,CS)]
    def charge(t):
        w=weights(t);return sum(x*c for x,c in zip(w,CS))/sum(w)
    assert charge(lo)<F(1,4)<charge(hi)
    w0,w1=zip(*(sorted([a,b]) for a,b in zip(weights(lo),weights(hi))))
    p0=[w/sum(w1) for w in w0];p1=[w/sum(w0) for w in w1]
    D=sp.diag(sp.Rational(1,500),sp.Rational(1,500),sp.Rational(1,50))
    A=[D*a*D for a in A];ixs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    L=sp.Matrix([[a[i,j]*(1 if i==j else 2) for i,j in ixs] for a in A]);assert L.rank()==4
    # fifth row follows from charge and normalization.
    assert (sp.Matrix([[sp.Rational(c)-sp.Rational(1,4) for c in CS]])*L)==sp.zeros(1,6)
    rows=[0,1,2,3];ix=[0,1,2,3];fixed=[4,5];fv=sp.Matrix([sp.Rational(-457,1000),sp.Rational(-1,500)])
    inv=L[rows,ix].inv();cc=inv*L[rows,fixed]*fv;interval=[]
    for i in range(4):
        a,b0=-F(cc[i]),-F(cc[i])
        for j,k in enumerate(rows):
            q=F(inv[i,j]);v,w=sorted([q*p0[k],q*p1[k]]);a+=v;b0+=w
        interval.append((a,b0))
    bounds=[(F(1002,1000),F(1003,1000)),(F(22,1000),F(24,1000)),(F(236,1000),F(237,1000)),(F(5,1000),F(6,1000))]
    assert all(a<c<=e<b0 for (a,b0),(c,e) in zip(bounds,interval))
    a,b0,c,x=bounds;y,z=map(F,fv)
    detlower=a[0]*b0[0]*c[0]+2*x[0]*y*z-a[1]*z*z-b0[1]*y*y-c[1]*x[1]**2
    assert detlower==F(46651,250000000)>0 and a[0]*b0[0]-x[1]**2>0
    # PSD boundary along any nonzero null direction; trace against positive G is zero.
    h=L.nullspace()[0];assert L*h==sp.zeros(5,1)
    def mat(v):
        X=np.zeros((3,3))
        for u,(i,j) in zip(v,ixs):X[i,j]=X[j,i]=float(u)
        return X
    R=np.array(DIMS)/d**2;C=np.array(CS,float)
    theta=brentq(lambda t:float(charge(F(t)))-.25,float(lo),float(hi),xtol=1e-15)
    target=np.array(weights(F(theta)),float);target/=target.sum()
    v=inv*(sp.Matrix(target[:4])-L[rows,fixed]*fv);X=mat(list(v)+list(fv));Hn=mat(h)
    assert np.linalg.eigvalsh(X)[0]>0
    ev,U=eigh(X);invroot=(U/np.sqrt(ev))@U.T
    lam=np.linalg.eigvalsh(invroot@Hn@invroot);assert lam[0]<0<lam[-1]
    Xb=X-Hn/lam[0];ev,U=eigh(Xb);assert ev[0]>-1e-9 and abs(ev[0])<1e-9
    v=U[:,1]*np.sqrt(ev[1])+1j*U[:,2]*np.sqrt(ev[2])
    probs=np.array([np.vdot(v,np.array(a,float)@v).real for a in A]);assert np.max(abs(probs-target))<1e-10
    coeff=np.array(B,float)@np.array(D,float)@v
    return dict(intertwiner_rank=16,cyclic_phase_dimensions=phase_dims,theta=theta,sector_probabilities=probs.tolist(),
                fidelity=float(np.sum(np.sqrt(probs*R))**2),positive_definite_det_lower=str(detlower),
                exact_interval_bounds=[[str(a),str(b)] for a,b in bounds],
                rank_two_eigenvalues=ev.tolist(),coefficient_real=coeff.real.tolist(),coefficient_imag=coeff.imag.tolist(),
                cyclic_gram=[[str(x) for x in row] for row in (b.T*g*b).tolist()] if False else [[str(x) for x in row] for row in (sp.Matrix(B.tolist()).T*g*sp.Matrix(B.tolist())).tolist()],
                sector_grams_scaled=[[[str(x) for x in row] for row in a.tolist()] for a in A],diagram_cache_size=reduce.cache_info().currsize)
if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
