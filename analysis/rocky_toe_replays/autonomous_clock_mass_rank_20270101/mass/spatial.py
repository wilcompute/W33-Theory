"""One occupation-conditioned fermionic permutation gives both mass flux and FCC voltage."""
import itertools as it
from pathlib import Path
import math,json
import numpy as np
import sympy as s
HERE=Path(__file__).resolve().parent
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],int)
edges=list(it.combinations(range(4),2))
states=list(it.product(range(16),range(6)))
idx={x:i for i,x in enumerate(states)}
def occ(v,i):return (v>>i)&1
def counts(v,e):
    a=sum(occ(v,i)for i in edges[e]);return a,v.bit_count()-a
def sw(v,j,k):
    return v^(((1<<j)|(1<<k)) if occ(v,j)!=occ(v,k) else 0)
def value(v):
    return sum((X[i] for i in range(4) if occ(v,i)),np.zeros(3,dtype=int))
def graph(fswap=True):
    # Directed raw raising hops with relative translation voltage after
    # subtracting potential sum(occupied tetrahedral vectors).
    G=[];R=np.zeros((96,96),int);C=np.zeros((96,9),int)
    for q,(v,e) in enumerate(states):
        a,b=counts(v,e);C[q,3*a+b]=1;j,k=edges[e]
        for i in range(4):
            if occ(v,i):continue
            w=v|1<<i;sign=1
            if fswap and i not in edges[e] and b==0:
                w=sw(w,j,k)
                # edge-local fermionic exchange: both occupied -> -1.
                sign=(-1)**(occ(v,j)*occ(v,k))
            p=idx[w,e];d=X[i]-(value(w)-value(v))
            assert R[p,q]==0;R[p,q]=sign;G.append((q,p,tuple(d),sign))
    # A separate same-record-label selector from earlier packet. In relative
    # coordinates its voltage is zero, so contributes no artificial winding.
    L=[]
    for j,k in it.combinations(range(4),2):
        perm=list(range(4));perm[j],perm[k]=perm[k],perm[j]
        T=np.zeros((96,96),int)
        for q,(v,e) in enumerate(states):
            ee=edges.index(tuple(sorted(perm[i]for i in edges[e])))
            p=idx[sw(v,j,k),ee];T[p,q]=1
            if q<p:L.append((q,p,(0,0,0),1))
        assert np.array_equal(T@R,R@T) and np.array_equal(T@C,C)
    return G,L,R,C
def cycles(G):
    adj=[[]for _ in states]
    for a,b,d,z in G:
        d=np.array(d,int);adj[a].append((b,d));adj[b].append((a,-d))
    pot={0:np.zeros(3,dtype=int)};stack=[0]
    while stack:
        a=stack.pop()
        for b,d in adj[a]:
            if b not in pot:pot[b]=pot[a]+d;stack.append(b)
    assert len(pot)==96
    # Fundamental cycle discrepancies generate the full translation group.
    unique=sorted(set(tuple(pot[a]+np.array(d)-pot[b])for a,b,d,z in G))
    M=np.array(unique,int)
    return M
def project(G,C,k):
    U=np.zeros((96,96),complex)
    for a,b,d,sign in G:U[b,a]=sign*np.exp(1j*np.dot(k,d))
    O=C/np.linalg.norm(C,axis=0)
    return O.T@U@O
