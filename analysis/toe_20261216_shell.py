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
    from array import array
    def insert(es,h):
        key=sum(codes[e]*a for e,a in zip(es,h))
        val=sum(int(G[e,f])*s*t for e,s in zip(es,h) for f,t in zip(es,h))
        assert states.setdefault(key,val)==val
    signs=[-1,1]
    for e in keep:
        for s in signs:insert([e],[s])
    for pair in itertools.combinations_with_replacement(keep,2):
        for h in itertools.product(signs,repeat=2):insert(pair,h)
    sizes=[len(states)]
    assert sizes[0]==49133
    for t in itertools.combinations_with_replacement(keep,3):
        if len(set(sum((tuple(E[e]) for e in t),())))>4:continue
        if not all(any(i!=j and set(E[e])&set(E[f]) for i,e in enumerate(t)) for j,f in enumerate(t)):continue
        for h in itertools.product(signs,repeat=3):insert(t,h)
    sizes.append(len(states))
    for e,f in itertools.permutations(keep,2):
        for h in itertools.product([-2,2],signs):insert([e,f],h)
    sizes.append(len(states))
    print(m,sizes,flush=True)
    index={v:i for i,v in enumerate(states)}
    d=np.array(list(states.values()),float)
    I=array('i');J=array('i');F=array('d');T=array('d')
    for e in keep:
        for k in range(1,7):
            step=k*codes[e]
            for key,i in index.items():
                j=index.get(key+step)
                if j is not None:
                    I.append(i);J.append(j);F.append((-1)**k/k**2);T.append(k*route[e])
    rows=[]
    for theta in [0,.25]:
        w=np.array(F) if theta==0 else np.array(F)*np.exp(1j*theta*np.array(T))
        H=sp.csr_matrix((w,(I,J)),shape=(len(d),len(d)))
        H=H+H.getH()
        for n in sizes:
            for x in [1,8,16]:
                A=sp.diags(d[:n])+x*H[:n,:n]
                y,v=eigsh(A,k=2 if not theta else 1,which='SA',tol=2e-11,v0=np.random.default_rng(77).normal(size=n))
                err=la.norm(A@v-v*y)
                assert err<1e-6
                row=dict(n=n,x=x,theta=theta,energy=float(y[0]),residual=float(err))
                if theta:row['shift']=float(y[0])-next(r['energy'] for r in rows if r['n']==n and r['x']==x and not r['theta'])
                else:row['gap']=float(y[1]-y[0])
                rows.append(row);print(row,flush=True)
    return rows
if __name__=='__main__':
    import sys
    tag=sys.argv[1]
    rows=solve(list(map(int,tag.split('_'))))
    (P/('toe_20261216_shell_'+tag+'_results.json')).write_text(json.dumps(rows,indent=2)+'\n')
