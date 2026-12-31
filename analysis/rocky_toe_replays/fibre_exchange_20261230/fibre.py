"""Vertical tangent, triangle curvature and two-hop visibility at a regular lift."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'flat_lifts_20261230'))
from full import solve,np
from itertools import combinations
from scipy.linalg import null_space

def tangent(t):
    X,w,_=solve(t,np.zeros(720))
    i,j=w.E.T
    V=np.zeros((840,120,8))
    V[np.arange(120),np.arange(120)]=X
    V[np.arange(120,840),i]=X[j];V[np.arange(120,840),j]=X[i]
    vertical=null_space(V.reshape(840,960)).reshape(120,8,-1)
    assert vertical.shape[-1]==120
    G=X@X.T
    B=np.einsum('iak,ja->ijk',vertical,X)
    triangles=sorted(set(q for tetra in w.T for q in combinations(tetra,3)))
    # inner products of vertical variations with brackets of adjacent gradient fields
    L=[]
    for tri in triangles:
        for a,b,c in (tri,tri[1:]+tri[:1],tri[2:]+tri[:2]):
            L.append(-B[a,c]+B[c,a]+2*G[b,c]*B[a,b]-2*G[a,b]*B[c,b])
    mask=np.eye(120,dtype=bool)
    mask[i,j]=mask[j,i]=True
    stars=[np.linalg.svd(X[row],compute_uv=False)[-1] for row in mask]
    overlap=[np.linalg.svd(X[mask[a]&mask[b]],compute_uv=False)[-1] for a,b in w.E]
    A=B+B.transpose(1,0,2)
    probe=A[np.triu((mask@mask)&~mask,1)]
    s=np.linalg.svd(L,compute_uv=False);r=np.linalg.svd(probe,compute_uv=False)
    assert s[-1]>1e-8 and r[91]>1e-8 and r[92]<1e-8
    return dict(t=t,triangles=len(triangles),star_min=min(stars),overlap_min=min(overlap),
                bracket_min=s[-1],brackets_rank=int(sum(s>1e-8)),twohop_rows=len(probe),
                twohop_rank=int(sum(r>1e-8)),last_visible=r[91],first_invisible=r[92],
                edge_spread=np.ptp(G[i,j]))
if __name__=='__main__':print(json.dumps([tangent(t) for t in (.1,.05)],indent=2))
