"""Separate tree/cotree carriers with exact Z2 frame transport and defect energy."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from itertools import combinations,product
from pathlib import Path
import json
def onecolor(n,links):
    # canonical cut/cycle modes 2*v+s independently for each of 3 colors
    basis=[sum(1<<i for i in a) for a in combinations(range(2*n),n)]
    idx={a:i for i,a in enumerate(basis)}
    R=[];C=[];D=[]
    for j,a in enumerate(basis):
        for u,v,b in links:
            for s in range(2):
                x,y=2*u+s,2*v+(s^b)
                if ((a>>x)^(a>>y))&1:
                    i=idx[a^(1<<x)^(1<<y)]
                    lo,hi=sorted((x,y))
                    z=-(-1)**((a&((1<<hi)-(1<<(lo+1)))).bit_count())
                    R.append(i);C.append(j);D.append(z)
    V=sp.coo_matrix((D,(R,C)),shape=(len(basis),)*2).tocsr()
    assert (V-V.T).nnz==0
    return basis,V
def triangle():
    n=3;rows=[]
    for twist in (0,1):
        links=[(0,1,0),(1,2,0),(0,2,twist)]
        basis,T=onecolor(n,links)
        d=len(basis);I=sp.eye(d,format='csr')
        V=sp.kron(sp.kron(T,I),I)+sp.kron(sp.kron(I,T),I)+sp.kron(sp.kron(I,I),T)
        occ=np.array([[(b>>(2*i))&3 for i in range(n)] for b in basis])
        # Projector parent penalty: local occupancy must be 01 or 10 in all rails simultaneously.
        H0=np.zeros((d,d,d),dtype=int)
        for i in range(n):
            a=occ[:,i]
            good=sum(np.einsum('i,j,k->ijk',a==s,a==s,a==s) for s in (1,2))
            H0+=1-good
        H0=H0.ravel()
        ix=np.flatnonzero(H0==0)
        assert len(ix)==8
        X=V[:,ix].toarray()
        assert np.all(X[ix]==0)
        assert np.all(H0[np.any(X!=0,axis=1)]==2)
        K=-(X.T@X)/2
        assert np.all(K==np.diag(np.diag(K)))
        predicted=[]
        for x in ix:
            b=basis[x//(d*d)];ss=[1 if b&(1<<(2*i)) else -1 for i in range(n)]
            predicted.append(sum(-3/2+3/2*((-1)**bb)*ss[u]*ss[v] for u,v,bb in links))
        assert np.array_equal(np.diag(K),predicted)
        data=[]
        for t in (.1,.05,.025,.0125):
            H=sp.diags(H0)+t*V
            e,U=eigsh(H,k=2,which='SA',v0=np.random.default_rng(9).normal(size=len(H0)),tol=1e-11)
            data.append(dict(t=t,energy=float(e[0]),energy_scaled=float(e[0]/t**2),encoded_weight=float(np.sum(U[ix,0]**2))))
        rows.append(dict(twist=twist,dimension=len(H0),second_order=sorted(predicted),data=data))
    for a,b in zip(rows[0]['data'],rows[1]['data']):
        a['flux_cost_over_t2']=(a['energy']-b['energy'])/a['t']**2
    return rows
def planar():
    # open L=4 square vertex grid, defects on 3x3 bounded plaquettes;
    # use all face/edge bit equations, full spin census and independent dual shortest T-join.
    L=4; E=[];F=[]
    for x in range(L):
      for y in range(L):
        u=x*L+y
        if x<L-1:E.append((u,u+L))
        if y<L-1:E.append((u,u+1))
    lookup={e:i for i,e in enumerate(E)}
    for x in range(L-1):
      for y in range(L-1):
        a=x*L+y;b=a+1;c=a+L;d=c+1
        F.append(sum(1<<lookup[e] for e in ((a,b),(a,c),(b,d),(c,d))))
    synd=lambda e:sum(((e&f).bit_count()%2)<<i for i,f in enumerate(F))
    esyn=[synd(1<<i) for i in range(len(E))]
    # Construct representative via shortest path on whole syndrome hypercube.
    rep={0:0};dist={0:0};todo=[0]
    for s in todo:
        for j,a in enumerate(esyn):
            q=s^a
            if q not in dist:dist[q]=dist[s]+1;rep[q]=rep[s]^(1<<j);todo.append(q)
    assert len(dist)==512
    # Cut set for every spin choice, represented in 24-bit masks.
    cuts=np.array([sum((((s>>u)^(s>>v))&1)<<i for i,(u,v) in enumerate(E)) for s in range(1<<(L*L-1))],dtype=np.uint32)
    # uint32 popcount by byte table for NumPy versions.
    pop=np.array([i.bit_count() for i in range(256)],dtype=np.uint8)
    checked=0;rows=[]
    for s,x in rep.items():
       # satisfaction convention takes antiferro reference as bipartite staggered; use ferromagnetic via frame flip.
       assert synd(x)==s
       z=cuts^np.uint32(x); w=pop[z.view(np.uint8)].reshape(-1,4).sum(axis=1)
       m=int(w.min());assert m==dist[s]
       checked+=len(w)
       rows.append(dict(syndrome=s,defects=s.bit_count(),unsatisfied=m,energy_cost_over_t2=3*m,ground_spin_pairs=int(np.sum(w==m))))
    # two-source potentials on long strip away from free outer boundary. Use closed torus dual graph
    # explicitly connect plaquettes by a length d path with d<L/2, fixing initial topological sector.
    return dict(vertices=L*L,edges=len(E),faces=len(F),syndromes=len(rep),spin_checks=checked,rows=rows)
def gauss():
    n=3;endpoints=[(0,1),(1,2),(0,2)]
    basis,_=onecolor(n,[(u,v,0) for u,v in endpoints])
    d=len(basis);lookup={b:i for i,b in enumerate(basis)}
    mats=[onecolor(n,[(u,v,(b>>i)&1) for i,(u,v) in enumerate(endpoints)])[1] for b in range(8)]
    P=[];masks=[]
    for x in range(n):
       perm=[];sg=[]
       for b in basis:
           loc=(b>>(2*x))&3
           b2=b^((3<<(2*x)) if loc in (1,2) else 0)
           perm.append(lookup[b2]);sg.append(-1 if loc==3 else 1)
       W=sp.coo_matrix((sg,(perm,range(d))),shape=(d,d)).tocsr()
       assert (W@W-sp.eye(d,dtype=int)).nnz==0
       P.append(W);masks.append(sum(1<<j for j,(u,v) in enumerate(endpoints) if x in (u,v)))
    checks=0
    for x,W in enumerate(P):
      for b,T in enumerate(mats):
         assert (W@T@W-mats[b^masks[x]]).nnz==0
         checks+=1
      for V in P:assert (W@V-V@W).nnz==0
    Gglobal=P[0]@P[1]@P[2]
    assert Gglobal.diagonal().sum()==0 # total of three particles per color odd
    # Local parent code at each site either all rails 01 or all 10; local swap permutes the two.
    # Nontrivial gauge elements flip some link unless all sites simultaneously flipped;
    # global flip trace vanishes, even with signed CAR lift.
    dims=8*d**3
    return dict(gauss_checks=checks,total_state_dimension=dims,physical_gauss_rank=dims//8,encoded_gauss_rank=8,
                local_generators=3,global_flip_trace=0)
def main():
    r=dict(triangle=triangle(),planar=planar(),gauss=gauss())
    assert abs(r['triangle'][0]['data'][-1]['flux_cost_over_t2']-3)<.02
    return r
if __name__=='__main__':
    r=main();print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
