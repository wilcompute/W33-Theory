"""Nonperturbative Ritz solver in the cyclic flux sector. Stripped coupling."""
import numpy as np, scipy.linalg as la, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from toe_20261216_eighth import graph,original,P
import json,itertools
def solve(m):
    E=graph()[0];L=original(E);L=L[~np.any(L[:,m],axis=1)]
    keep=[i for i in range(160) if i not in m]
    V=[i for i in range(80) if all(i not in E[j] for j in m)]
    # Encode on independent octagon coordinates. Difference digits bounded by 8.
    _,r,p=la.qr(L.T,pivoting=True,mode='economic')
    assert sum(abs(r.diagonal())>1e-7)==78
    codes=[sum(int(x)<<(5*j) for j,x in enumerate(row)) for row in L[p[:78]].T]
    G=L.T@L
    B=np.zeros((80,160),int)
    for e in keep:
        a,b=E[e];B[a,e]=1;B[b,e]=-1
    q=np.array([(1 if i<40 else -1) if i in V else 0 for i in range(80)])
    route=la.lstsq(B,q)[0]
    assert np.linalg.norm(B@route-q)<1e-10
    states={0:0}
    rows=[]
    for level in [1,2]:
        for e in keep:
            for s in [-1,1]:
                states[s*codes[e]]=int(G[e,e])
        if level==2:
            for e,f in itertools.combinations_with_replacement(keep,2):
                for s,t in itertools.product([-1,1],repeat=2):
                    key=s*codes[e]+t*codes[f]
                    val=int(G[e,e]+G[f,f]+2*s*t*G[e,f])
                    assert states.setdefault(key,val)==val
        index={v:i for i,v in enumerate(states)}
        d=np.array(list(states.values()),float)
        I=[];J=[];F=[];T=[]
        for e in keep:
            for k in range(1,2*level+1):
                step=k*codes[e]
                for key,i in index.items():
                    j=index.get(key+step)
                    if j is not None:
                        I.append(i);J.append(j);F.append((-1)**k/k**2);T.append(k*route[e])
        print(m,level,len(d),len(I),flush=True)
        for theta in [0,0.25,0.5]:
            H=sp.csr_matrix((np.array(F)*np.exp(1j*theta*np.array(T)),(I,J)),shape=(len(d),len(d)))
            H=H+H.getH()
            for x in [1,4,8,16]:
                A=sp.diags(d)+x*H
                y,v=eigsh(A,k=1,which='SA',tol=1e-12,v0=np.random.default_rng(77).normal(size=len(d)))
                err=la.norm(A@v[:,0]-y[0]*v[:,0])
                assert err<1e-7
                rows.append(dict(level=level,dim=len(d),theta=theta,x=x,energy=y[0],residual=err))
        for x in [1,4,8,16]:
            a,b,c=[r['energy'] for r in rows if r['x']==x and r['level']==level]
            print(x,a,b-a,c-a,flush=True)
    return dict(marks=m,rows=rows)
if __name__=='__main__':
    out=[solve(m) for m in [[0,4,8],[59,93,139]]]
    (P/'toe_20261216_galerkin_results.json').write_text(json.dumps(out,indent=2)+'\n')
