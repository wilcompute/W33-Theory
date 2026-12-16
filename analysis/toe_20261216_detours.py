"""Three independent probes: phase winding, erasure and shutter interference."""
from toe_20261216_exchange import read,E,P
import numpy as np,json,itertools
from sympy import Matrix
from collections import Counter
def flux(m):
    V=sorted(set(range(80))-{v for i in m for v in E[i]})
    edges={k:(V.index(i),V.index(j)-37) for k,(i,j) in enumerate(E) if i in V and j in V}
    H=np.zeros((37,37),int)
    for i,j in edges.values():H[i,j]=1
    assert Matrix(H).rank()==25
    S=[]
    for k,(i,j) in edges.items():
        H[i,j]=-1
        if np.linalg.matrix_rank(H)>25+len(S):S.append(k)
        else:H[i,j]=1
        if len(S)==12:break
    assert len(S)==12
    det=int(Matrix(H).det(method='domain-ge'))
    assert det!=0 and det%4096==0
    # With fixed signs elsewhere the determinant is affine in one phase z.
    B=Matrix(H).inv()*det
    hist=Counter();slopes=[]
    for k,(i,j) in edges.items():
        s=int(B[j,i])*int(H[i,j])
        a=det-s
        hist['winding' if abs(s)>abs(a) else 'zero' if abs(s)<abs(a) else 'touch']+=1
        slopes.append([k,a,s])
    return dict(m=m,flipped=S,det=det,winding_counts=hist,affine=slopes)
def erase(r):
    V=sorted(set(range(80))-{v for i in r['marks'] for v in E[i]})
    B=np.array([[int((min(v,w),max(v,w)) in E) for w in r['branches']]+[int(v<40)] for v in V])
    U=74*B-B.sum(0)
    types=np.unique(U,axis=0)
    best=75
    for t in itertools.combinations(types,3):
        b=Matrix(np.array(t))
        if b.rank()!=3:continue
        u=b.nullspace()[0]
        support=[V[i] for i,x in enumerate(Matrix(U)*u) if x]
        if len(support)<best:best=len(support);witness=support
    Q=np.linalg.qr(U)[0]
    p=(Q*Q).sum(1)
    assert np.all(p>0) and best>1
    return dict(m=r['marks'],minimum_support=best,witness=witness,max_erased_probability=float(p.max()),
                min_peak=float(p.min()),worst_site=V[int(p.argmax())])
def optical():
    V=sorted(set(range(80))-{v for i in [59,93,139] for v in E[i]})
    # Three internal shutters, fourth path left open as background.
    shutters=[(9,70),(13,49),(27,73)]
    times=[.25,.5,1.,2.,3.]
    paths=[];counts=[];I=np.zeros(len(times))
    for mask in range(8):
        H=np.zeros((80,80),np.int64)
        for i,j in E:
            if i in V and j in V and ((i,j) not in shutters or mask>>shutters.index((i,j))&1):H[i,j]=H[j,i]=1
        w,Q=np.linalg.eigh(H)
        p=abs(np.exp(-1j*np.outer(times,w))@(Q[3]*Q[21]))**2
        I+=(-1)**(3-mask.bit_count())*p
        y=np.eye(80,dtype=np.int64)[3];vals=[]
        for _ in range(19):
            vals.append(int(y[21]));y=y@H
        assert vals[4]==1+mask.bit_count()
        counts.append(vals)
    from fractions import Fraction as F
    from math import factorial
    def coef(n):
        return sum((-1)**(23-s.bit_count()+(n//2-j))*F(a[j]*a[n-j],factorial(j)*factorial(n-j))
                   for s,a in enumerate(counts) for j in range(n+1))
    series={n:str(coef(n)) for n in range(0,19,2)}
    return dict(shutters=shutters,times=times,I3=I.tolist(),series=series,counts=counts)
if __name__=='__main__':
    frames=json.loads((P/'toe_20261216_frame_results.json').read_text())
    f=[flux(r['deleted']) for r in read('matching_law')['orbits']]
    e=[erase(r) for r in frames];o=optical()
    print(len(f),[r['winding_counts'] for r in f if r['m']==[59,93,139]],e,o['series'],o['I3'])
    (P/'toe_20261216_detours_results.json').write_text(json.dumps(dict(flux=f,erase=e,shutters=o),separators=(',',':'))+'\n')
