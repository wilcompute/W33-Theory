"""Conditional causal structure intrinsic to each transition's normal simplex."""
from toe_20261218_transition import doubles,vs,W,np,json,Path
from itertools import combinations
rows=[]
for o,edges in enumerate(doubles):
    for i,j in edges:
        ids=[o]+[int(a) for a in np.where(W[i]*W[j])[0] if a!=o]
        V=vs[ids].copy()
        V[0]*=-1
        assert np.array_equal(V@V.T,144*np.eye(6)-24)
        assert not V.sum(0).any()
        # Inner products in units where each normal has Euclidean norm one.
        # Five candidate null rays project to the spatial regular 4-simplex.
        spatial=5*V[1:]+V[0]
        assert np.array_equal(spatial@spatial.T,720*(5*np.eye(5)-1))
        null=V[1:]@V[1:].T-25*np.outer(V[1:]@V[0],V[1:]@V[0])//120
        assert np.array_equal(null,144*(np.eye(5)-1))
        rows.append([i,j,ids])
# Distinct symmetry-selected normals inside a single vacuum give inequivalent time axes.
a=vs[np.where(W[0])[0]]
assert set(np.unique(a@a.T))=={-24,24,120}
# A boost carried along a null ray would rescale it. Requiring a finite
# permutation of the five normalized rays fixes their sum, the time axis.
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(edges=rows,time_coefficient=-24,spatial_dimension=4,axes_per_vacuum=16),separators=(',',':'))+'\n')
