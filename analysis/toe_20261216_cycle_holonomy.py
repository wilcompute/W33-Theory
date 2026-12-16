import json, random
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
def read(key):
    return json.loads((root/f'toe_20261215_{key}_results.json').read_text())
E=[v['endpoints'] for v in read('temporal_native_five_fronts')['native']['edgeCases']]
M=[r['deleted'] for r in read('charge_inertia')['rows']]
p=1000003
def graph(m):
    V=sorted(set(range(80))-set(sum([E[i] for i in m],[])))
    I=[i for i,(a,b) in enumerate(E) if a in V and b in V]
    B=np.array([[int(E[i][0]==v)-int(E[i][1]==v) for i in I] for v in V],np.int64)
    return I,B

def reduce_mod(A,n):
    A=A.copy()%p
    d=1
    for j in range(n):
        candidates=np.flatnonzero(A[j:,j])
        if not len(candidates):return 0,None
        k=j+candidates[0]
        if k!=j:
            A[[j,k]]=A[[k,j]]
            d=-d
        a=int(A[j,j])
        d=d*a%p
        A[j]=A[j]*pow(a,-1,p)%p
        t=A[:,j].copy()
        t[j]=0
        A=(A-t[:,None]*A[j])%p
    return d,A[:,n:]

def projector(B):
    C=B[:-1]
    n=len(C)
    d,X=reduce_mod(np.hstack((C@C.T,C)),n)
    assert d
    return (np.eye(B.shape[1],dtype=np.int64)-C.T@X)%p

def cyclic(P,w,k,r):
    v=P[:,k]
    cols=[]
    for _ in range(r):
        cols.append(v)
        v=P@(w*v)%p
    K=np.array(cols)
    return reduce_mod(K@K.T,r)[0]
w=np.array(random.Random(9).choices([-1,0,1],k=len(E)),dtype=np.int64)

def sweep():
    rows=[]
    for m in [[]]+M:
        I,B=graph(m)
        P=projector(B)
        r=len(I)-len(B)+1
        assert np.array_equal(P@P%p,P) and not (B@P%p).any()
        checks=[]
        for i in [None]+I:
            Q=P
            dim=r
            if i is not None:
                j=I.index(i)
                v=P[:,j]
                if v[j]:
                    Q=(P-v[:,None]*v%p*pow(int(v[j]),-1,p))%p
                    dim-=1
                else:
                    # Require a real bridge, not an unlucky prime.
                    assert any(abs(B[t]).sum()==1 for t in np.flatnonzero(B[:,j]))
                    assert not v.any()
            k=12 if i!=12 else 13
            d=cyclic(Q,w[I],I.index(k),dim)
            assert d,(m,i)
            checks.append([i,k,dim,d])
        rows.append(dict(marks=m,checks=checks))
    return dict(prime=p,weights=w.tolist(),columns=['removed','pin','dimension','Gram determinant mod prime'],rows=rows)

def other_graphs():
    from itertools import combinations,product
    from scipy.linalg import null_space,expm
    examples={}
    for n in (4,):
        examples['tetrahedron']=list(combinations(range(n),2))
    examples['cube']=[(i,i^d) for i in range(8) for d in (1,2,4) if i<(i^d)]
    examples['octahedron']=[(a,b) for a,b in combinations(range(6),2) if a//2!=b//2]
    for k,name in [(2,'Petersen'),(1,'pentagonal prism')]:
        examples[name]=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,5+(i+k)%5) for i in range(5)]
    for n in (3,4,5):
        examples[f'K{n},{n}']=list(product(range(n),range(n,2*n)))
    out={}
    for name,edges in examples.items():
        B=np.array([[int(a==i)-int(b==i) for a,b in edges] for i in range(1+max(max(e) for e in edges))],np.int64)
        P=projector(B)
        r=len(edges)-len(B)+1
        for seed in range(1000):
            mask=np.array(random.Random(seed).choices([-1,0,1],k=len(edges)),dtype=np.int64)
            d=cyclic(P,mask,0,r)
            if d:break
        assert d
        out[name]=dict(rank=r,seed=seed,mask=mask.tolist(),edges=edges,det=d)
        if name!='tetrahedron':continue
        Z=null_space(B)
        H=B.T@B
        D=np.diag(mask)
        F=np.diag([1]+[0]*(len(edges)-1))
        target=np.eye(r)
        steps=[D,F,-D,-F]
        for S in steps:
            target=expm(-1j*Z.T@S@Z)@target
        out[name]['loop_distance']=float(np.linalg.norm(target-np.eye(r)))
        errors=[]
        for T in (4,16,64,256,1024):
            U=Z
            for S in steps:
                U=expm(-1j*(T*H+S))@U
            errors.append([T,float(np.linalg.norm(U-Z@target)),float(np.linalg.norm(U-Z@(Z.T@U)))])
        assert errors[-1][1]<0.002 and out[name]['loop_distance']>0.01
        out[name]['time_error_leakage']=errors
    return out

if __name__=='__main__':
    data=sweep()
    data['other']=other_graphs()
    path=root/'toe_20261216_cycle_holonomy_results.json'
    path.write_text(json.dumps(data,sort_keys=True)+'\n',encoding='utf8')
    print(len(data['rows']),sum(len(x['checks']) for x in data['rows']),data['other']['tetrahedron'])
