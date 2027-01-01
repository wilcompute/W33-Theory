"""One-form sheet LSM twist of actual spin-half periodic square ice."""
import itertools as it
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from math import cos,pi

def configurations(W,L):
    # row transfer with zero lattice divergence, fixed y flux and x sheet half occupation
    V=[s for s in range(1<<W)if s.bit_count()==W//2]
    transitions={v:[]for v in V}
    for vin,vout in it.product(V,V):
        for h in range(1<<W):
            if all(((h>>x)&1)-((h>>((x-1)%W))&1)+((vout>>x)&1)-((vin>>x)&1)==0 for x in range(W)):
                transitions[vin].append((h,vout))
    ans=[]
    def recurse(first,u,y,mask,n):
        if y==L:
            if u==first and n==L//2:ans.append(mask)
            return
        if n>L//2 or n+(L-y)<L//2:return
        for h,v in transitions[u]:
            recurse(first,v,y+1,mask|((h|(v<<W))<<(2*W*y)),n+(h&1))
    for first in V:recurse(first,first,0,0,0)
    assert len(ans)==len(set(ans))
    return sorted(ans)

def run(W,L):
    states=configurations(W,L);N=len(states);idx={s:j for j,s in enumerate(states)}
    edges=lambda x,y,d:2*W*(y%L)+W*d+(x%W)
    faces=[(edges(x,y,0),edges(x+1,y,1),edges(x,y+1,0),edges(x,y,1))for x in range(W)for y in range(L)]
    rows=[];cols=[]
    for j,s in enumerate(states):
        for f in faces:
            bits=tuple(s>>k&1 for k in f)
            if bits in ((0,0,1,1),(1,1,0,0)):
                rows.append(idx[s^sum(1<<k for k in f)]);cols.append(j)
    H=coo_matrix((-np.ones(len(rows)),(rows,cols)),shape=(N,N)).tocsr()
    assert not (H-H.T).nnz
    # Exact translation actions on basis, plus sheet U*Ty=−Ty*U.
    block=(1<<(2*W))-1;mask=(1<<(2*W*L))-1
    ty=np.array([idx[((s<<(2*W))&mask)|(s>>(2*W*(L-1)))]for s in states])
    D=np.array([sum(y*(s>>edges(0,y,0)&1)for y in range(L))for s in states])
    assert np.all((D[ty]-D)%L==L//2)
    assert not(H[ty,:][:,ty]-H).nnz
    U=np.exp(2j*pi*D/L)
    e,g=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(N));e=float(e[0]);g=g[:,0]
    # Positive Perron ground and symmetrize; remains ground even if degenerate.
    g=np.abs(g);g0=g.copy()
    for _ in range(1,L):
        g=g[ty];g0+=g
    g=g0/np.linalg.norm(g0)
    assert np.linalg.norm(H@g-e*g)<1e-7
    assert np.linalg.norm(g[ty]-g)<1e-10
    psi=U*g
    assert abs(np.vdot(g,psi))<1e-10 and np.linalg.norm(psi[ty]+psi)<1e-10
    cost=float(np.vdot(psi,H@psi).real-e)
    B=L*(1-cos(2*pi/L));assert -1e-8<=cost<=B+1e-8
    # Exact quotient momentum pi from translation orbits, to test gap in orthogonal sector.
    basis=np.full(N,-1,int);phase=np.zeros(N);sizes=[]
    seen=np.zeros(N,bool)
    for i in range(N):
        if seen[i]:continue
        o=[];j=i
        while not seen[j]:
            seen[j]=True;o.append(j);j=ty[j]
        n=len(o)
        if n%2:continue
        k=len(sizes);sizes.append(n)
        for l,j in enumerate(o):
            basis[j]=k;phase[j]=(-1)**l/np.sqrt(n)
    rr=[];cc=[];dd=[]
    for i,j in zip(rows,cols):
        if basis[i]>=0 and basis[j]>=0:
            rr.append(basis[i]);cc.append(basis[j]);dd.append(-phase[i]*phase[j])
    Hpi=coo_matrix((dd,(rr,cc)),shape=(len(sizes),len(sizes))).tocsr()
    e_pi=float(eigsh(Hpi,k=1,which='SA',tol=1e-10,return_eigenvectors=False)[0]);gap=e_pi-e
    assert -1e-8<=gap<=cost+1e-8
    return dict(width=W,length=L,states=N,plaquette_entries=len(rows),pi_sector=len(sizes),ground_over_lambda=e,orthogonality=float(abs(np.vdot(g,psi))),twist_cost_over_lambda=cost,pi_gap_over_lambda=gap,variational_bound_over_lambda=B)

def main():
    out=dict(scope='Sign-free pure ring comparator at fixed winding. Thin-cylinder theorem and not isotropic 3D photon.',controls=[run(3,L)for L in (4,6,8,10)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS sheet twist',[(r['length'],r['states'],r['pi_gap_over_lambda'],r['twist_cost_over_lambda'])for r in out['controls']])
if __name__=='__main__':main()
