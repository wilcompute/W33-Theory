"""Congruent null reflection closure, odd-valence obstruction, and actual Pachner flip."""
import sympy as s
import numpy as np
from itertools import combinations,product
from fractions import Fraction
from pathlib import Path
import json
E=list(combinations(range(4),2))
def patterns():
    # ideal vertex Euclidean links have reciprocal angle sums 1/2
    triples=[]
    for a in range(5,7):
      for b in range(a,21):
        inv=Fraction(1,2)-Fraction(1,a)-Fraction(1,b)
        if inv>0 and inv.numerator==1 and inv.denominator>=b:triples.append((a,b,inv.denominator))
    assert triples==[(5,5,10),(6,6,6)]
    cand=[]
    for v in product((5,6,10),repeat=6):
        if all(tuple(sorted(v[E.index(e)] for e in combinations(tri,2))) in triples for tri in combinations(range(4),3)):
            cand.append(v)
    assert len(cand)==4 and sum(x==(6,)*6 for x in cand)==1
    return triples,cand
def mats(v):
    C=s.eye(4)
    for (i,j),m in zip(E,v):C[i,j]=C[j,i]=-s.cos(2*s.pi/m)
    G=C.inv().applyfunc(s.simplify)
    assert all(G[i,i]==0 for i in range(4))
    assert all(G[i,j].is_negative for i,j in E)
    assert all(s.simplify(sum(C.row(i))).is_negative for i in range(4))
    R=[]
    for i in range(4):
        T=s.eye(4);T[:,i]-=2*C[:,i]/C[i,i]
        assert (T*T-s.eye(4)).applyfunc(s.simplify)==s.zeros(4)
        assert (T.T*G*T-G).applyfunc(s.simplify)==s.zeros(4)
        # Verify two-solution local record-conservation law: fixing all shared inner
        # products gives one affine line in facet normal. Null norm fixes sign.
        ids=[j for j in range(4) if j!=i]
        proj=s.zeros(4,1)
        x=G.extract(ids,ids).inv()*G.extract(ids,[i])
        for j,b in zip(ids,x):proj[j]=s.simplify(b)
        assert (2*proj-s.eye(4)[:,i]-T[:,i]).applyfunc(s.simplify)==s.zeros(4,1)
        R.append(T)
    return C,G,R
def loops():
    triples,cs=patterns();rows=[]
    for v in cs:
       C,G,R=mats(v);ls=[]
       for (i,j),m in zip(E,v):
           T=s.eye(4)
           for k in range(m):T=(T@R[i if k%2==0 else j]).applyfunc(s.simplify)
           n=T.shape[0];nz=[]
           for k in range(n):
               q=[l for l in range(n) if s.simplify(T[l,k])!=0]
               nz.append(q)
           monomial=all(len(q)==1 for q in nz) and len({q[0] for q in nz if len(q)==1})==n
           if monomial:monomial=all(T[q[0],k].is_positive for k,q in enumerate(nz))
           assert monomial==(m%2==0)
           if m%2==0:assert T==s.eye(4)
           ls.append(dict(facets=[i,j],valence=m,return_ray_permutation=monomial,return_nonzero_entries=sum(map(len,nz)),return_trace=str(s.simplify(s.trace(T)))))
       rows.append(dict(valences=v,loops=ls))
    # Stronger all-d ideal vertex normal bounds.
    c=(s.sqrt(5)-1)/4
    assert (2-6*c-(s.Rational(1,2)-c)).is_negative
    assert (1-3*c).is_positive
    dims=[]
    for d in range(5,17):
        n=d-1;ub=s.simplify(n*(1-(n-1)*c))
        dims.append(dict(d=d,all_ones_bound=str(ub),bound_numeric=float(ub),excluded=(d>=6)))
        if d>=6:assert ub.is_negative
    return dict(triples=triples,candidates=rows,dimension_bounds=dims,d5_single_six_cosine_excess=float(6*c+s.Rational(1,2)-c-2),d5_all_five_min_eigenvalue=float(1-3*c))
def flip():
    # two regular 4D null cells sharing apex+three rays.
    G=s.eye(4)-s.ones(4);e=s.eye(4)
    rays=[e[:,i] for i in range(4)]+[e[:,0]+e[:,1]+e[:,2]-e[:,3]]
    assert all((u.T*G*u)[0]==0 for u in rays)
    left=[(0,1,2,3),(0,1,2,4)]
    right=[(a,b,3,4) for a,b in combinations(range(3),2)]
    out=[]
    for side,ts in [('two',left),('three',right)]:
      for t in ts:
        V=s.Matrix.hstack(*[rays[i] for i in t]);K=V.T*G*V;M=K.inv()
        ws={str((i,j)):str(-M[i,j]) for i,j in E}
        neg=sum(bool(M[i,j]>0) for i,j in E)
        c=-M[0,1]/s.sqrt(M[0,0]*M[1,1]) # internal hinge after flip last two rays, opposed by first two
        out.append(dict(side=side,tet=t,gram=K.tolist(),inverse=[[str(x) for x in row] for row in M.tolist()],negative_base_edges=neg,apex_row_sums=[str(sum(M.row(i))) for i in range(4)],hinge_cos=str(c)))
        if side=='three':assert neg==2 and c==-s.Rational(1,2)
        else:assert neg==0 and c==s.Rational(1,2)
    # In both triangulations, exact normalized 4-volume sums agree.
    norms=[sum(abs(s.Matrix.hstack(*[rays[i] for i in t]).det()) for t in ts) for ts in (left,right)]
    # finite clipped simplices triangulate same actual bipyramid only if new ray endpoint
    # intersection on shared triangle yes: u+v=e0+e1+e2, but sums/coeff differ,
    # hence finite endpoints are NOT coplanar. Hyperbolic/projective cell cones coincide.
    # Instead use common time-plane slice sum coordinates=1.
    rr=[u/sum(u) for u in rays]
    normslice=[sum(abs(s.Matrix.hstack(*[rr[i] for i in t]).det()) for t in ts) for ts in (left,right)]
    assert normslice[0]==normslice[1]
    # Independent exact 1-to-4 impossibility: future null cone strictly convex in projective slice:
    # positive combo of >=2 distinct rays norm negative; example centroid.
    z=sum(rays[:4],s.zeros(4,1))/4
    assert (z.T*G*z)[0]==-s.Rational(3,4)
    return dict(cells=out,raw_radial_determinant_sums=[str(x) for x in norms],common_slice_volume_sums=[str(x) for x in normslice],centroid_norm=str((z.T*G*z)[0]))
def main():
    r=dict(closure=loops(),pachner=flip())
    # JSON symbolic gram entries are integers
    return r
if __name__=='__main__':
    r=main();j=json.dumps(r,indent=2,default=str);print(j);Path(__file__).with_suffix('.json').write_text(j+'\n')
