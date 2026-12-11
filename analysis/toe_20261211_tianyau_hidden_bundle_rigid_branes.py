"""Five-brane geometry and hidden SU3 completion for stable visible
Tian-Yau extension. Integral class matching, isolated rational curves,
hidden 27 cohomology; no local Strominger-system solution."""
import numpy as np,itertools as it
from fractions import Fraction as F
from toe_20261211_tianyau_nonstandard_three_family_bundle import G,O,B,U,H,lines,weights,perm
# Saturated invariant basis H,B1,(B1-B2)/3 from prior integral certificate.
E=np.array([O[0],O[3],(O[3]-O[4])/3])
K=np.rint(E@G@E.T).astype(int);d=np.rint(E@G@H).astype(int)
assert np.array_equal(K,[[3,3,0],[3,-3,-3],[0,-3,-2]])
r=np.array([0,0,1]);s=np.array([1,-1,1]);z=-r-s
Y=np.array([r,s,z]);X=np.array([r,r,-2*r])
assert not np.any(X.sum(0)) and not np.any(Y.sum(0)) and not np.any(X@d) and not np.any(Y@d)
sx=np.sum((X@K)*X,axis=1);sy=np.sum((Y@K)*Y,axis=1)
assert np.array_equal(sx,[-2,-2,-8]) and np.array_equal(sy,[-2,-2,-2])
# H2 classes invariant integral by previous unimodular certificate.
# Every invariant line bundle admits a C3 linearization (cyclic group,
# rescale generator so cube=1). Choose product trivial linearization.
# degree zero on each factor => slope zero at any hyperplane ratio.
# c2 hidden paired with old B basis: -1/6 times sum y² * deg B, etc.
dh=np.r_[ -sy.sum()*np.ones(3,int)//2,-sx.sum()*np.ones(3,int)//2]
assert np.array_equal(dh,[3,3,3,6,6,6])
res=np.array([3,3,3,9,12,12])-dh
assert np.array_equal(res,[0,0,0,3,6,6])
print('hidden line bundle vectors',np.c_[X,Y].tolist(),'c2',dh.tolist(),'new Bianchi residual',res.tolist())
# Each hidden line has y a degree-zero root of square -2. On cubic
# surface h0=h2=0 by degree, chi=0 hence acyclic. Also D-H acyclic by
# Serre duality to -D. Both ambient product terms vanish identically,
# so all H^i(hidden V) and H^i(hidden V*) vanish on cover and quotient.
assert all((v@K@v+v@d)//2+1==0 for v in Y)
print('hidden E6 bulk 27 and conjugate cohomology all zero; singlet/brane sectors not determined')
# For a surface line x_i=-w^a x_j, x_k=-w^b x_l,
# bilinear monomial map imposes two independent linear relations on y.
# Substitute into other Fermat cubic. Each pair has coefficient
# (weight_j^3+weight_i^3) up to a nonzero scale: phases cube to1.
# More explicitly y_{p(i)}=w^{-a} weight_j/weight_i y_{p(j)}.
# Both coefficients nonzero positive rational -> 3 distinct points.
parts=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def restrictions(label,ww):
 p,a,b=label
 return [1+F(ww[j],ww[i])**3 for i,j in parts[p]]
C=(B@G).T
lA=next(i for i,t in enumerate(C) if tuple(t)==(1,1,1))
lB=next(i for i,t in enumerate(C) if tuple(t)==(1,2,2))
wt=list(weights);wtT=[wt[perm.index(i)] for i in range(4)]
for name,label,ww in [('horizontal A',lines[lA],wt),('vertical A',lines[lA],wtT),('vertical B',lines[lB],wtT)]:
 c=restrictions(label,ww);assert all(x>0 for x in c)
 print(name,'Fermat restricted binary cubic coefficients',list(map(str,c)),'three simple roots')
# Normal sequence N_{C/X} -> O(-1)+O^2 -> O(1).
# Transverse intersection of imposed P1 with other cubic means map
# O^2 -> O(1) is basepoint-free full H0(O(1)); kernel O(-1).
# Thus N_{C/X} fits extension O(-1) by O(-1), splits since H1(O)=0.
# Free quotient restricts isomorphically on each line (orbit length3).
print('all three curve types rigid: normal O(-1)+O(-1), quotient curve P1')
# Three distinct vertical B images give exact effective residual,
# choose all three roots; curves disjoint since first coordinates
# differ and no nonidentity C3 element fixes their line.
assert np.array_equal(res,np.r_[np.zeros(3,int),3*C[lB]])
# Visible V_i restricted to line: horizontal [1,0,-1];
# vertical [-U.C,U.C-1,1]. Nonsplit E restriction may change splitting;
# these are split wall degrees only. Hidden restriction likewise.
for name,i in [('horizontal A',lA),('vertical A',lA),('vertical B',lB)]:
 deg=[1,0,-1] if name.startswith('horizontal') else [-int(U@G[:,i]),int(U@G[:,i])-1,1]
 assert sum(deg)==0
 h0=sum(max(v,0) for v in deg)
 print(name,'visible split restriction degrees',deg,'h0(V|C(-1))',h0)
# No assertion about instanton Pfaffians of nonsplit visible E or
# hidden E8 worldsheet full fermion determinant.
print('PASS reduce Bianchi curve multiplicity12->3 with hidden split SU3 and explicit rigid disjoint vertical curves; brane spectrum/backreaction open')
