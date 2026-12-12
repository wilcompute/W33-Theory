"""Rescue singlet D-flatness and actual cubic obstruction audit.
Cover and ambient character lower bounds; no all-order simultaneous F-flat claim."""
import json,io,contextlib
from pathlib import Path
from collections import Counter
import numpy as np
from itertools import product
from toe_20261211_exceptional_pairing import cubic
def run(root):
    ns={'__file__':str(root/'analysis/explore_pass12893d_vectorlike_box4.py'),'__name__':'audit'}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(Path(ns['__file__']).read_text(encoding='utf-8-sig').split('curves = []')[0],ns)
    X,Y,H,sh=(ns[k] for k in ('X','Y','Hcls','surf_h'))
    def h(L):
        return [list(map(int,sh(np.rint(S['K']@L[3*i:3*i+3]).astype(int),S))) for i,S in enumerate((X,Y))]
    def ambient_lower(L):
        hs=h(L)
        # If each factor has cohomology in just one degree, and total is one,
        # H^1 trace magnitude <=1: each cubic surface has three isolated
        # fixed points with denominator3 in Lefschetz formula.
        if all(sum(v>0 for v in a)==1 for a in hs):
            p=[next(i for i,v in enumerate(a) if v) for a in hs]
            if sum(p)==1:
                n=hs[0][p[0]]*hs[1][p[1]]
                # |a+b*w+c*w²|²=(a²+b²+c²-ab-bc-ca)<=1.
                sols=[(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)
                      if a*a+b*b+(n-a-b)**2-a*b-b*(n-a-b)-a*(n-a-b)<=1]
                assert sols
                # Ambient restriction injection if H^1(A,L-N)=0.
                shifted=[list(map(int,sh(np.rint(S['K']@L[3*i:3*i+3]).astype(int)-H,S))) for i,S in enumerate((X,Y))]
                ker=shifted[0][1]*shifted[1][0]+shifted[0][0]*shifted[1][1]
                return max(0,min(min(x) for x in sols)-ker),hs,n
        return 0,hs,0
    data=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
    cert=json.loads((root/'data/toe_20261212_rescue_koszul_types_results.json').read_text(encoding='utf-8-sig'))['rows']
    D=cubic(); assert not D[np.ix_([24,25,26],[24,25,26],range(27))].any()
    # Use squared magnitudes; x and c same column 26, y other column25.
    # s2=1, x+ squared=4, x- squared=5, y± squared=3, c+ squared=1.
    # Exact moment maps: difference of rank-one E6 density matrices =0.
    V=np.eye(27,dtype=int);rows=[];bounds=Counter()
    for row,z in zip(data,cert):
        x=row['majorana_rescue_forced'][0]-1;c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
        L=np.array(row['L']);assert np.array_equal(L.sum(0),np.zeros(6,int))
        w=np.eye(3,dtype=int);S=w[x]-w[c]
        old=np.column_stack([w[x],-w[x],w[y],-w[y],S])
        # If same-row E6 D term vanishes, sum of family-pair differences=0.
        # Family traceless D condition then forces raw family vector zero.
        # c component is -s², independent of pair imbalance.
        assert np.array_equal(old[c],[0,0,0,0,-1])
        fam=old@np.array([4,5,3,3,1])+w[c]
        assert not fam.any()
        rho=4*np.outer(V[26],V[26])-5*np.outer(V[26],V[26])+3*np.outer(V[25],V[25])-3*np.outer(V[25],V[25])+np.outer(V[26],V[26])
        assert not rho.any()
        # Nonzero bracket types for the VEV directions. Cubic pair-pair
        # products vanish in row, cross-family pairings vanish unless
        # equal column. Diagonal pair moment bracket takes values O_X.
        # [S,Xbar], [S,C], [C,Xbar] are exactly the same trilinear
        # cohomology obstruction by Serre duality; previously zero.
        assert z['cover_rescue_coupling_image_rank_upper']==0 and z['L']==row['L']
        # Evaluate all relevant H1 ambient lower bounds on quotient.
        B={name:ambient_lower(v) for name,v in [('xplus',L[x]),('xminus',-L[x]),('yplus',L[y]),('yminus',-L[y]),('cplus',L[c]),('rescue',L[x]-L[c])]}
        bs={k:v[0] for k,v in B.items()};assert min(bs.values())>0;bounds[tuple(bs.values())]+=1
        # positive fields have index difference3, at least one per
        # character under free Z3 and h0=h3=0.
        for i in (x,y,c):
            a=row['cohom'][i];assert a[0]==a[3]==0 and a[1]-a[2]==3
        # Actual cover cohomological F-flatness at cubic order;
        # h^2(O_X)=0 (CY). Need higher Kuranishi terms for full vacuum.
        rows.append(dict(L=row['L'],families=[x+1,y+1,c+1],ambient_character_minima=bs,
            ambient_factor_cohomology={k:v[1] for k,v in B.items()},
            reverse_rescue_h1=row['h1_singlets'][f'{c+1}{x+1}'],
            Dflat_weights=[4,5,3,3,1,1],cubic_F_obstruction_rank=0))
    assert len(rows)==45
    return dict(rows=rows,ambient_minima_histogram=[dict(bounds=list(k),count=v) for k,v in bounds.items()],
        bound_key_order=['xplus','xminus','yplus','yminus','cplus','rescue'],
        scope='canonical quadratic D-flat and cubic holomorphic F-flat on cover at zero FI, 27c VEV added; positive fields regular index lower bounds, ambient character lower bounds conditional on stated Z3 action and equivariant descent; no all-order D/F-flatness or actual Majorana/proton coefficients')
if __name__=='__main__':
    import sys
    print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]),indent=2))