def char_curvature():
    # D=I+3sqrt2 N(r). Characteristic determinant of D^T D exact
    # since signs and all sqrt(2) entries can be gauged to rational polynomial
    # in h; here need numeric isolate via exact rational brackets.
    z,r=s.symbols('z r',real=True)
    N=s.zeros(9)
    for a,b in it.product(range(3),repeat=2):
        if a<2:N[3*(a+1)+b,3*a+b]=1
        if b<2:N[3*a+b+1,3*a+b]=r if (a,b)==(1,0)else (-1 if (a,b)==(2,0)else 1)
    D=s.eye(9)+3*s.sqrt(2)*N
    # Symbolic determinant via grade-similarity removes sqrt2.
    P=s.diag(*(s.sqrt(2)**(a+b)for a,b in it.product(range(3),repeat=2)))
    A=s.simplify(P.inv()@D.T@D@P)
    cp=A.charpoly(z); F=s.Poly(cp.as_expr().subs(cp.gen,z),z,r).as_expr()
    assert not F.has(s.sqrt(2))
    f=s.Poly(F.subs(r,1),z)
    # charpoly variable z sometimes recreated without assumptions; normalize.
    assert f.degree()==9
    roots=f.intervals(eps=s.Rational(1,10**16))
    roots=sorted(roots,key=lambda x:x[0][0])
    assert len(roots)==9 and roots[0][0][0]>0
    fd=s.Poly(f.diff(),z);gr=s.Poly(s.diff(F,r).subs(r,1),z)
    # r(k)=1−(4/3)|k|²+O(k^4), check: six unscaled edges |d|²=8,
    # sum_e d d^T=16I, divide by12 ->4/3.
    # g² slope =+(4/3)F_r/F_z.
    def interval_sign(P,a,b):
        # Horner rational interval enclosure
        lo=hi=s.Rational(0)
        for c in P.all_coeffs():
            q=[lo*a,lo*b,hi*a,hi*b]
            lo,hi=min(q)+c,max(q)+c
        return 1 if lo>0 else (-1 if hi<0 else 0)
    rows=[]
    for (a,b),m in roots[:3]:
        sa=interval_sign(fd,a,b);sb=interval_sign(gr,a,b);assert sa and sb
        q=(a+b)/2;sl=s.Rational(4,3)*gr.eval(q)/fd.eval(q)
        rows.append(dict(root_interval=[str(a),str(b)],g=float(s.sqrt(q)),squared_gap_curvature=float(sl),curvature_sign=sa*sb))
    assert [x['curvature_sign']for x in rows]==[1,-1,1]
    return str(f.as_expr()),str(gr.as_expr()),rows
def main():
    G,L,R,C=graph(True);G0,L0,_,_=graph(False)
    assert len(G)==len(G0)==192
    B=np.array([[int((i&j).bit_count()%2==0) for j in range(1,8)]for i in range(1,8)])
    F=np.eye(672,dtype=int)+np.kron(R,B)
    assert set(np.unique(F))=={-1,0,1}
    assert np.count_nonzero(F)==4704
    m=cycles(G+L);m0=cycles(G0+L0)
    assert not m0.any()
    E=np.array([X[i]-X[j]for i,j in edges])
    assert np.array_equal(E.T@E,16*np.eye(3,dtype=int))
    # Every possible graph cycle is in the generated FCC lattice.
    basis=np.array([[0,2,2],[2,0,2],[2,2,0]],int)
    inv=s.Matrix(basis).inv()
    assert all(all(x.q==1 for x in s.Matrix([d])*inv)for d in m)
    # The 3 displayed basis vectors are themselves generated by elementary
    # two-raise path diamonds, which can be explicitly identified.
    ds=[]
    for e,(i,j)in enumerate(edges):
        l=next(k for k in range(4)if k not in edges[e])
        raw={(a,b):np.array(d)for a,b,d,z in G}
        q0=idx[0,e];end=idx[(1<<j)|(1<<l),e]
        p1=idx[1<<i,e];p2=idx[1<<l,e]
        d=raw[q0,p1]+raw[p1,end]-raw[q0,p2]-raw[p2,end]
        assert np.array_equal(d,X[i]-X[j]);ds.append(d.tolist())
    assert set(tuple(x)for x in basis).issubset(set(tuple(x)for x in ds)|set(tuple(-np.array(x))for x in ds))
    assert round(abs(np.linalg.det(basis)))==16
    rng=np.random.default_rng(20270101)
    errs=[]
    N=project(G,C,np.zeros(3))
    for k in [np.zeros(3)]+[rng.uniform(-np.pi,np.pi,3)for _ in range(24)]:
        r=float(np.mean(np.cos(E@k)))
        expected=N.copy();expected[4,3]=np.sqrt(2)*r
        err=float(np.max(np.abs(project(G,C,k)-expected)));assert err<1e-12;errs.append(err)
    # Exact symbolic slope for 3 low gaps.
    F0,Fr,rows=char_curvature()
    out=dict(raw_hops=len(G),signed_Fano_hops=int(np.count_nonzero(F)),negative_Fano_hops=int(np.count_nonzero(F==-1)),
             label_hops=len(L),cycle_voltage_vectors=m.tolist(),no_exchange_voltage_vectors=m0.tolist(),
             elementary_diamonds=ds,voltage_basis=basis.tolist(),voltage_index=16,rank=3,
             projected_scalar='r(k)=sum_e cos((X_i-X_j) dot k)/6',quadratic_expansion='1-4|k|^2/3+O(k^4)',
             projection_controls=len(errs),max_projection_residual=max(errs),
             root_characteristic=F0,parameter_derivative=Fr,light_gap_curvature=rows)
    (HERE/'spatial.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS joint FCC voltage and native mass flux',rows)
if __name__=='__main__':main()
