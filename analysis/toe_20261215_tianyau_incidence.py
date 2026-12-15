"""Exact projective two-arrow incidence geometry from actual Q(omega) pencils.
No higher matter products computed. Import replays exact jet tensor certificate.
"""
import itertools as it,json,numpy as np,sympy as sp
from toe_20261211_tianyau_exact_cyclotomic_yoneda import pencils,K,ar,rank,rr,null,dm,mm,min_indices,inv
t=sp.symbols('t');ext=K.ext.as_expr()
interp=inv(ar([[a**b for b in range(7)] for a in range(7)]))
def poly(V,r,c):
    vals=ar([dm((V[0]+a*V[1])[np.ix_(r,c)]).det() for a in range(7)])
    q=mm(interp,vals[:,None])[:,0]
    return sp.Poly(sum(K.to_sympy(v)*t**b for b,v in enumerate(q)),t,extension=ext)
def run():
    rows=[]
    for i in range(3):
        V=pencils[i,i];ri=min_indices(V);li=min_indices(V.transpose(0,2,1));reg=6-sum(ri)-sum(li)
        cols=rr(V[0])[1];rs=rr(V[0][:,cols].T)[1];P=poly(V,rs,cols)
        for r,c in it.product(it.combinations(range(8),6),repeat=2):
            if P.degree()==reg:break
            if tuple(r)==tuple(rs) and tuple(c)==tuple(cols):continue
            q=poly(V,r,c)
            if not q.is_zero:P=sp.gcd(P,q).monic()
        assert P.degree()==reg
        # P is gcd of all maximal minors: regular-block KCF gives exact degree,
        # so once reached it cannot fall further.
        specials=[];rank1_dim=2;sing_dim=3
        for f,m in sp.factor_list(P)[1]:
            assert f.degree()==1, 'extend field for nonlinear roots'
            root=K.from_sympy(-f.nth(0)/f.nth(1));R=V[0]+V[1]*root
            L=null(R.T)[0];B=null(R)[0];n=B.shape[1]
            assert L.shape[1]==n and n>2
            deriv=rank(mm(mm(L.T,V[1]),B))
            # For this parameter: projective kernel pair product, one
            # independent nonzero bilinear condition iff derivative rank>0.
            dim=2*(n-1)-int(deriv>0)
            sing_dim=max(sing_dim,dim);rank1_dim=max(rank1_dim,n-1)
            specials.append({'parameter':str(K.to_sympy(root)),'multiplicity':m,'rank':8-n,'nullity':n,'derivative_pairing_rank':deriv,'singular_pair_fiber_dim':dim})
        R0=null(V[0])[0];L0=null(V[0].T)[0]
        assert rank(mm(mm(L0.T,V[1]),R0))==0
        common=8-rank(np.vstack(V));common_left=8-rank(np.vstack(V.transpose(0,2,1)))
        assert common==ri.count(0) and common_left==li.count(0)
        # rank1 projection stratum closure union of projective kernels.
        # Generic kernel incidence dimension3? P1 parameter + P1 kernel=2.
        # Common kernel points have every parameter; outside common kernel
        # pencil parameter is unique. For right indices [0,0], generic
        # union is only P1 (or exceptional kernels), reduce accordingly.
        generic_union=1 if common==2 else 2
        rank1_dim=max([generic_union]+[q['nullity']-1 for q in specials])
        Xex=max(rank1_dim+6,(common-1+7) if common else -1)
        assert Xex<12 and sing_dim<=10
        rows.append({'char':i,'regular_size':reg,'right_indices':ri,'left_indices':li,'specials':specials,'rank_le1_base_dim':rank1_dim,'rank0_right_dim':common,'rank0_left_dim':common_left,'exceptional_projection_dimension_upper':Xex,'singular_locus_dimension_upper':sing_dim,'projective_X_dim':12,'codimension_singular_lower':12-sing_dim})
    # Hilbert function O(1,2): 8*36 minus 2*8, no Koszul overlap.
    return {'rows':rows,'H0_O_1_2':8*36-2*8,'canonical_class':'O(-6,-6)','generic_projection_fiber':'P^5','generic_nonzero_kappa_zero_fiber':'P^4','scope':'two-arrow projective F-flat branch; no HYM stability for all points or actual kappa tensor'}
if __name__=='__main__':
    ans=run()
    from pathlib import Path
    Path(__file__).with_name('toe_20261215_tianyau_incidence_results.json').write_text(json.dumps(ans,indent=2,default=int)+'\n')
    print(json.dumps(ans,indent=2,default=int))
