"""Clutching map of the actual phase bundle on a four-sphere around the triplet."""
from defect import *
from itertools import permutations,product
def frame(x):
    U=W(x)
    e,Q=np.linalg.eigh((U.conj().T-U)/(2j))
    assert e[5]<0<e[6] and e[3]<e[4] and e[7]<e[8]
    return Q[:,4:6],min(e[6]-e[5],e[4]-e[3])
def degree(r,n):
    E=np.eye(5)
    north=frame(r*E[4])[0];south=frame(-r*E[4])[0]
    atlas={}
    gap=2.;overlap=1.
    for v in product(range(-n,n+1,2),repeat=4):
        if max(map(abs,v))!=n:continue
        F0,g=frame(np.r_[v,0]*r/np.linalg.norm(v))
        gap=min(gap,g)
        vec=[]
        for a in (north,south):
            u,d,w=np.linalg.svd(F0.conj().T@a)
            overlap=min(overlap,d.min())
            vec.append(u@w)
        q=(vec[0].conj().T@vec[1])[:,0]
        atlas[v]=np.r_[q.real,q.imag]
    mats=[]
    for i in range(4):
        for j in (-1,1):
            for left in product(range(-n,n,2),repeat=3):
                for order in permutations([l for l in range(4) if l!=i]):
                    v=list(left);v.insert(i,j*n)
                    pts=[v.copy()]
                    for l in order:v[l]+=2;pts.append(v.copy())
                    signs=np.linalg.det(np.array(pts))
                    if signs<0:pts[1],pts[2]=pts[2],pts[1]
                    mats.append(np.array([atlas[tuple(w)] for w in pts]).T)
    M=np.array(mats)
    det=np.linalg.det(M)
    assert min(abs(det))>1.e-9
    targets=np.random.default_rng(1729).normal(size=(4,13))
    uv=np.linalg.solve(M,np.broadcast_to(targets,(len(M),4,13)))
    deg=np.sign(det)@np.all(uv>0,axis=1)
    assert len(set(deg))==1 and abs(deg[0])==1
    return dict(radius=r,n=n,degree=int(deg[0]),gap=float(gap),overlap=float(overlap),cells=len(M))
if __name__=='__main__':
    rows=[degree(r,n) for r in [.01,.06] for n in (4,8)]
    print(rows)
    (p/'charge.json').write_text(json.dumps(rows,indent=1)+'\n')
