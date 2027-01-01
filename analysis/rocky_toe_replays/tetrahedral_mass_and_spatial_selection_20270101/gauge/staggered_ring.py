"""Exact strong staggered-mass perturbation of native projected Gauss light carrier."""
import numpy as np
from pathlib import Path
import json
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from light_link import setup
from junction_statistics import graph_edges

def run(shape):
    T,P,configs,occs,j0,faces,static,meta=setup(shape)
    xyz,edges,inc=graph_edges(shape)
    ref=int(occs[j0]);gap=np.array([(int(n)&~ref).bit_count() for n in occs],int)
    p=np.where(gap==0)[0];q=np.where(gap>0)[0]
    assert all(int(occs[i])==ref for i in p)
    A=T[q,:][:,p];assert not T[p,:][:,p].nnz
    assert all(gap[q[i]]==1 for i in A.nonzero()[0])
    W=A.T@A
    a=int(W.diagonal()[0]);assert (W-a*diags(np.ones(len(p),int))).nnz==0
    B=T[q,:][:,q]@A
    assert all(gap[q[i]]==2 for i in B.nonzero()[0])
    # canonical fourth order for gap 1 first/last hops, gap 2 middle
    # 2H4= 2W² - B^TB ; exact integer arithmetic
    K4x2=(2*(W@W)-B.T@B).astype(np.int64)
    P0=P[p,:][:,p].astype(np.int64)
    # counts from actually permitted first-hop edges
    adj=[]
    for j in p:
        col=T[:,j].tocoo()
        active=[(configs[i]^configs[j]).bit_length()-1 for i in col.row]
        assert len(active)==a
        counts=np.bincount([v for k in active for v in edges[k]],minlength=len(xyz))
        adj.append(int(sum(c*(c-1)//2 for c in counts)))
    assert len(set(adj))==1
    b=a+2*adj[0]
    assert (K4x2-2*b*diags(np.ones(len(p),np.int64))-4*P0).nnz==0
    # Test perturbed exact spectrum after subtraction of extensive common shift.
    H4=b*diags(np.ones(len(p)))+2*P0
    if len(p)<500:
        low=np.linalg.eigvalsh(H4.toarray())[:min(4,len(p))]
    else:
        low=np.sort(eigsh(H4,k=4,which='SA',return_eigenvectors=False))
    tests=[]
    for x in (.02,.04,.08):
        H=diags(gap)+x*T
        if T.shape[0]<500:
            actual=np.linalg.eigvalsh(H.toarray())[:len(low)]
        else:
            actual=np.sort(eigsh(H,k=len(low),which='SA',tol=1e-12,return_eigenvectors=False))
        predicted=-a*x*x+low*x**4
        tests.append(dict(t_over_delta=x,exact=actual.tolist(),predicted=predicted.tolist(),max_error_over_x4=float(max(abs(actual-predicted))/x**4)))
    assert tests[0]['max_error_over_x4']<tests[-1]['max_error_over_x4']
    return dict(shape=shape,physical_states=T.shape[0],low_ice_states=len(p),allowed_light_links=a,adjacent_allowed_pairs=adj[0],diagonal_H4=b,offdiagonal_ring_H4=2,exact_nonzeros=int(K4x2.nnz),low_ice_ring_entries=int(P0.nnz),finite_spectral_tests=tests)

def main():
    result=dict(scope='Supplied positive charge gap Delta fixes reference staggered matter occupancy. Exact second and fourth order native light-sector ice compression; not an all-order photon pole.',controls=[run(s)for s in ((2,2,2),(3,2,2))])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS exact H2/H4 ring and diagonal coefficients',[(r['physical_states'],r['low_ice_states'],r['diagonal_H4'],r['low_ice_ring_entries'])for r in result['controls']])
if __name__=='__main__':main()
