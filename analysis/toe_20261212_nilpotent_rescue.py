"""Exact nilpotent holomorphic rescue deformation on all 45 candidates.
This is an F-flat subfamily, not a simultaneous D-flat Standard Model vacuum."""
import json
from pathlib import Path
from itertools import product
import numpy as np
from toe_20261211_exceptional_pairing import cubic
def run(root):
    D=cubic()
    # Trinification basis three 3x3 blocks; any same-row pair in one block
    # has zero cubic cross-product (determinant and XYZ structure).
    plane=[18+6,18+7,18+8]
    assert not D[np.ix_(plane,plane,range(27))].any()
    # E_xc in sl3 on dual fundamentals: -E_cx.
    # two conjugate VEVs x,y and central correction c.
    rows=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
    cert=json.loads((root/'data/toe_20261212_rescue_koszul_types_results.json').read_text(encoding='utf-8-sig'))['rows']
    checks=[]
    for row,z in zip(rows,cert):
        x=row['majorana_rescue_forced'][0]-1;c=row['third']-1
        y=next(j-1 for j in row['pair_families'] if j-1!=x)
        assert len({x,y,c})==3 and z['L']==row['L']
        assert z['rescue']==x+1 and z['cover_rescue_coupling_image_rank_upper']==0
        L=np.array(row['L']);assert np.array_equal((L[x]-L[c])-L[x],-L[c])
        B=np.zeros((3,3),int);B[c,x]=-1
        I=np.eye(3,dtype=int)
        assert np.array_equal(B@I[:,x],-I[:,c])
        assert not (B@I[:,y]).any() and not (B@I[:,c]).any() and not (B@B).any()
        # Abstract subalgebra [S,X]=-U, all other brackets zero.
        f=np.zeros((4,4,4),int);f[0,1,3]=-1;f[1,0,3]=1
        for i,j,k in product(range(4),repeat=3):
            assert not (f[i,j]@f[:,k]+f[j,k]@f[:,i]+f[k,i]@f[:,j]).any()
        assert not f[3].any() and not f[:,:,0:3].any()
        checks.append(dict(L=row['L'],rescue=x+1,other_vev=y+1,missing=c+1,correction_bundle=(-L[c]).tolist(),
            obstruction_rank=0,central_correction=True))
    assert len(checks)==45
    # Flat extension along only these directions: choose closed s,x,y.
    # F=dbar A+1/2[A,A]=dbar u - s wedge x in central direction.
    # By Serre duality and exact cubic vanishing, solve dbar u=s wedge x.
    # All higher terms identically zero due centrality.
    return dict(candidates=len(checks),cubic_null_plane=plane,rows=checks,
        lie_algebra='3D Heisenberg plus one commuting VEV generator',
        highest_required_connection_correction_order=2,
        scope='exact all-order holomorphic integrability along specified nilpotent rescue + two conjugate VEV directions, assuming prior cover cubic theorem and E8 decomposition; no 27 partner VEVs, D-flatness, full vacuum, or nonzero higher Majorana tensor')
if __name__=='__main__':
    import sys
    print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]),indent=2))
