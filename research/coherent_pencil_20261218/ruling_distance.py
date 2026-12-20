"""Does the order-192 group act on each smooth ruling orbit?"""
from ruling_orbits import schreier,geometry
from tomo_transport import close
import numpy as np,json,itertools
def lifts():
    T,H,key=schreier(True)
    _,_,_,D,chi=geometry()
    ix=np.where(chi.diagonal()==1)[0]
    L=np.array([a@b for a,b in itertools.combinations(D,2)])
    index={};lines=[]
    for i,j in itertools.combinations(range(8),2):
        for s in (-1,1):
            a=np.eye(16)[ix[i]]+1j*s*np.eye(16)[ix[j]]
            if not np.isclose(np.linalg.norm((L@a)@a.conj())**2,8):continue
            Y=D@a;P=Y.T@Y.conj()/4
            if not any(np.allclose(P,Q) for Q in lines):lines.append(P)
            k=next(k for k,Q in enumerate(lines) if np.allclose(P,Q))
            index[i,j,s]=index[j,i,-s]=k
    pairs=[];image=set();kernel=[]
    for h in H:
        p=abs(h).argmax(0);s=h.sum(0)
        q={a:index[p[i],p[j],t*s[i]*s[j]] for (i,j,t),a in index.items()}
        assert all(q[a]==index[p[i],p[j],t*s[i]*s[j]] for (i,j,t),a in index.items())
        g=tuple(q[i] for i in range(12));image.add(g);pairs.append((h,g))
        if g==tuple(range(12)):kernel.append(h)
    with open('octa_action.json') as f:W=close([tuple(i-1 for i in g) for g in json.load(f)['generators']])
    assert W==image
    with open('ruling_orbits.json') as f:v=np.array(json.load(f)['smooth'][1]['rep'])
    P=np.eye(8,dtype=np.int8)[abs(v)-1]*np.sign(v[:,None]).astype(np.int8)
    with open('anchor_triplet.json') as f:X=np.array(json.load(f)['contrast'])
    with open('ray_coordinates.json') as f:R=json.load(f)['coordinates']
    def mat(g):
        a=[R.index(sorted(sorted(g[i] for i in b) for b in o)) for o in R]
        return X.T@X[a]//8
    ms={p:tuple(mat(p).ravel()) for p in image}
    F={m:{} for m in set(ms.values())}
    for h,p in pairs:
        B=h@P
        F[ms[p]][key(B)]=B@T@B.T
    assert len(F)==24 and all(len(v)==2 for v in F.values())
    M=np.array(sorted(F)).reshape(-1,3,3)
    Y=np.array([list(F[k].values()) for k in sorted(F)]).reshape(24,2,3,64).astype(int)
    return M,Y

def run():
    M,Y=lifts()
    G=np.einsum('auix,bvjx->abuvij',Y,Y)
    S=(G**2).sum((4,5))
    R=(G**2).sum((2,3,4,5))
    d=np.rint(np.linalg.det(M)).astype(int)
    i=np.where(np.trace(M,axis1=1,axis2=2)==3)[0][0]
    out=[]
    for j,m in enumerate(M):
        out.append([int(d[j]),int(np.trace(m)),int(R[i,j]),sorted(S[i,j].ravel().tolist()),sorted(abs(G[i,j]).ravel().tolist())[-5:]])
    return dict(counts=dict(__import__('collections').Counter(map(str,out))),rank=int(np.linalg.matrix_rank(R)),spectrum=np.linalg.eigvalsh(R).round(5).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))