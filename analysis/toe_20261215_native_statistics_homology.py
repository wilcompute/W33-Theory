"""Binary homology of two-particle hard-core graph configuration square complex."""
from toe_20261215_depth_and_exchange import graph
from itertools import combinations
from collections import deque
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def rank(rows):
    d={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in d:d[i]=x;break
            x^=d[i]
    return len(d)
def main():
    E,marked,adj,L=graph();E=[e for i,e in enumerate(E) if i not in marked]
    adj=[[b for b,i in qs] for qs in adj]
    def connected(remove):
        start=next(a for a in range(80) if a not in remove)
        vis={start};q=[start]
        while q:
            for b in adj[q.pop()]:
                if b not in vis and b not in remove:vis.add(b);q.append(b)
        return len(vis)==80-len(remove)
    assert all(connected(set(r)) for k in range(3) for r in combinations(range(80),k))
    # Cannot be 4-connected: degree3 vertices.
    assert min(map(len,adj))==3
    # Bipartite simple graph girth >= 6 (nonplanar even with this weaker bound).
    assert all(len(set(adj[a])&set(adj[b]))<2 for a,b in combinations(range(80),2))
    assert all((a<40)!=(b<40) for a,b in E)
    assert len(E)>3*(80-2)//2
    V=list(combinations(range(80),2));vi={s:i for i,s in enumerate(V)}
    q=[[] for _ in V];edgeids={};link=[];sg=[]
    for i,(a,b) in enumerate(E):
        for c in range(80):
            if c in (a,b):continue
            u,v=sorted((vi[tuple(sorted((a,c)))],vi[tuple(sorted((b,c)))]))
            j=len(link);edgeids[u,v]=j;link.append(i);sg.append(int(a<c<b))
            q[u].append((v,j));q[v].append((u,j))
    # Spanning tree: non-tree coordinates give a basis of graph cycles.
    vis={0};stack=[0];tree=set();pot=[0]*len(V);parity=[0]*len(V)
    while stack:
        u=stack.pop()
        for v,j in q[u]:
            if v in vis:continue
            vis.add(v);stack.append(v);tree.add(j);pot[v]=pot[u]^(1<<link[j]);parity[v]=parity[u]^sg[j]
    assert len(vis)==len(V)
    non={j:i for i,j in enumerate(j for j in range(len(link)) if j not in tree)}
    squares=[]
    for (a,b),(c,d) in combinations(E,2):
        if len({a,b,c,d})!=4:continue
        vs=[vi[tuple(sorted(p))] for p in [(a,c),(b,c),(b,d),(a,d)]]
        es=[edgeids[tuple(sorted((vs[i],vs[(i+1)%4])))] for i in range(4)]
        # spatial flux and exchange parity both vanish on the square.
        assert sum(sg[j] for j in es)%2==0
        squares.append(sum(1<<non[j] for j in es if j in non))
    sr=rank(squares);h=len(non)-sr
    image=[];imageplus=[]
    for (u,v),j in edgeids.items():
        if j in non:
            x=pot[u]^pot[v]^(1<<link[j]);t=parity[u]^parity[v]^sg[j]
            image.append(x);imageplus.append(x|(t<<len(E)))
    assert rank(image)==78 and rank(imageplus)==79
    assert h==79
    # Global hopping spectrum and exact sixth spectral moment without gauge dynamics.
    us=[];vs=[];bs=[];fs=[]
    for (u,v),j in edgeids.items():
        us.extend([u,v]);vs.extend([v,u]);bs.extend([1,1]);fs.extend([(-1)**sg[j]]*2)
    B=coo_matrix((bs,(us,vs)),shape=(len(V),len(V)),dtype=np.int64).tocsr()
    F=coo_matrix((fs,(us,vs)),shape=B.shape,dtype=np.int64).tocsr()
    def moment(A,k):
        R=A
        for n in range(k-1):R=R@A
        return int(R.multiply(R).sum())
    moments=[[moment(B,k),moment(F,k)] for k in range(1,4)]
    assert moments[0][0]==moments[0][1] and moments[1][0]==moments[1][1]
    assert moments[2][0]-moments[2][1]==24*302
    bmax=float(eigsh(B.astype(float),k=1,which='LA',return_eigenvectors=False)[0])
    fmax=float(eigsh(F.astype(float),k=1,which='LA',return_eigenvectors=False)[0])
    G=np.zeros((80,80))
    for a,b in E:G[a,b]=G[b,a]=1
    one=np.linalg.eigvalsh(G);assert abs(fmax-sum(one[-2:]))<1e-9
    return {'hopping_moments_2_4_6':moments,'hopping_largest_eigenvalues_boson_fermion':[bmax,fmax],'vertices':len(V),'edges':len(link),'square_faces':len(squares),'cycle_rank':len(non),'square_boundary_rank_F2':sr,'H1_F2':h,'spatial_flux_image_rank_F2':rank(image),'spatial_plus_exchange_parity_rank_F2':rank(imageplus),'vertex_connectivity':3,'nonplanar_certificate':'simple bipartite, no 4 cycles, E>3(V-2)/2','integral_H1':'Z^78 direct sum Z/2 (Harrison-Keating-Robbins-Sawicki theorem for 3-connected nonplanar graph)','scope':'hard-core two-particle topological graph configuration complex; no spin-statistics selection'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
