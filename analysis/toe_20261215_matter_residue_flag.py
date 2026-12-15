"""Residue representative of H1(L1) inside actual 3-family kernel.
Finite prime; identifies full filtered flag, not yet cubic cup tensor.
"""
import json,sys,runpy,itertools as it,numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent;p=10009;sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
RUR=json.loads((P/'toe_20261215_matter_divisor_rur_results.json').read_text())['rows']
MAP=json.loads((P/'toe_20261215_matter_evaluation_map_results.json').read_text())['rows']
SPL=json.loads((P/'toe_20261215_matter_curve_intrinsic_split_results.json').read_text())['rows']
Adata=json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows']
u,v=sp.symbols('u v');U=lambda z:sp.Poly(z,u,modulus=p)
P2=lambda Q:sp.Poly.from_dict({tuple(e):c for e,c in Q},u,v,modulus=p)
def pol(a,d):return sp.Poly.from_dict({e[1:]:int(c)%p for e,c in zip(g['mons'](d),a) if c},u,v,modulus=p)
def main():
 K,_=g['null'](g['ev'](5,2));assert K.shape==(21,3)
 M=np.column_stack([g['pm'](b,3,5)@K%p for b in g['bpol']])
 N,_=g['null'](M);assert N.shape==(12,3)
 sec=np.array([(K@N[:,j].reshape(4,3).T%p).T for j in range(3)])
 assert not np.any(M@N%p)
 rows=[]
 for r,m,c,a in zip(RUR,MAP,SPL,Adata):
    R=U(sum(q*u**j for j,q in enumerate(m['R36'])));H=U(sum(q*u**j for j,q in enumerate(m['v_as_polynomial_u'])))
    F=P2(r['curve']);ap=[[None]*4 for j in range(4)];av=np.array(a['matrix_coefficients'],dtype=np.int64)%p
    for q,(j,k) in enumerate(g['pairs']):ap[j][k]=ap[k][j]=pol(sum(int(t)*w for t,w in zip(av[10*q:10*q+10],g['xx']))%p,6)
    up=[U(1)];vp=[U(1)]
    for j in range(36):up.append((up[-1]*U(u)).rem(R));vp.append((vp[-1]*H).rem(R))
    def ev(P):
        y=U(0)
        for (i,j),q in P.terms():y=(y+q*up[i]*vp[j]).rem(R)
        return y
    minors=[P2(z) for z in r['minors']];Js=[ev(F.diff(v)*z.diff(u)-F.diff(u)*z.diff(v)) for z in minors]
    # Choose one linear combination of same adjugate coordinates having
    # nonzero derivative everywhere on reduced divisor.
    for z in range(1,100):
        w=[1,z,z*z];den=sum((t*h for t,h in zip(w,Js)),U(0)).rem(R)
        if sp.gcd(den,R).degree()==0:break
    else:raise AssertionError('no unit numerator derivative')
    inv=den.invert(R);mom=[]
    # Trace over reduced degree36 algebra with polynomial basis.
    tr=[]
    for j in range(36):
        q=up[j];t=0
        for i in range(36):
            t+=int((q*up[i]).rem(R).nth(i))
        tr.append(t%p)
    def trace(q):
        return sum(int(q.nth(i))*t for i,t in enumerate(tr))%p
    for s0 in sec:
        s=[pol(q,5) for q in s0];num=[]
        for j in range(1,4):
            Pm=[[s[a] if b==j else ap[a][b] for b in range(1,4)] for a in range(1,4)]
            a0,a1,a2=Pm[0];b0,b1,b2=Pm[1];c0,c1,c2=Pm[2]
            num.append(a0*(b1*c2-b2*c1)-a1*(b0*c2-b2*c0)+a2*(b0*c1-b1*c0))
        numer=sum((q*z for q,z in zip(w,num)),sp.Poly(0,u,v,modulus=p));rho=(ev(numer)*inv).rem(R)
        mom.append([trace((rho*q).rem(R)) for q in up[:36]])
    T=np.array(mom,dtype=np.int64).T;assert len(g['rr'](T)[1])==3
    blocks=[]
    for i in range(3):
        C=T[i::3];assert len(g['rr'](C)[1])==1
        full=np.array(c['blocks'][i]['evaluation_12_by_10']);assert not np.any(full.T@C%p), (r['char'],i,full.T@C%p)
        FAM=np.array(m['blocks'][i]['three_family_kernel_12_by_3']);I=np.array(c['blocks'][i]['intrinsic_curve_kernel_12_by_2'])
        x=C[:,next(j for j in range(3) if np.any(C[:,j]))]
        y=next(y for y in I.T if len(g['rr'](np.column_stack([x,y]))[1])==2)
        z=next(z for z in FAM.T if len(g['rr'](np.column_stack([x,y,z]))[1])==3)
        blocks.append({'weight':i,'filtered_family_basis_x_y_z':np.column_stack([x,y,z]).tolist(),'L1_residue_line':x.tolist()})
    rows.append({'char':r['char'],'adjugate_linear_combination':w,'residue_denominator_unit':True,'L1_flag_rank_cover':3,'blocks':blocks})
 return {'prime':p,'rows':rows,'scope':'actual residue identification of H1(L1) line within H1(E12) plane and H1(V) 3-space for each character; basis choices preserve flag; higher matter cup pairing not computed'}
if __name__=='__main__':(P/'toe_20261215_matter_residue_flag_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
