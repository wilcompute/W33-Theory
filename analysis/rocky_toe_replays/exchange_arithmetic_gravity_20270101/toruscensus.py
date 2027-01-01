"""Exact order-three E6 torus census and phase-class alignment."""
import itertools,json
import numpy as np
import sympy as sp
from math import gcd,lcm
from scipy.integrate import quad
from collections import Counter,defaultdict
def build():
    f=np.eye(3,dtype=int)*3-1;z=np.zeros(3,dtype=int)
    W=np.array([np.r_[f[i],-f[j],z] for i in range(3) for j in range(3)]+[np.r_[z,f[i],-f[j]] for i in range(3) for j in range(3)]+[np.r_[-f[j],z,f[i]] for i in range(3) for j in range(3)])
    R=np.array([np.concatenate([(f[i]-f[j]) if c==k else z for c in range(3)]) for k in range(3) for i in range(3) for j in range(3) if i!=j]+[s*np.r_[f[i],f[j],f[k]] for i,j,k in itertools.product(range(3),repeat=3) for s in (1,-1)])
    # choose regular positive functional and simple roots by indecomposability
    v=np.array([1,3,9,27,81,243,729,2187,6561])
    pos=R[R@v>0];assert len(pos)==36
    S={tuple(x) for x in pos}
    simple=sorted([tuple(x) for x in pos if not any(tuple(x-y) in S for y in pos)])
    A=np.array(simple);assert A.shape==(6,9)
    C=A@A.T;assert np.all(C%9==0);C=C//9
    assert sp.Matrix(C).det()==3
    assert np.all(W@A.T%9==0) and np.all(R@A.T%9==0)
    # every root expressed by integer coordinates of simple roots
    Ar=sp.Matrix(A.tolist());GG=Ar*Ar.T
    for r in R:
        root=sp.Matrix(r.tolist());c=GG.inv()*Ar*root
        assert all(x.q==1 for x in c) and Ar.T*c==root
    return W,R,A,C
