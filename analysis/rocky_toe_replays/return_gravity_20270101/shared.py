import sys
import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/x) for x in ('record_sector_20270101','exchange_hierarchy_20270101')]
from vacuum import coins,gaps,n
from sectors import dims,step
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
def blocks(F,S):
    occ=list(it.combinations(range(4),2))
    states=[]
    bg=np.array([1,0,1,0])
    for cells in it.product(occ,repeat=F):
        d=np.bincount(np.ravel(cells),minlength=4)-F*bg
        for start in range(-S,S+1,2):
            flux=start+2*np.cumsum(d)
            if abs(flux).max()<=S:states.append((tuple(flux),cells))
    index={s:i for i,s in enumerate(states)}
    T=[[],[]];diag=[];D=[]
    for k,(e,cells) in enumerate(states):
        D.append(np.dot(e,e)/4)
        diag.append([sum(1-2*bg[i] for i in q) for q in cells])
        for i,j in enumerate([1,2,3,0]):
            if e[i]==S:continue
            z=list(e);z[i]+=2
            for a,occ in enumerate(cells):
                if j not in occ or i in occ:continue
                v=list(cells);v[a]=tuple(sorted((set(occ)-{j})|{i}))
                l=index[tuple(z),tuple(v)]
                sign=-1 if i==3 else 1
                t=-sign*np.sqrt((S-e[i])*(S+e[i]+2))/(S+1)
                T[i%2].extend([(k,l,t),(l,k,t)])
    def build(rows):
        i,j,x=zip(*rows)
        return csr_matrix((x,(i,j)),shape=(len(states),)*2)
    return [build(r) for r in T],np.array(diag),np.array(D)
def run(S):
    (A,B),M,D=blocks(5,S)
    print(S,len(D))
    h=.5
    models={'uniform':(n,n),'positive':coins(.5,0),'return':coins(1,0),'sea':coins(1,np.pi/6),'free':(np.eye(3)[0],np.eye(3)[1])}
    out=[]
    for tag,(a,b) in models.items():
        g=gaps(a,b)
        for pick,m in [('low',[min(q) for q in g]),('mean',[np.mean(q) for q in g])]:
            for law,v in [('equal',np.ones(3)),('overlap',3*a*b),('rms',np.sqrt(1.5*(a*a+b*b)))]:
                energies=[]
                for i,j in it.combinations(range(3),2):
                    K=h*(A*v[i]+B*v[j])
                    U=diags(M@m+6*h*h/(49*((S+1)/2)**2)*D)
                    H=K+U
                    initial=np.random.default_rng(123).normal(size=len(D))
                    e,w=eigsh(H,k=1,which='SA',v0=initial,tol=1.e-11)
                    assert np.linalg.norm(H@w-e*w)<1.e-8
                    energies.append(float(e[0]))
                out.append(dict(spin2=S,dimension=len(D),model=tag,pick=pick,law=law,E=float(np.mean(energies))))
        # Average actual five-branch energies before comparing with averaged masses.
        E=[]
        for i,j in it.combinations(range(3),2):
            v=3*a*b
            K=h*(A*v[i]+B*v[j])
            for m in it.product(*(q[::4] for q in g)):
                H=K+diags(M@m+6*h*h/(49*((S+1)/2)**2)*D)
                if S==1:E.append(float(np.linalg.eigvalsh(H.toarray())[0]))
                elif K.nnz:
                    e,w=eigsh(csr_matrix(H),k=1,which='SA',v0=initial,tol=1.e-10)
                    assert np.linalg.norm(H@w-e*w)<1.e-8
                    E.append(float(e[0]))
                else:E.append(float(H.diagonal().min()))
        out.append(dict(spin2=S,dimension=len(D),model=tag,pick='branch',law='overlap',E=float(np.mean(E))))
        print(S,tag,out[-1]['E'],flush=True)
    return out
if __name__=='__main__':
    out=run(1)+run(2)
    print([min((x['E'],x['model']) for x in out if (x['spin2'],x['pick'],x['law'])==v)[1] for v in it.product((1,2),('low','mean'),('equal','overlap','rms'))])
    (p/'shared.json').write_text(json.dumps(out,indent=1)+'\n')
