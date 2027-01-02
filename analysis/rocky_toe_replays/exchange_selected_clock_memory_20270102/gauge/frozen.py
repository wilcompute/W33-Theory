"""Compact spin-1/2 degree-seven doubled cubic: frozen zero-flux states and sixth-order repair."""
import itertools as it
from collections import Counter
from pathlib import Path
import numpy as np,json,math
D=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def canon(edges):
    return min(tuple(sorted((sub(x,s),i,a*o)for x,i,a in edges))for s,_,_ in edges for o in [1,-1])
def cycles(length):
    """All simple alternating A/B directed loops of specified length in the infinite graph modulo translations and reversal."""
    ans=set();z=(0,0,0)
    def go(side,x,edges,visited):
        for i,d in enumerate(D):
            y=add(x,d)if side==0 else sub(x,d)
            v=(1-side,y)
            e=(x if side==0 else y,i,1 if side==0 else -1)
            if len(edges)==length-1:
                if v==(0,z):ans.add(canon(edges+[e]))
            elif v not in visited:
                go(1-side,y,edges+[e],visited|{v})
    go(0,z,[],{(0,z)})
    return sorted(ans)
def occupancy(signs,orientation=1):
    N=len(signs[0]);shape=(N,)*3;xyz=np.indices(shape)
    occ=np.zeros((7,*shape),dtype=np.int8)
    for i in range(3):
        v=signs[i][xyz[(i+orientation)%3]]
        occ[i+1]=v>0;occ[i+4]=v<0
    return occ
def check(occ,loops):
    shape=occ.shape[1:];n=math.prod(shape)
    assert np.all(occ.sum(axis=0)==3)
    incoming=sum(np.roll(occ[i],d,axis=(0,1,2))for i,d in enumerate(D))
    assert np.all(incoming==3)
    wind=[int((occ[i+1]-occ[i+4]).sum())for i in range(3)]
    found=[];loc=np.zeros(shape,dtype=np.int32)
    for c in loops:
        a=[];b=[]
        for x,i,s in c:
            v=np.roll(occ[i],tuple(-k for k in x),axis=(0,1,2))
            (a if s==1 else b).append(v)
        f=(np.logical_and.reduce(a+[1-v for v in b])|np.logical_and.reduce(b+[1-v for v in a]))
        found.append(int(f.sum()));loc+=f
    return wind,sum(found),int((loc>0).sum()),Counter(found)
def symbolic_count(loops,orientation):
    """Exact finite truth-table classification of all admissible alternating orientations."""
    allow=[]
    for c in loops:
        for direction in (1,-1):
            req=[{}for _ in range(3)];ok=True
            for x,i,a in c:
                if i==0:
                    if a==direction:ok=False;break
                    continue
                b=(i-1)%3;offset=x[(b+orientation)%3];sign=(1 if i<=3 else -1)*a*direction
                if offset in req[b] and req[b][offset]!=sign:ok=False;break
                req[b][offset]=sign
            if ok:allow.append(req)
    return allow

def minimal_loop(d,transition):
    """Construct a contractible 2d alternating loop inside the unit cube at any tuple of interfaces.
    s_i=transition_i*(2*x_{i+1}-1) on this cube; first direction q_i chooses lower/upper side.
    """
    order=None
    # Parity of the number of successors not yet visited; both parities occur for d>=3.
    for candidate in it.permutations(range(d)):
        pos={i:j for j,i in enumerate(candidate)}
        factor=[transition[i]*(-1 if pos[(i+1)%d]>pos[i] else 1)for i in range(d)]
        if math.prod(factor)==1:order=candidate;break
    assert order is not None
    q=[1]*d
    for i in range(d-1):q[i+1]=q[i]*factor[i]
    assert q[-1]==q[0]*factor[-1]
    x=[int(v<0)for v in q];start=x.copy();visited={(0,tuple(x))};side=0
    for r in range(2):
        for i in order:
            mov=q[i]*(-1 if r else 1)
            assert mov==transition[i]*(2*x[(i+1)%d]-1)
            x[i]+=mov;side=1-side
            assert x[i] in [0,1]
            if r==1 and i==order[-1]:
                assert x==start and side==0
            else:
                v=(side,tuple(x));assert v not in visited;visited.add(v)
    return len(visited)
def main():
    squares=cycles(4);hexes=cycles(6)
    assert len(squares)==9
    out=dict(square_classes=len(squares),hexagon_classes=len(hexes),tests=[],sampling=[],symbolic=[],dimension=[])
    for orient in [1,-1]:
        sq=symbolic_count(squares,orient);hx=symbolic_count(hexes,orient)
        assert len(sq)==0 and len(hx)==16
        for req in hx:
            for r in req:
                assert len(r)==2 and max(r)-min(r)==1 and set(r.values())=={-1,1}
        out['symbolic'].append(dict(orientation=orient,square_oriented_clauses=len(sq),hexagon_oriented_clauses=len(hx),clauses=hx))
    for d in range(3,9):
        n=0
        for transition in it.product([-1,1],repeat=d):
            assert minimal_loop(d,transition)==2*d;n+=1
        out['dimension'].append(dict(d=d,minimum_contractible_alternating_loop=2*d,transition_sign_patterns=n))
    for L in [2,4,6,8,12,16,24,32]:
        for kind in ['stripe','checkerboard']:
            s=np.array(([1]*(L//2)+[-1]*(L//2))if kind=='stripe'else [1,-1]*(L//2))
            signs=[s,s,s];occ=occupancy(signs)
            w,n4,_,_=check(occ,squares);_,n6,v6,c6=check(occ,hexes)
            assert w==[0]*3 and n4==0 and n6==2*int(np.sum(s!=np.roll(s,1)))**3
            out['tests'].append(dict(L=L,kind=kind,winding=w,squares=n4,hexagons=n6,hexagon_active_origins=v6,hexagon_hist={str(k):v for k,v in sorted(c6.items())},
               zero_winding_frozen_family_lower_bound=str(2*math.comb(L,L//2)**3)))
    rng=np.random.default_rng(5721)
    for L in [4,6,8,10]:
        for orient in [1,-1]:
            for trial in range(12):
                signs=[rng.permutation([1]*(L//2)+[-1]*(L//2))for i in range(3)]
                changes=[int(np.sum(s!=np.roll(s,1)))for s in signs]
                occ=occupancy(signs,orient);w,n4,_,_=check(occ,squares);_,n6,v6,_=check(occ,hexes)
                assert w==[0]*3 and n4==0 and n6==2*math.prod(changes)
                out['sampling'].append(dict(L=L,orient=orient,changes=changes,hexagons=n6,ratio=n6/math.prod(changes)))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('cycle classes',len(squares),len(hexes),'test counts',[(x['L'],x['kind'],x['hexagons'])for x in out['tests']])
    print('ratios',sorted(set(x['ratio']for x in out['sampling'])))
if __name__=='__main__':main()
