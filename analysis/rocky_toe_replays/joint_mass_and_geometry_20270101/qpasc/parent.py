"""Explicit positive orbit-parent comparison: symplectic gauge versus one extra internal shear."""
import json
from pathlib import Path
from collections import Counter
import numpy as np
from qpasc import spaces
from scipy.sparse import csr_matrix,eye
from scipy.sparse.linalg import eigsh
def inv2(A,p):
    det=int(round(np.linalg.det(A)))%p
    return pow(det,-1,p)*np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]],int)%p
def calc(p,return_parent=False):
    S=spaces(p);n=len(S);idx={v:i for i,(_,v) in enumerate(S)}
    vecs=np.array([[v//p**j%p for j in range(4)] for v in range(p**4)],dtype=int)
    perms=[]
    def add(A):
        v=(vecs@A.T)%p;new=v@np.array([p**j for j in range(4)])
        out=[]
        for _,m in S:
            z=m;t=0
            while z:
                low=z&-z;t|=1<<int(new[low.bit_length()-1]);z-=low
            out.append(idx[t])
        perms.append(np.array(out,dtype=int))
    for A in (np.array([[0,1],[1,0]]),np.array([[1,1],[0,1]]),np.diag([2 if p==5 else p-1,1])):
        G=np.zeros((4,4),int);G[:2,:2]=A;G[2:,2:]=inv2(A,p).T;add(G)
    for B in (np.array([[1,0],[0,0]]),np.array([[0,0],[0,1]]),np.array([[0,1],[1,0]])):
        G=np.eye(4,dtype=int);G[:2,2:]=B;add(G)
    G=np.eye(4,dtype=int);G[2,3]=1;add(G)
    allres=[]
    for count in (6,7):
        parents=list(range(n))
        def root(x):
            while parents[x]!=x:
                parents[x]=parents[parents[x]];x=parents[x]
            return x
        H=csr_matrix((n,n),dtype=float)
        for P in perms[:count]:
            for i,j in enumerate(P):parents[root(i)]=root(int(j))
            M=csr_matrix((np.ones(n),(P,np.arange(n))),shape=(n,n))
            H+=eye(n)-(M+M.T)/2
        groups=Counter((S[i][0],root(i)) for i in range(n))
        if return_parent and count==6: return S,H.toarray()
        rankorbits=Counter(k for k,_ in groups)
        if p<=5: ev=np.linalg.eigvalsh(H.toarray())[:len(groups)+1]
        else: ev=np.sort(eigsh(H,k=len(groups)+2,which='SM',return_eigenvectors=False,tol=1e-9))
        assert np.max(abs(ev[:len(groups)]))<1e-7
        floor=float(ev[len(groups)])
        allres.append(dict(generators=count,orbits=len(groups),rank_orbits=[rankorbits[k] for k in range(5)],gap=floor))
    return allres
def main():
    ans={str(p):calc(p) for p in (2,3,5)}
    for p,result in ans.items():
        assert result[0]['rank_orbits']==[1,2,5,2,1]
        assert result[1]['rank_orbits']==[1,2,3,2,1]
    print(ans)
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
