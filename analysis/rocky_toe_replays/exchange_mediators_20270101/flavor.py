"""Two-term bundle only. Compute ratios with five distinct kinetic sectors."""
import numpy as np,json,itertools
from pathlib import Path
p=Path(__file__).resolve().parent
rows=json.loads((p/'sectors.json').read_text())['rows']
def half(G):
    w,v=np.linalg.eigh(G)
    return (v*w**(-.5))@v.conj().T
def sim(G,x,c,repair):
    A=c*(2-2*np.cos(2*np.pi*x/5)); B=5*c-A
    def H(charge): return G[-charge%5]
    e,f,g=np.eye(3)
    L=g if repair else np.array([0,-A,1+A])
    if repair==2:
        h=e+f
        M=np.diag(h)+c*(2*np.eye(3)+np.outer(np.ones(3),h)+np.outer(h,np.ones(3)))
        L=np.array([c,c,-1-6*c])
        assert np.allclose(L@M[:,:2],0) and np.linalg.matrix_rank(M[:,:2])==2
        assert np.linalg.matrix_rank(np.diag(h)+2*A*np.eye(3))==3
    K=H(-2*x).copy()
    if not repair: K+=np.outer(f,f)*H(-x)[1,1]/A**2
    U=half(H(2*x)).T@np.diag(L+B*L.sum())@half(H(-2*x))
    D=half(H(2*x)).T@np.diag(g+B)@half(K)
    E=half(H(x)).T@np.diag(g+A)@half(H(-x))
    P,u,_=np.linalg.svd(U)
    Q,d,_=np.linalg.svd(D)
    V=P[:,::-1].conj().T@Q[:,::-1]
    r=lambda v:(v[::-1]/v[0]).tolist()
    return dict(up=r(u),down=r(d),lepton=r(np.linalg.svd(E,compute_uv=False)) if repair else None,
                off=abs(V[[0,1,0],[1,2,2]]).tolist(),J=float((V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag))
out=[]
for n,name,t in itertools.product((8,10),('Omega','FS'),('held','train')):
    GG=[np.array(r['gram'],complex) for r in rows if (r['level'],r['measure'],r['part'])==(n,name,t)]
    assert len(GG)==5
    for perm in itertools.permutations(range(3)):
        G=[z[np.ix_(perm,perm)] for z in GG]
        for x in range(1,5):
            for repair in (0,1,2):
                z=sim(G,x,1,repair)
                if repair==1:
                    assert np.max(abs(np.array(z['up'])-z['down']))<1e-10 and max(z['off'])<1e-10
                out.append(dict(level=n,name=name,part=t,perm=perm,x=x,repair=repair,**z))
for flag in (0,1,2):
    a=[r for r in out if r['repair']==flag and r['level']==10 and r['part']=='held']
    for k in ['up','down','off','J']:
        v=np.array([r[k] for r in a])
        print(flag,k,v.min(0),v.max(0))
(p/'flavor.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
