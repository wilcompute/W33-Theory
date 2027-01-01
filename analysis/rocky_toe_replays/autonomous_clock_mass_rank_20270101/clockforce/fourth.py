"""Fourth-order clock-exchange force without the exponential many-clock sector."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import cg,LinearOperator
from scipy.linalg import eigh
from itertools import combinations
from pathlib import Path
from clockforce import sector,graph,cube,ccoef,dcoef
import json

def pair_graph(n,edges):
    pair=np.array(list(combinations(range(n),2)),dtype=np.int32);N=len(pair)
    adj=[[] for _ in range(n)]
    for i,j,w in edges:adj[i].append((j,w));adj[j].append((i,w))
    def ix(a,b):
        if a>b:a,b=b,a
        return a*(2*n-a-1)//2+b-a-1
    r=[];c=[];v=[];yd=np.zeros(N)
    for ii,(a,b) in enumerate(pair):
        for x,w in adj[a]:
            if x==b:continue
            r.append(ii);c.append(ix(int(x),int(b)));v.append(-w);yd[ii]+=w
        for x,w in adj[b]:
            if x==a:continue
            r.append(ii);c.append(ix(int(a),int(x)));v.append(-w);yd[ii]+=w
    r.extend(range(N));c.extend(range(N));v.extend(yd)
    A=coo_matrix((v,(r,c)),shape=(N,N)).tocsr()
    assert (A-A.T).nnz==0
    return pair,A,yd

def gram_apply(n,k,pair,v):
    def falling(r):
        out=1.
        for x in range(r): out*=max(0,k-x)/(n-x)
        return out
    p2,p3,p4=map(falling,(2,3,4));i,j=pair.T
    sums=np.bincount(i,weights=v,minlength=n)+np.bincount(j,weights=v,minlength=n)
    return (p2-2*p3+p4)*v+(p3-p4)*(sums[i]+sums[j])+p4*np.sum(v)

def compute(n,k,edges,m,pairdata=None,a=None):
    m=m-m.mean()
    if a is None:a=np.linalg.pinv(graph(n,edges),hermitian=True)@m
    c=ccoef(n,k)
    if pairdata is None:pairdata=pair_graph(n,edges)
    pair,L,diag=pairdata
    i,j=pair.T
    b=m[i]*a[j]+m[j]*a[i]+(m[i]*a[i]+m[j]*a[j])/(k-1)
    b-=b.mean()
    # Pseudoinverse on mean-zero sector. Project out any floating constant drift.
    B=LinearOperator(L.shape,matvec=lambda x:L@x+np.full(len(x),x.mean()),dtype=float)
    P=LinearOperator(L.shape,matvec=lambda x:x/diag,dtype=float)
    y,info=cg(B,b,M=P,rtol=1e-11,atol=1e-14,maxiter=10000);assert info==0
    y-=y.mean()
    residual=float(np.linalg.norm(L@y-b)/max(1.,np.linalg.norm(b)));assert residual<1e-9
    va=float(c*m@a);vb=float(c*a@a)
    raw=float(b@gram_apply(n,k,pair,y))
    return dict(second=-va,third=float(dcoef(n,k)*np.sum(m*a*a)),fourth=-raw+va*vb,unconnected=raw,disconnected=va*vb,pair_dimension=len(pair),pair_residual=residual)

def full(n,k,edges,m):
    H,Z=sector(n,k,edges);H=H.toarray();K=np.linalg.pinv(H,hermitian=True);m=m-m.mean()
    V=Z@m;src=V/np.sqrt(len(V));w=K@src;B=V*w;B-=B.mean()
    return float(-B@K@B+(src@w)*(w@w))

def main():
    rows=[];rng=np.random.default_rng(987)
    for n in (4,6,8,10):
        edges=[(i,(i+1)%n,1.+(i%3)/4)for i in range(n)]+[(0,n//2,.7)]
        for k in sorted({2,n//2,n-1}):
            m=rng.normal(size=n)
            r=compute(n,k,edges,m);f=full(n,k,edges,m);assert abs(f-r['fourth'])<1e-9
            rows.append(dict(n=n,k=k,full_dimension=int(__import__('math').comb(n,k)),**r,full_fourth=f,full_residual=abs(f-r['fourth'])))
    # finite volume weak field diagnostic at half filling, no exponential clock enumeration
    grid=[]
    for side in (2,3,4,6,8):
        pts,E=cube(side);n=len(pts);k=n//2;ix={p:i for i,p in enumerate(pts)}
        P=pair_graph(n,E)
        # For cubic side>=3 use exact spectral Fourier inverse in one-body graph.
        den=2*(3-np.cos(2*np.pi*np.arange(side)/side)[:,None,None]-np.cos(2*np.pi*np.arange(side)/side)[None,:,None]-np.cos(2*np.pi*np.arange(side)/side)[None,None,:]);den[0,0,0]=np.inf
        if side==2:den/=2
        def inv(m):
            return np.fft.ifftn(np.fft.fftn(m.reshape((side,)*3))/den).real.ravel()
        a=np.zeros(n);a[0]=1
        b=np.zeros(n);b[ix[(1,0,0)]]=1
        f=[compute(n,k,E,m,P,inv(m)) for m in (a,b,a+b)]
        row=dict(side=side,n=n,k=k,controls=f,pair_second=f[2]['second']-f[0]['second']-f[1]['second'],pair_fourth=f[2]['fourth']-f[0]['fourth']-f[1]['fourth'])
        print('grid',side,row['pair_second'],row['pair_fourth'],flush=True);grid.append(row)
    out=dict(full_checks=rows,finite_volume=grid,scope='Exact Taylor coefficients of static fixed-density clock swap, not volume-uniform convergence at fixed coupling.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS fourth-order two-label reduction')
if __name__=='__main__':main()
