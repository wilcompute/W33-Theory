"""Exact min-plus trace for antiferromagnetic 3-color defect energy.
Triangular torus: steps (1,0), (0,1), (1,1), periods >=3.
"""
import itertools, json, sys
import numpy as np

def scan(w, lengths):
    rows=np.array(list(itertools.product(range(3),repeat=w)),dtype=np.int16)
    h=(rows==np.roll(rows,-1,axis=1)).sum(axis=1)
    t=(rows[:,None,:]==rows[None,:,:]).sum(axis=2)+(rows[:,None,:]==np.roll(rows,-1,axis=1)[None,:,:]).sum(axis=2)+h[None,:]
    t=t.astype(np.int16)
    # All color permutations preserve energy. A row's first appearances
    # can be relabeled 0,1,2; only one representative per orbit is needed.
    def canonical(r):
        d={};return tuple(d.setdefault(int(x),len(d)) for x in r)
    starts=[i for i,r in enumerate(rows) if tuple(r)==canonical(r)]
    dist=np.full((len(starts),len(rows)),30000,dtype=np.int16)
    dist[np.arange(len(starts)),starts]=0
    out={}
    for n in range(1,max(lengths)+1):
        # independent exact integer DP; chunk to keep memory bounded
        dist=np.concatenate([(dist[a:a+8,:,None]+t[None,:,:]).min(axis=1) for a in range(0,len(starts),8)])
        if n in lengths:
            val=int(dist[np.arange(len(starts)),starts].min())
            out[n]=val
    return out

def bounds(w,n):
    # Any horizontal strip (two rows, all its triangles) has a defect
    # if 3 does not divide w. A strip with no bad cross edges has an
    # even number of bad horizontal edges (sign flips on its zigzag).
    # Hence weighted defect count h(a)+h(b)+2*cross >= 2.
    a=n if w%3 else 0
    b=w if n%3 else 0
    # affine seam c(i,j)=i+j mod 3 gives an explicit upper bound
    def c(i,j):return (i%w+j%n)%3
    upper=sum(c(i,j)==c(i+di,j+dj) for i in range(w) for j in range(n) for di,dj in [(1,0),(0,1),(1,1)])
    return max(a,b),upper

def flux_zero_counts(w,n):
    # Gauge a_e is +h_x,+h_y on wraps. On the universal cover,
    # the only rainbow colorings are s*(i+j)+b, s=+/-1.
    return {f"{hx},{hy}":sum(3 for s in (1,-1) if (hx+s*w)%3==0 and (hy+s*n)%3==0)
            for hx in range(3) for hy in range(3)}

def brute_flux(w,n):
    """Independent exhaustive color assignment scan; only tiny tori."""
    vals=np.arange(3**(w*n),dtype=np.int64)
    c=(vals[:,None]//(3**np.arange(w*n,dtype=np.int64)))%3
    edges=[(i*n+j,((i+di)%w)*n+(j+dj)%n,(i+di)//w,(j+dj)//n)
           for i in range(w) for j in range(n) for di,dj in [(1,0),(0,1),(1,1)]]
    out={}
    for hx,hy in itertools.product(range(3),repeat=2):
        valid=np.ones(len(vals),dtype=bool)
        for u,v,x,y in edges:
            valid &= ((c[:,v]-c[:,u]-hx*x-hy*y)%3 != 0)
        out[f"{hx},{hy}"]=int(valid.sum())
    assert out==flux_zero_counts(w,n)
    return out

def run(widths=(3,4,5),lengths=tuple(range(3,13))):
    out=[]
    for w in widths:
        for n,val in scan(w,lengths).items():
            lo,hi=bounds(w,n)
            assert lo<=val<=hi and (val==0)==(w%3==n%3==0)
            out.append(dict(width=w,length=n,min_uncaged=val,strip_lower=lo,affine_upper=hi))
    return out
if __name__=='__main__':
    widths=tuple(map(int,sys.argv[1:])) or (3,4,5)
    print(json.dumps(dict(defects=run(widths),flux_sectors={f"{w}x{n}":flux_zero_counts(w,n) for w in widths for n in range(3,13)},brute_flux={f"{w}x{n}":brute_flux(w,n) for w,n in [(3,3),(3,4)]}),indent=2))
