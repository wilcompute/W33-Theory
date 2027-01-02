"""Integer reduction of doubled cubic square complex and exact pi-flux topological criterion."""
from collections import Counter
import itertools as it,math
from pathlib import Path
import json
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def sub(x,y):return add(x,neg(y))
def clean(c):return {k:v for k,v in c.items()if v}
def dirs(d):return [(0,)*d]+[tuple(int(i==j)for i in range(d))for j in range(d)]+[tuple(-int(i==j)for i in range(d))for j in range(d)]
def canon(c):return min(tuple(sorted((sub(x,s),i,a*o)for x,i,a in c))for s,_,_ in c for o in (1,-1))
def squares(d):
    D=dirs(d);n=len(D);lookup={v:i for i,v in enumerate(D)};z=(0,)*d
    ans=set()
    for i,j,k in it.product(range(n),repeat=3):
        a=sub(D[i],D[j]);l=lookup.get(add(a,D[k]))
        if l is None or i==j or j==k or k==l or l==i:continue
        ans.add(canon([(z,i,1),(a,j,-1),(a,k,1),(z,l,-1)]))
    assert len(ans)==d*d
    return sorted(ans)
def reduce(c,d):
    D=dirs(d);out=Counter()
    for x,i,a in c:
        if i==0:continue
        if i>d:
            x=add(x,D[i]);i-=d;a=-a
        out[x,i]+=a
    return tuple(sorted((x,i,a)for (x,i),a in clean(out).items()))
def shifted(c,x,s):return tuple(sorted((add(y,x),i,a*s)for y,i,a in c))
def axis(c,d):
    # square boundary with +negative edge at (x, d+i)
    x,i=c;D=dirs(d);y=add(x,D[i]);return [(x,i,1),(y,i-d,1),(x,0,-1),(y,0,-1)]
def relations(d):
    sq=squares(d);classes={};zeros=[]
    for c in sq:
        r=reduce(c,d)
        if not r:zeros.append(c);continue
        std=canon(r);assert len(std)==4
        classes.setdefault(std,[]).append(c)
    assert len(zeros)==d and len(classes)==d*(d-1)//2
    assert all(len(v)==2 for v in classes.values())
    hist=Counter()
    for r,cases in classes.items():
        # both reduce to same normalized square after affine orientation
        C=[]
        for c in cases:
            rr=reduce(c,d);matched=None
            for a,i,_ in rr:
                for b,j,_ in r:
                    if i!=j:continue
                    for sg in [-1,1]:
                        if shifted(rr,sub(b,a),sg)==r:matched=shifted(c,sub(b,a),sg);break
                    if matched:break
                if matched:break
            assert matched is not None;C.append(matched)
        diff=Counter()
        for c,sg in zip(C,[1,-1]):
            for x,i,a in c:diff[x,i]+=sg*a
        n=2
        for (x,i),a in list(diff.items()):
            if i>d and a:
                for y,j,b in axis((x,i),d):diff[y,j]-=a*b
                n+=abs(a)
        assert not clean(diff);hist[n]+=1
    return dict(d=d,squares=len(sq),axis_faces=len(zeros),ordinary_face_classes=len(classes),duplicate_local_2cycle_face_counts=dict(hist))
def rank2(rows):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in B:x^=B[k]
            else:B[k]=x;break
    return len(B)
def finite(shape):
    d=len(shape);D=dirs(d);n=2*d+1;coords=list(it.product(*(range(l)for l in shape)));N=len(coords);idx={x:i for i,x in enumerate(coords)};rows=[]
    def mod(x):return tuple(a%b for a,b in zip(x,shape))
    for x,c in it.product(coords,squares(d)):
        r=0
        for y,i,a in c:r^=1<<(idx[mod(add(x,y))]*n+i)
        rows.append(r)
    r=rank2(rows);ra=rank2([2*x+1 for x in rows]);expected=(n-2)*N+1-d
    assert r==expected
    odd=sum(l%2 for l in shape)
    assert (r==ra)==(odd<=1)
    # Explicit all-pi signing: order all even directions before the possible final odd.
    if odd<=1:
        order=sorted(range(d),key=lambda i:shape[i]%2);pos={x:i for i,x in enumerate(order)}
        def plus(x,i):return (-1)**sum(x[j]for j in range(d) if pos[j]<pos[i])
        def sign(x,i):
            if i==0:return 1
            if i<=d:return plus(x,i-1)
            return -plus(mod(add(x,D[i])),i-d-1)
        for x,c in it.product(coords,squares(d)):
            assert math.prod(sign(mod(add(x,y)),i)for y,i,a in c)==-1
    return dict(shape=shape,vertices=2*N,edges=n*N,faces=len(rows),face_rank=r,aug_rank=ra,
                H1_rank=n*N-(2*N-1)-r,H2_rank=len(rows)-r,
                pi_exists=r==ra,pi_gauge_classes=2**d if r==ra else 0)
def main():
    shapes=[(2,),(3,),(4,),(2,2),(2,3),(3,3),(4,5),(3,5),(2,2,2),(2,2,3),(2,3,3),(3,3,3),(4,3,2),(3,2,5),(2,2,2,3),(2,2,3,3),(2,)*5]
    out=dict(integer_local=[relations(d)for d in range(1,7)],finite_binary=[finite(s)for s in shapes],scope='Integer local elimination proof and independent finite mod-2 tests; no interacting photon claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