def main():
    W,R,A,C=build();P=W@A.T//9;Q=R@A.T//9
    assert np.linalg.matrix_rank(P)==6
    wt={tuple(w) for w in W}
    I=0;J=next(k for k in range(27) if W[k]@W[I]*4==W[I]@W[I])
    ti=np.array([tuple(-W[I]-x) in wt for x in W]);tj=np.array([tuple(-W[J]-x) in wt for x in W])
    # Each phase record determined by faithful fundamental; all are distinct.
    counts=Counter();rows=[];classes=defaultdict(Counter);ad=[]
    # rank6 cocharacter basis = simple coroot lattice (simply connected E6).
    for n in itertools.product(range(3),repeat=6):
        p=P@np.array(n)%3;r=Q@np.array(n)%3
        counts[tuple(p.tolist())]+=1
        rc=int(np.sum(r==0));nc=tuple(int(np.sum(p==a)) for a in range(3))
        common=int(np.sum((r==0)&(R@W[I]==0)&(R@W[J]==0)))+4
        key=(6+rc,nc,common)
        classes[6+rc][str((nc,common))]+=1
        if rc==18 and nc==(9,9,9):
            light=p==0
            hist=Counter(tuple(int(k) for k in (ti[i],tj[i],i==I,i==J)) for i in np.where(light)[0])
            rows.append(dict(n=list(n),phase_heights=[int(p[I]),int(p[J])],common=common,light_hist=sorted((list(k),v) for k,v in hist.items())))
    assert len(counts)==729 and max(counts.values())==1
    # Exact comparison of all order-three trinification candidates.  The
    # winning histogram has precisely three both-touched and six untouched.
    aligned=[]
    for row in rows:
        hist={tuple(k):v for k,v in row["light_hist"]}
        n=np.array(row["n"]);p=P@n%3;r=Q@n%3;L=W[p==0]
        if hist=={(0,0,0,0):6,(1,1,0,0):3}:
            assert row["common"]==12 and p[I]==p[J] and p[I]!=0
            aligned.append(row)
            sgn=(p==1).astype(int)-(p==2).astype(int)
            for h,t in [(I,ti),(J,tj)]:
                touch=sgn[t]@W[t];equal=sgn[h]*W[h]
                assert np.all(L@(touch+2*equal)==0)
                assert Counter((L@W[h]).tolist())=={3:6,-6:3}
            # Moment matrices of positive and negative winding-phase weight sets
            # are multiples of the identity on the light span or preserve its
            # orthogonal complement.  Verify L rows are eigenvectors of light moment.
            K=L.T@L
            assert np.all(K@L.T==27*L.T)
            for B in (R[r==0],R[r!=0],W[p!=0]):
                G=B.T@B
                M=G@L.T
                assert all(np.linalg.matrix_rank(np.column_stack([L.T,M[:,j]]),tol=1e-8)==4 for j in range(9))
                # Scalar on this span for each relevant cos class:
                m=int((M[:,0]@L[0])//(L[0]@L[0]))
                assert np.array_equal(M,m*L.T)
    assert len(aligned)==20
    # The competing histograms reduce to sums of strict subadditivity
    # differences of the positive strictly increasing concave phase-cost
    # function. Check the actual brane integral for independent parameters.
    def delta(e):
        if e==0:return 0.
        def f(p):
            t=np.exp(-2*np.pi*p); a=(1+t)/(2*(1-t)*p)
            b=(1-t*t)/(2*(1+t*t+t)*p)
            return p**3*(np.log1p(e*a)-np.log1p(e*b))/(8*np.pi**2)
        return quad(f,1e-8,12,epsabs=1e-12)[0]
    controls=[]
    for lam,m,h in itertools.product((.5001,.75,1.,3.),(.0046,.1,10.),(.25,7/9)):
        h2=1-h
        cost=lambda key:m*((lam-.5)*(h*key[0]+h2*key[1])+.5*(h*key[2]+h2*key[3]))
        cache={k:delta(cost(k)) for k in {tuple(k) for row in rows for k,v in row["light_hist"]}}
        E=[sum(v*cache[tuple(k)] for k,v in row["light_hist"]) for row in rows]
        eg=min(E);other=min(e for e,row in zip(E,rows) if row not in aligned)
        assert other>eg
        controls.append(dict(ratio=lam,m=m,height_fraction=h,min_margin=other-eg))
    # Connected residual gauge-group embedding from actual root and weight lattice.
    row=aligned[0];n=np.array(row['n']);p=P@n%3;r=Q@n%3
    U=R[(r==0)&(R@W[I]==0)&(R@W[J]==0)]
    assert len(U)==8
    comp=[]
    for i,u in enumerate(U):
        neigh=[j for j,w in enumerate(U) if u@w!=0]
        comp.append(neigh)
    # Components by nonorthogonality give 6 A2 roots and 2 A1 roots.
    seen=set();comps=[]
    for i in range(8):
        if i in seen:continue
        todo=[i];seen.add(i);cc=[]
        while todo:
            j=todo.pop();cc.append(j)
            for v in comp[j]:
                if v not in seen:seen.add(v);todo.append(v)
        comps.append(U[cc])
    comps=sorted(comps,key=len);assert list(map(len,comps))==[2,6]
    v=np.array([1,3,9,27,81,243,729,2187,6561])
    a1=comps[0][comps[0]@v>0][0]
    a2p=comps[1][comps[1]@v>0]
    a2=[x for x in a2p if not any(np.array_equal(x-y,z) for y in a2p for z in a2p)]
    assert len(a2)==2
    Yns=sp.Matrix(np.vstack([W[I],W[J],U])@A.T//9).nullspace()
    assert len(Yns)==1
    Yv=Yns[0];l=lcm(*[int(z.q) for z in Yv]);yc=np.array([int(z*l) for z in Yv]);yc//=gcd(*yc.tolist())
    gy=P@yc
    # Choose sign for the six untouched quark directions to have Y6=+1.
    Lmask=(p==0)&~ti&~tj
    assert len(set(gy[Lmask]))==1 and abs(gy[Lmask][0])==1
    if gy[Lmask][0]<0:yc=-yc;gy=-gy
    trial=(W@a2[0]//9+2*(W@a2[1]//9))%3
    weak=(W@a1//9)%2
    ker=[]
    for a,b,k in itertools.product(range(3),range(2),range(6)):
        if np.all((2*a*trial+3*b*weak+k*gy)%6==0):ker.append((a,b,k))
    assert len(ker)==6
    assert any(len({(a*j%3,b*j%2,k*j%6) for j in range(6)})==6 for a,b,k in ker)
    embedding=dict(Y_coroot=yc.tolist(),Y6_hist={str(k):v for k,v in Counter(gy.tolist()).items()},Q_light_Y6=sorted(set(gy[Lmask].tolist())),D_light_Y6=sorted(set(gy[(p==0)&ti&tj].tolist())),kernel=ker,root_components=[len(c) for c in comps])
    group=Counter((x['common'],tuple(x['phase_heights']),str(x['light_hist'])) for x in rows)
    print('classes',dict((k,sum(v.values())) for k,v in classes.items()))
    print('candidate',len(rows),len(group))
    for (c,h,l),n in sorted(group.items()):print(c,h,n,l)
    return dict(simple_roots=A.tolist(),cartan=C.tolist(),height_indices=[I,J],all_torus_sizes={str(k):sum(v.values()) for k,v in sorted(classes.items())},candidate_count=len(rows),aligned_count=len(aligned),aligned_gradient_checks=40,brane_controls=controls,connected_embedding=embedding,groups=[dict(common=k[0],phase_heights=k[1],hist=k[2],multiplicity=v) for k,v in sorted(group.items())],rows=rows)
if __name__=='__main__':
    a=main();open(__file__.replace('.py','.json'),'w').write(json.dumps(a,indent=2))
