from pathlib import Path
import sys,json,numpy as np
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/x) for x in ('record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101')]
from sectors import step,dims,C,t,reps,key,X
from vacuum import coins
from shared import blocks, it, diags, eigsh, n
from scipy.linalg import eigvalsh
def mean_m(a,b):return np.array([np.mean(q) for q in __import__('vacuum').gaps(a,b)])
def models():return [(n,n),coins(.5,0),coins(1,0),coins(1,np.pi/6),(np.eye(3)[0],np.eye(3)[1])]
def scan(S):
    (A,B),M,D=blocks(5,S)
    D-=min(D)
    keep=D==0
    print(S,len(D),sum(keep),flush=True)
    results=[]
    for a,b in models():
        g=__import__('vacuum').gaps(a,b)
        rows=np.array(list(it.product(*(q[::4] for q in g))))
        v=3*a*b
        E=[];bounds=[];scan=[]
        for i,j in it.combinations(range(3),2):
            T=.5*(A*v[i]+B*v[j])
            U=T[keep,:][:,keep].toarray()
            Y=T[keep,:][:,~keep]
            z=float(eigvalsh((Y@Y.T).toarray())[-1])
            # asymptotic uniform-in-spin upper bound on leakage squared
            z/=1-1/((S+1)/2)**2 if S%2 else 1-1/(S+1)**2
            E.append(np.mean([eigvalsh(U+np.diag(M[keep]@m))[0] for m in rows]))
            bounds.append([z,5*(v[i]+v[j])])
            seq=[]
            for k in [1.5/(49*((S+1)/2)**2),.25,1,4,16,64]:
                H=T+diags(M@mean_m(a,b)+k*D)
                e,w=eigsh(H,k=1,which='SA',tol=1.e-10,v0=np.random.default_rng(123).normal(size=len(D)))
                assert np.linalg.norm(H@w-e*w)<1.e-7
                seq.append([float(e[0]),float(np.sum(w[~keep]**2))])
            scan.append(seq)
        results.append(dict(limit=float(np.mean(E)),bounds=bounds,mean_scan=np.mean(scan,axis=0).tolist()))
    print([r['limit'] for r in results],np.argmin([np.array(r['mean_scan'])[:,0] for r in results],axis=0),flush=True)
    return results
if __name__=='__main__':
    out={S:scan(S) for S in [2,3]}
    for S in [2,3]:
        rows=out[S];best=min(q['limit'] for q in rows)
        for q in rows:
            h=max(b for z,b in q['bounds'])
            q['sufficient']=None if q['limit']==best else (h+np.mean([z for z,b in q['bounds']])/(q['limit']-best))/(2 if S%2 else 1)
        print([q['sufficient'] for q in rows])
    (p/'flux.json').write_text(json.dumps(out,indent=1)+'\n')
