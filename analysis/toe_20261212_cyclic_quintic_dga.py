"""Fifth-order cover Maurer-Cartan tests in tensor Cech-Koszul DGA.
Uses previous cochain helpers, but not their executed example.
"""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_cyclic_tertiary_cech.py').read_text(encoding='utf-8').split('allout=[]')[0])
from itertools import product
from collections import defaultdict
# F invariant under simultaneous sign and chart inversion. Use even exponents.
rng=np.random.default_rng(221)
coeff={}
for ex in product((0,2),repeat=4):
    if ex not in coeff:coeff[ex]=coeff[tuple(2-n for n in ex)]=int(rng.integers(1,20))
Fpoly=coh((2,2,2,2),np.array([coeff.get(a,0) for a in product(range(3),repeat=4)]).reshape((3,)*4))
assert not d(Fpoly)
def sign(A):
    return (-1)**deg(next(iter(A))) if A else 1
def delta(A):
    return mul(A,Fpoly) if sign(A)==1 else add((-1,mul(A,Fpoly)))
def plus(*args):
    return tuple(add(*[(c,a[i]) for c,a in args]) for i in (0,1))
def D(A):
    a,b=A;return add((1,d(a)),(1,delta(b))),d(b)
def M(A,B):
    a,b=A;c,e=B
    return mul(a,c),add((1,mul(a,e)),(sign(c),mul(b,c)))
def H(A,i,j):
    a,b=A;k=line(i,j);l=line(i,j,2)
    y=hom(b,l)
    return hom(add((1,a),(-1,delta(y))),k),y
def P(A,i,j):
    a,b=A;k=line(i,j);l=line(i,j,2)
    return proj(add((1,a),(-1,delta(hom(b,l)))),k),proj(b,l)
def iszero(A):return not A[0] and not A[1]
def lift(A,i,j):
    h=H(A,i,j);assert iszero(plus((1,D(h)),(-1,A),(1,P(A,i,j)))) or iszero(plus((1,D(h)),(-1,A)))
    return h
def accum(out,k,v):
    out[k]=plus((1,out.get(k,({},{}))),(1,v))
def prodmat(A,B):
    out={}
    for (i,j),a in A.items():
        for (u,k),b in B.items():
            if i==k:accum(out,(u,j),M(a,b))
    return {k:v for k,v in out.items() if not iszero(v)}
def mulmat(A,B):
    # A arrows i->j and B u->i, cochain composition A*B.
    return prodmat(A,B)
def cochain_mc(a,b,rv):
    arrows={}
    for j in (1,2):
        e=coh(line(0,j,2),(E@a).reshape(2,4))
        # Shifted degree2 e; ambient correction kills delta e.
        de=delta(e);assert not proj(de,line(0,j))
        arrows[0,j]=(add((-1,hom(de,line(0,j)))),e)
        arrows[j,3]=(coh(line(j,3),(F@b).reshape(3,2,2)),{})
    arrows[3,0]=(coh(line(3,0),(R@rv).reshape(3,2,2,3)),{})
    assert all(iszero(D(v)) for v in arrows.values())
    order=[{},arrows];results=[]
    for n in range(2,6):
        obs={}
        for k in range(1,n):
            for ij,v in mulmat(order[k],order[n-k]).items():accum(obs,ij,v)
        assert all(iszero(D(v)) for v in obs.values()),n
        projected={ij:P(v,*ij) for ij,v in obs.items()}
        nonzero={str(ij):[len(w[0]),len(w[1])] for ij,w in projected.items() if not iszero(w)}
        results.append(dict(order=n,cochain_terms=sum(len(v[0])+len(v[1]) for v in obs.values()),nonzero_projections=nonzero))
        if nonzero:break
        nxt={ij:plus((-1,H(v,*ij))) for ij,v in obs.items()}
        assert all(iszero(plus((1,D(nxt[ij])),(1,v))) for ij,v in obs.items()),n
        order.append(nxt)
    return results
out=[]
for a,b,ker in cases:
    for rv in [ker[0],ker[1],list(np.array(ker[0])+np.array(ker[1]))]:
        row=cochain_mc(a,b,rv)
        out.append(dict(top=list(a),reverse=list(map(int,rv)),results=row))
        print('case',a,rv,[(x['order'],x['nonzero_projections']) for x in row],flush=True)
Path(__file__).resolve().parents[1].joinpath('data/toe_20261212_cyclic_quintic_dga.json').write_text(json.dumps(dict(polynomial=[(list(k),v) for k,v in coeff.items()],cover_tests=out,scope='specific invariant polynomial; smoothness not tested; homotopy choices on cover not equivariant; nonzero fifth obstruction not an intrinsic no-go'),indent=2),encoding='utf-8')
