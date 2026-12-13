"""Tertiary obstruction of cyclic tetraquadric directions via tensor Cech/Koszul."""
from collections import defaultdict
from itertools import product
import numpy as np
import sympy as sp
import json
# Local keys (chart, exponent); chart 0/1 degree0, chart2 degree1.
# Both charts expressed in chart0 rational trivialization.
def clean(d):return {k:v for k,v in d.items() if v}
def add(*terms):
    out=defaultdict(int)
    for c,A in terms:
        for k,v in A.items():out[k]+=c*v
    return clean(out)
def deg(k):return sum(t==2 for t,n in k)
def mul(A,B):
    out=defaultdict(int)
    for k,a in A.items():
        for l,b in B.items():
            z=[];sign=(-1)**sum(k[i][0]==2 and l[j][0]==2 for i in range(4) for j in range(i))
            for (t,n),(u,m) in zip(k,l):
                if t==u and t!=2:v=t
                elif (t,u) in [(0,2),(2,1)]:v=2
                else:break
                z.append((v,n+m))
            if len(z)==4:out[tuple(z)]+=sign*a*b
    return clean(out)
def d(A):
    out=defaultdict(int)
    for k,a in A.items():
        for i,(t,n) in enumerate(k):
            if t!=2:out[k[:i]+((2,n),)+k[i+1:]]+=a*(1 if t==1 else -1)*(-1)**deg(k[:i])
    return clean(out)
def plocal(t,n,k):
    if t==1 and 0<=n<=k:return [(0,n),(1,n)]
    if t==2 and k<n<0:return [(2,n)]
    return []
def proj(A,K):
    out=defaultdict(int)
    for k,a in A.items():
        for p in product(*(plocal(t,n,l) for (t,n),l in zip(k,K))):out[p]+=a
    return clean(out)
def hom(A,K):
    out=defaultdict(int)
    for k,a in A.items():
        for i,((t,n),l) in enumerate(zip(k,K)):
            if t!=2:continue
            if n>=0:tn=(0,n);s=-1
            elif n<=l:tn=(1,n);s=1
            else:continue
            for p in product(*(plocal(u,m,q) for (u,m),q in zip(k[:i],K[:i]))):
                out[p+(tn,)+k[i+1:]]+=a*s*(-1)**deg(k[:i])
    return clean(out)
def checkedhom(A,K):
    h=hom(A,K)
    assert add((1,d(h)),(1,hom(d(A),K)),(-1,A),(1,proj(A,K)))=={}
    return h
def coh(K,C):
    out=defaultdict(int)
    for idx,val in np.ndenumerate(C):
        if not val:continue
        j=iter(idx);slots=[]
        for l in K:
            i=next(j) if l!=0 else 0
            if l>=0:slots.append([(0,i),(1,i)])
            elif l<=-2:slots.append([(2,-i-1)])
            else:raise ValueError('acyclic')
        for k in product(*slots):out[k]+=int(val)
    return clean(out)
def invbasis(shape,det):
    B=[]
    for a in product(*map(range,shape)):
        r=tuple(n-1-i for n,i in zip(shape,a))
        if a>r or (sum(a)+det)%2:continue
        x=np.zeros(shape,int);x[a]=1
        if a==r:
            if det:continue
        else:x[r]=(-1)**det
        B.append(x.ravel())
    return np.column_stack(B)
E=invbasis((2,4),0);F=invbasis((3,2,2),1);R=invbasis((3,2,2,3),1)
assert invbasis((4,2),1).shape[1]==2
B=[(-2,0,0,2),(0,-1,2,-1),(0,2,-1,-1),(2,-1,-1,0)]
def line(i,j,shift=0):return tuple(y-x-shift for x,y in zip(B[i],B[j]))
cases=[((1,0),(0,0,-1),[[1,0,0,0,0,0,0,0,0],[0,0,0,0,0,1,0,0,0]]),
       ((1,1),(-1,-1,0),[[0,-1,1,-1,1,0,0,0,0],[0,0,0,0,0,0,-1,1,0]]),
       ((1,-1),(1,-1,0),[[0,1,1,1,1,0,0,0,0],[0,0,0,0,0,0,1,1,0]])]
def components(A,K):
    out={}
    for k,v in proj(A,K).items():
        if any(t==0 for t,n in k):continue
        idx=tuple(n if t==1 else -n-1 for (t,n),l in zip(k,K) if l!=0)
        out[idx]=v
    return out
allout=[]
for a,b,kernel in cases:
    es={j:coh(line(0,j,2),(E@a).reshape(2,4)) for j in (1,2)}
    fs={i:coh(line(i,3),(F@b).reshape(3,2,2)) for i in (1,2)}
    # Tensor Cech cup signs: same f coefficient on two paths cancels.
    # Earlier contraction convention encoded relative sign in the lower arrow.
    diamond=add((1,mul(fs[1],es[1])),(1,mul(fs[2],es[2])))
    assert not proj(diamond,line(0,3,2))
    assert any(proj(mul(fs[1],es[1]),line(0,3,2)).values())
    for x in [*es.values(),*fs.values()]:assert not d(x)
    rows=[];terms=[]
    for rvec in kernel:
        r=coh(line(3,0),(R@rvec).reshape(3,2,2,3));assert not d(r)
        out=[];ct=[]
        for i,j in [(1,2),(2,1)]:
            e,f=es[j],fs[i];rf=mul(r,f);er=mul(e,r)
            assert not proj(rf,line(i,0)) and not proj(er,line(3,j,2))
            x=checkedhom(rf,line(i,0));y=checkedhom(er,line(3,j,2))
            # theta on right, degree -1: e_shift h(rf) - h(e_shift r) f.
            o=add((1,mul(e,x)),(-1,mul(y,f)));assert not d(o)
            assert mul(mul(e,r),f)==mul(e,mul(r,f))
            comp=components(o,line(i,j,2));out.append(comp);ct.append(len(o))
            assert not comp
        rows.append(out);terms.append(ct)
    allout.append(dict(top=list(a),lower=list(b),reverse_basis=kernel,tertiary_map_rank=0,
                       cochain_term_counts=terms,nonzero_projected_components=0))
# Obstruction support by path length.
arrows={(0,1),(0,2),(1,3),(2,3),(3,0)}
H2=[[0,0,0,36],[8,0,8,0],[8,8,0,0],[0,12,12,0]]
p=set(arrows);support=[]
for n in range(2,6):
    p={(i,k) for i,j in p for a,k in arrows if a==j}
    targets=sorted((i,j) for i,j in p if H2[i][j])
    support.append(dict(order=n,targets=targets,cover_dimension=sum(H2[i][j] for i,j in targets)))
assert support[2]['targets']==[] and support[3]['cover_dimension']==76
print(json.dumps(dict(cases=allout,obstruction_path_support=support,formal_extension_through_order=4,
                      fifth_order_computed=False,actual_bundle_proved=False,
                      scope='Smooth fixed tetraquadric; top shifted Cech projection independent of defining polynomial; no stability or Yukawa claim'),indent=2))
