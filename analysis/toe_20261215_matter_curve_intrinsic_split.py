"""Actual curve vs base evaluation: canonical two-plus-one exact sequence
within the three-family kernel, over the same finite prime.
"""
import json,sys,runpy,numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent;p=10009
sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
RUR=json.loads((P/'toe_20261215_matter_divisor_rur_results.json').read_text())['rows']
MAP=json.loads((P/'toe_20261215_matter_evaluation_map_results.json').read_text())['rows']
u=sp.symbols('u');U=lambda z:sp.Poly(z,u,modulus=p)
def main():
    E=g['ev'](4,2);Q,V=g['quot'](E);assert Q.shape==(3,18)
    G=Q@g['jetaction'](4,2)@V%p;w=g['w'];rhs=[];rows=[]
    for i in range(3):
        K,_=g['null'](G-pow(w,i,p)*np.eye(3,dtype=int));assert K.shape==(3,1)
        z=V@K[:,0]%p;T=g['jetaction'](4,2);z=(z+pow(w,(-i)%3,p)*(T@z%p)+pow(w,(-2*i)%3,p)*(T@T%p@z%p))*pow(3,-1,p)%p
        assert np.array_equal(T@z%p,pow(w,i,p)*z%p) and np.array_equal(Q@z%p,K[:,0]);rhs.append(z)
    Ev=g['ev'](16,6);Rinv=g['rightinv'](Ev);mons=g['mons'](16);weight=np.array([(e[1]+2*e[2])%3 for e in mons])
    for r,m in zip(RUR,MAP):
        # Restore homogeneous degree12 curve equation from affine terms.
        dct={(12-e[0]-e[1],e[0],e[1]):c for e,c in r['curve']}
        f=np.array([dct.get(e,0) for e in g['mons'](12)],dtype=np.int64)
        J=g['jm'](f,12,2,4)
        R=U(sum(c*u**j for j,c in enumerate(m['R36'])));H=U(sum(c*u**j for j,c in enumerate(m['v_as_polynomial_u'])))
        up=[U(1)];vp=[U(1)]
        for j in range(16):up.append((up[-1]*U(u)).rem(R));vp.append((vp[-1]*H).rem(R))
        M=np.array([[int(z.nth(i))%p for i in range(36)] for z in [(up[e[1]]*vp[e[2]]).rem(R) for e in mons]],dtype=np.int64).T
        blocks=[]
        for i in range(3):
            target=J@rhs[i]%p;q=Rinv@target%p;q[weight!=i]=0
            assert np.array_equal(Ev@q%p,target)
            ev=M@q%p;assert not any(ev[j] for j in range(36) if j%3!=i)
            extra=ev[i::3];B=np.array(m['blocks'][i]['evaluation_12_by_9']);Bfull=np.column_stack([B,extra])
            assert len(g['rr'](Bfull)[1])==10
            intrinsic,_=g['null'](Bfull.T);fam=np.array(m['blocks'][i]['three_family_kernel_12_by_3'])
            form=(extra@fam%p).reshape(1,3);assert np.any(form)
            inclusion,_=g['null'](form);assert inclusion.shape==(3,2) and not np.any(Bfull.T@fam@inclusion%p)
            # independent intrinsic basis spans same subspace as embedded fam.
            assert len(g['rr'](np.column_stack([intrinsic,fam@inclusion%p]))[1])==2
            blocks.append({'weight':i,'added_curve_section_polynomial':q.tolist(),'evaluation_12_by_10':Bfull.tolist(),'intrinsic_curve_kernel_12_by_2':intrinsic.tolist(),'family_to_base_obstruction_1_by_3':form.tolist(),'intrinsic_in_family_3_by_2':inclusion.tolist()})
        rows.append({'char':r['char'],'full_curve_eval_rank_cover':30,'base_eval_rank_cover':27,'quotient_exact_sequence':[2,3,1],'blocks':blocks})
    return {'prime':p,'rows':rows,'scope':'actual finite-field base vs curve evaluation; canonical subspace dimension2 and quotient dim1, not a canonical complement, mass splitting or Yukawa coefficient'}
if __name__=='__main__':(P/'toe_20261215_matter_curve_intrinsic_split_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
