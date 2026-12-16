"""Exact Lie generation on the full marked graph and its projected zero band.

In the bipartite gauge a real hopping is a coordinate skew rotation. Starting
from a known so(W), dim W >= 3, close W under the generators. See the report
for the invariant-hull proof that so(W) grows with W. The projected calculation
is a separate rational Lie-rank certificate using nonorthogonal kernel frames.
"""
from pathlib import Path
import json
import numpy as np
from toe_20261215_depth_and_exchange import graph, read
from toe_20261215_hermitian_native_control import Space, close, rr, p, inv, bracket
P=Path(__file__).parent

def graph_model():
    E,marked,*_=graph()
    switches=[E.index(tuple(z)) for z in read('unimodular_chiral_completion')['switch_matching'][3:]]
    def rot(i):
        a,b=E[i]
        u=np.zeros((80,80),dtype=np.int64)
        u[a,b]=1
        u[b,a]=-1
        return u
    drift=sum(rot(i) for i in range(len(E)) if i not in marked)
    controls=[rot(i) for i in switches]
    assert len(set(np.ravel([E[i] for i in switches])))==24
    assert len(rr(drift)[1])==56
    return E,drift,controls,switches

def hull(X,ops):
    dims=[X.shape[1]]
    while X.shape[1]<80:
        cols=np.column_stack([X]+[a@X%p for a in ops])
        piv=rr(cols)[1]
        if len(piv)==X.shape[1]: break
        X=cols[:,piv]
        dims.append(len(piv))
    return dims

def main():
    E,A,U,ids=graph_model()
    i,j=next((i,j) for i in range(12) for j in range(i) if np.count_nonzero(bracket(U[i],bracket(A,U[j])))==2)
    B=bracket(U[i],bracket(A,U[j]))
    assert np.count_nonzero(B)==2
    seed=[*E[ids[i]],*E[ids[j]]]
    assert len(set(seed))==4 and set(np.nonzero(B)[0]).issubset(seed)
    I=np.eye(80,dtype=int)
    growth=hull(I[:,seed],[A]+U)
    krylov=hull(I[:,np.ravel([E[i] for i in ids])],[A])
    assert growth[-1]==80
    d=read('spectral_channel_bridge')
    L=np.array(d['left_kernel_frame'])
    R=np.array(d['right_kernel_frame'])
    F=np.zeros((80,24),int)
    F[:40,:12]=L.T
    F[40:,12:]=R
    assert not np.any(A@F)
    G=F.T@F
    Gi=inv(G)
    H=[Gi@F.T@h@F%p for h in U]
    Y=Gi@F.T@np.abs(U[0])@F%p
    assert not np.any((Y.T@G-G@Y)%p) and np.trace(Y)%p==0
    assert all(not np.any((h.T@G+G@h)%p) for h in H)
    sk=Space(24)
    for e,h in zip(ids,H):assert sk.insert(h,['edge',e])
    dim=close(sk,H,276)
    sy=Space(24)
    assert sy.insert(Y,['phase',ids[0]])
    dim2=close(sy,H,299)
    print(ids,growth,krylov,dim,dim2,flush=True)
    assert (dim,dim2)==(276,299)
    return dict(graph_nodes=80,controlled_edges=ids,controlled_pairs=[E[i] for i in ids],
                phase_edge=ids[0],full_drift_rank=56,zero_dimension=24,
                minimal_number_of_local_hopping_links=12,
                seed_edges=[ids[i],ids[j]],isolated_cross_rotation=list(map(int,np.nonzero(B)[0])),
                invariant_hull_lower_ranks_mod_p=growth,endpoint_krylov_lower_ranks_mod_p=krylov,
                full_so_dim=3160,full_su_dim=6399,projected_so_dim=dim,projected_su_dim=dim+dim2,
                prime=p,projected_real_words=sk.cert,projected_imaginary_words=sy.cert,
                assumptions='Uniform coherent marked drift, individually tunable signed variations on these twelve edges. Extra imaginary quadrature on edge 0 for SU. No onsite controls. Lie ranks impose no control-time or loss guarantee.')
if __name__=='__main__':
    (P/'toe_20261215_minimal_control_results.json').write_text(json.dumps(main(),indent=2)+'\n')
