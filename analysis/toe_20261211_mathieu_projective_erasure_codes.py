"""Projective tower and Mathieu/Witt optimal SU2 erasure codes.
Orbit-constant highest weights from exact subset incidence, abstract M11 preparation circuit,
and singlet monogamy refinement of the multi-erasure bound.
"""
from itertools import combinations
from math import comb,sqrt,atan2
from fractions import Fraction as F
from sympy.combinatorics import Permutation,PermutationGroup
import sympy as sp
import numpy as np

def perm(n,cyc):
    p=list(range(n))
    for c in cyc:
        for x,y in zip(c,c[1:]+c[:1]):p[x-1]=y-1
    return p
def orbital(n,k,gens):
    lookup=[];split=n//2
    for g in gens:
        ll=[]
        for start,size in [(0,split),(split,n-split)]:
            a=[0]*(1<<size)
            for i in range(1,len(a)):
                b=i&-i;a[i]=a[i-b]|(1<<g[start+b.bit_length()-1])
            ll.append(a)
        lookup.append(ll)
    mask=(1<<split)-1;labels=bytearray(1<<n);reps=[];sizes=[]
    for s in combinations(range(n),k):
        b=sum(1<<i for i in s)
        if labels[b]:continue
        lab=len(reps)+1;reps.append(b);todo=[b];labels[b]=lab
        for x in todo:
            for a,z in lookup:
                y=a[x&mask]|z[x>>split]
                if not labels[y]:labels[y]=lab;todo.append(y)
        sizes.append(len(todo))
    assert sum(sizes)==comb(n,k)
    return labels,reps,sizes
def mult(n,j):
    if j<0 or j>n or (n-j)%2:return 0
    k=(n-j)//2;return comb(n,k)-(comb(n,k-1) if k else 0)
def bound(n,l,t):
    Z=mult(n,l)
    return sum(sum(sqrt((J+1)*mult(t,j)*mult(n-t,J)/((l+1)*(j+1)*Z)) for J in range(abs(l-j),l+j+1,2))**2 for j in range(t%2,t+1,2))
def make(n,t,l,gens,order):
    G=PermutationGroup(*[Permutation(g) for g in gens]);assert G.order()==order
    for i in range(t):
        assert len(G.orbit(i))==n-i;G=G.stabilizer(i)
    k=(n-l)//2;a,reps,sz=orbital(n,k,gens);_,rr,ss=orbital(n,k-1,gens)
    rows=[]
    for b in rr:
        row=[0]*len(reps)
        for i in range(n):
            if not b>>i&1:row[a[b|(1<<i)]-1]+=1
        rows.append(row)
    B=sp.Matrix(rows);null=B.nullspace();assert len(null)==len(sz)-len(ss)
    out=[]
    for v in null:
        v=v*sp.ilcm(*[x.q for x in v]);x=list(map(int,v));norm=sum(i*j*j for i,j in zip(sz,x));out.append(dict(coeffs=x,norm=norm))
    return dict(n=n,spin_twice=l,t=t,group_order=order,subset_orbit_sizes=sz,target_orbit_sizes=ss,
        orbit_reps=reps,raising_matrix=rows,dimension=len(null),highest_weights=out,fidelity=bound(n,l,t)),a
