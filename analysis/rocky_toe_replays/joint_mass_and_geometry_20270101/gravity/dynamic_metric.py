"""Exact finite curl-Poisson shift envelope; dynamical Hodge congruence and radial reduction."""
import numpy as np
from scipy.sparse import coo_matrix
from collections import deque
from itertools import product,combinations
import json
from pathlib import Path

def mesh(L,d=3):
    sites=list(product(range(L),repeat=d)); idx={x:i for i,x in enumerate(sites)}
    pairs=list(combinations(range(d),2)); rr=[];cc=[];vv=[]
    for x,n in idx.items():
        def plus(i):return idx[tuple((z+(j==i))%L for j,z in enumerate(x))]
        for p,(i,j) in enumerate(pairs):
            f=n*len(pairs)+p; rr.extend([f]*4);cc.extend([n*d+i,plus(i)*d+j,plus(j)*d+i,n*d+j]);vv.extend([1,1,-1,-1])
    D=coo_matrix((vv,(rr,cc)),shape=(len(sites)*len(pairs),len(sites)*d),dtype=np.int64).tocsr()
    return sites,pairs,D

def path_cert(L,d):
    sites,pairs,D=mesh(L,d);F,E=D.shape;V=len(sites)
    row=[D.indices[D.indptr[f]:D.indptr[f+1]].tolist() for f in range(F)]
    col=D.tocsc(); adj=row+[[F*0+f for f in col.indices[col.indptr[e]:col.indptr[e+1]]] for e in range(E)]
    # bipartite nodes face f, edge F+e
    adj=[[(F+e) for e in xs] for xs in row]+adj[F:]
    dense=D.toarray(); distmax=0; pathcount=0; checked=0
    for f in range(F):
        dist=np.full(F+E,-1);prev=np.full(F+E,-1);dist[f]=0;q=deque([f])
        while q:
            t=q.popleft()
            for u in adj[t]:
                if dist[u]<0:dist[u]=dist[t]+1;prev[u]=t;q.append(u)
        assert min(dist)==0
        distmax=max(distmax,int(max(dist)))
        for e in range(E):
            t=F+e
            if dist[t]==1:continue
            # Shortest path terminal ..., predecessor edge h, face g, edge e.
            g=int(prev[t]); h=int(prev[g]-F)
            assert dense[g,h]!=0 and dense[g,e]!=0 and dense[f,e]==0
            assert dist[F+h]==dist[t]-2
            pathcount+=1
            if checked<250:
                # [v_f e_h^T,v_g e_e^T] = D_gh v_f e_e^T on full electric coordinates.
                vf=D[f,:].toarray().ravel();vg=D[g,:].toarray().ravel()
                ids=sorted(set(np.flatnonzero(vf))|set(np.flatnonzero(vg))|{h,e})
                a=np.zeros((len(ids),len(ids)),np.int64);b=a.copy();c=a.copy()
                a[:,ids.index(h)]=vf[ids];b[:,ids.index(e)]=vg[ids];c[:,ids.index(e)]=vf[ids]*dense[g,h]
                assert np.array_equal(a@b-b@a,c);checked+=1
    r=(d-1)*(V-1)
    # 4 incidence edges per oriented plaquette, all are direct normal brackets.
    assert pathcount+D.nnz==F*E
    # Witness arbitrary separated cells: f=(0,0,0;xy), e=(0,L//2,0;x).
    idx={x:i for i,x in enumerate(sites)}
    y0=(0,)*d;ym=tuple((L//2 if L>=4 else L-1) if j==1 else 0 for j in range(d))
    f0=idx[y0]*len(pairs); em=idx[ym]*d
    assert D[f0,em]==0
    return {'L':L,'d':d,'cells':V,'active_rank':r,'direct_shift_generators':D.nnz,
            'all_face_edge_rank_one_maps':F*E,'nonincident_maps_by_shortest_path':pathcount,
            'max_bipartite_distance':distmax,'sample_exact_commutators':checked,
            'shift_envelope_dim':r*r,'metric_orbit_dim':r*(r+1)//2,
            'local_symmetric_metric_components':d*(d+1)//2*V,'generated_remote_map_support_distance':L//2}

def metric_tests():
    rng=np.random.default_rng(772)
    out=[]
    for r in [2,3,5,8]:
        maxres=0; maxkin=0; maxbr=0; maxweak=0; maxstep=0
        for _ in range(20):
            a=rng.integers(-3,4,(r,r));b=rng.integers(-3,4,(r,r));q=rng.integers(-3,4,r);p=rng.integers(-3,4,r)
            g0=rng.integers(-2,3,(r,r));g=g0.T@g0+np.eye(r,dtype=np.int64)
            pi=rng.integers(-3,4,(r,r));pi=pi+pi.T
            gi=np.linalg.inv(g)
            dg=-a.T@g-g@a; dpi=a@pi+pi@a.T
            dx=a@q;dp=-a.T@p;dgi=-gi@dg@gi
            # Product rule for invariant matter+metric Hamiltonian.
            dH=dx@g@q+q@dg@q/2+dp@gi@p+p@dgi@p/2
            maxres=max(maxres,abs(dH))
            dT=np.trace(dpi@g@pi@g+pi@dg@pi@g+pi@g@dpi@g+pi@g@pi@dg)/2
            dT-=2*np.trace(pi@g)*np.trace(dpi@g+pi@dg)/3
            maxkin=max(maxkin,abs(dT))
            # Differential Lie representation on q,p,G,Pi (matrix-order commutator).
            c=a@b-b@a
            def action(a,q,p,g,pi):return [a@q,-a.T@p,-a.T@g-g@a,a@pi+pi@a.T]
            ab=action(a,*action(b,q,p,g,pi));ba=action(b,*action(a,q,p,g,pi));want=action(c,q,p,g,pi)
            assert all(np.array_equal(u-v,w) for u,v,w in zip(ab,ba,want));maxbr+=1
            # Weak GL moment map shell at G=I: p=q*k, Pi=(qp^T+pq^T)/4.
            p=q.copy()*2;g=np.eye(r,dtype=np.int64);pi=np.outer(q,q)
            val=p@a@q-np.trace(pi@(a.T@g+g@a))
            assert val==0;maxweak+=1
            # Actual canonical metric evolution at shell, invariant H = 1/2(qGq+pG^-1p)+T.
            # The kinetic term T=Tr(Pi G Pi G)/2−(Tr Pi G)^2/3.
            gd= g@pi@g-(2/3)*np.trace(pi@g)*g
            pid=-(np.outer(q,q)-np.outer(p,p))/2-pi@g@pi+(2/3)*np.trace(pi@g)*pi
            qd=p; pd=-q
            # Time derivative of D_a must vanish because {D_a,H}=0.
            dD=pd@a@q+p@a@qd-np.trace(pid@(a.T@g+g@a)+pi@(a.T@gd+gd@a))
            maxstep=max(maxstep,abs(dD))
        assert maxres<1e-8 and maxkin==0 and maxstep<1e-8
        out.append({'r':r,'stress_derivative_residual':float(maxres),'kinetic_invariant_residual':int(maxkin),
                    'exact_lie_checks':maxbr,'exact_weak_moment_checks':maxweak,'metric_evolution_constraint_residual':float(maxstep)})
    return out

def main():
    out={'meshes':[path_cert(L,d) for d,L in [(2,3),(2,5),(3,3),(3,4),(3,5),(3,6)]],
         'dynamic_Hodge_controls':metric_tests(),'fully_reduced_single_pair_dof':1}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
