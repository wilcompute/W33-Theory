"""Does the order-192 group act on each smooth ruling orbit?"""
from ruling_orbits import schreier,geometry
from tomo_transport import close
import numpy as np,json,itertools
def run():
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
    rows=[]
    with open('ruling_orbits.json') as f:cases=json.load(f)['smooth']
    for r in cases:
        v=np.array(r['rep'])
        P=np.eye(8,dtype=np.int8)[abs(v)-1]*np.sign(v[:,None]).astype(np.int8)
        orbit=len({key(k@P) for k in kernel})
        fix={p for h,p in pairs if key(h@P)==key(P)}
        with open("ray_coordinates.json") as f:relations=json.load(f)['coordinates']
        def invariant(o):return all(sorted(sorted(p[i] for i in b) for b in o)==o for p in fix)
        seeds=[j for j,o in enumerate(relations) if invariant(o)]
        pts=[j for j in range(12) if all(p[j]==j for p in fix)]
        assert len(fix)*r['size']//orbit==192
        with open('anchor_triplet.json') as f:X=np.array(json.load(f)['contrast'])
        M=[]
        for p in fix:
            a=[relations.index(sorted(sorted(p[i] for i in b) for b in o)) for o in relations]
            M.append(X.T@X[a]//8)
        Tmult=round(sum(np.trace(m) for m in M)/len(M))
        Amult=round(sum(np.trace(m)*np.linalg.det(m) for m in M)/len(M))
        rows.append([r['j'],r['size'],orbit,r['size']//orbit,seeds,pts,Tmult,Amult])
    return dict(image=len(image),kernel=len(kernel),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))