def m11_circuit(labels):
    n=11;A=np.array([1 if x==1 else -6 if x==2 else 0 for x in labels],dtype=np.int64)
    assert A@A==2772
    C=np.zeros_like(A)
    for i in np.flatnonzero(A):
        for j in range(n):
            if not i>>j&1:C[i|(1<<j)]+=A[i]
    assert np.array_equal(C,-A[::-1]) and A@A==C@C and A@C==0
    V=np.stack([A,C],axis=-1).reshape((2,)*n+(2,));rho=None
    for subset in combinations(range(n),4):
        W=V.transpose((n,)+subset+tuple(i for i in range(n) if i not in subset)).reshape(32,-1);R=W@W.T
        if rho is None:rho=R
        assert np.array_equal(R,rho)
    expected=[]
    for J in range(1,6,2):
        expected += [mult(n-4,J)/((J+1)*mult(n+1,0))]*((J+1)*mult(5,J))
    assert np.allclose(np.linalg.eigvalsh(rho/(2*2772)),sorted(expected))
    # Prefix-conditioned RY state preparation (MSB first), then exact-pattern phase.
    gates=[];states=np.zeros(1<<n);states[0]=1
    for k in range(n):
        stride=1<<(n-k-1)
        for p in range(1<<k):
            a=p*2*stride;b=a+stride
            w0=int(A[a:b]@A[a:b]);w1=int(A[b:b+stride]@A[b:b+stride])
            if w1==0:continue
            ang=2*atan2(sqrt(w1),sqrt(w0));gates.append(dict(target=k,prefix=format(p,'0'+str(k)+'b') if k else '',weights=[w0,w1],angle=ang))
            assert states[b]==0
            states[a],states[b]=states[a]*sqrt(w0/(w0+w1)),states[a]*sqrt(w1/(w0+w1))
    phases=np.flatnonzero(A<0);states[phases]*=-1
    assert np.max(abs(states-A/sqrt(2772)))<1e-14
    return dict(all_four_erasure_sets_checked=comb(n,4),norm_squared=2772,controlled_RY_count=len(gates),
        phase_pattern_count=len(phases),RY_gates=gates,phase_patterns=list(map(int,phases)),
        logical_extension='controlled X on all 11 sites, logical Z phase, uncompute logical bit from Hamming weight 5 or 6')
def projective_tower():
    # q=16,32 exact subset counts in preceding verifier; q>=64 inequality.
    # Identity multiplicity f >=4*2^(q+1)/((q+2)(q+4)).
    # Semisimple elements fix at most 4*2^((q+1)/3) subsets;
    # unipotent contribution is nonnegative.
    for q in (64,128,256,512):
        assert 2**(2*(q+1))>(q*(q*q-1)*(q+2)*(q+4))**3
    # At doubling q>=64, polynomial factor grows <2^5, exponential factor >2^42.
    return dict(all_r_ge_4=True,examples=[dict(N=2**r+1,F3=bound(2**r+1,1,3)) for r in (4,5,6,7,8)])
def monogamy():
    out=[]
    for n in (11,17,23,33):
        for t in range(n):
            k=n//(n-t)
            upper=F(k+1,2*k)
            out.append(dict(n=n,t=t,disjoint_decoders=k,spin_ceiling=bound(n,1,t),cloning_ceiling=float(upper),combined=min(bound(n,1,t),float(upper))))
    # Direct small-dimensional check of projector sum spectrum.
    checks=[]
    for d,k in [(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]:
        D=d**(k+1);S=np.zeros((D,D));I=np.eye(d)
        for a in range(1,k+1):
            P=np.outer(I.ravel(),I.ravel())/d;P=np.kron(P,np.eye(d**(k-1))).reshape((d,)*(2*k+2))
            order=[0]+[i for i in range(2,a+1)]+[1]+[i for i in range(a+1,k+1)]
            S+=P.transpose(tuple(order)+tuple(i+k+1 for i in order)).reshape(D,D)
        v=np.linalg.eigvalsh(S)[-1];assert abs(v-(1+(k-1)/d))<1e-10
        checks.append(dict(d=d,k=k,norm=float(v)))
    return dict(combined_bounds=out,projector_checks=checks)
def main():
    g11=[perm(11,[(1,2,3,4,5,6,7,8,9,10,11)]),perm(11,[(3,7,11,8),(4,10,5,6)])]
    g23=[perm(23,[(1,2),(3,4),(7,8),(9,10),(13,14),(15,16),(19,20),(21,22)]),perm(23,[(1,16,11,3),(2,9,21,12),(4,5,8,23),(6,22,14,18),(13,20),(15,17)])]
    g24=[perm(24,[(1,4),(2,7),(3,17),(5,13),(6,9),(8,15),(10,19),(11,18),(12,21),(14,16),(20,24),(22,23)]),perm(24,[(1,4,6),(2,21,14),(3,9,15),(5,18,10),(13,17,16),(19,24,23)])]
    out=[]
    for n,t,l,g,o in [(11,4,1,g11,7920),(23,4,1,g23,10200960),(24,5,8,g24,244823040),(24,5,12,g24,244823040)]:
        v,a=make(n,t,l,g,o);out.append(v)
        if n==11:v['circuit']=m11_circuit(a)
    assert [v['dimension'] for v in out]==[1,2,1,1]
    return dict(mathieu_codes=out,projective_tower=projective_tower(),singlet_monogamy=monogamy())
if __name__=='__main__':
    import json
    print(json.dumps(main(),indent=2))
