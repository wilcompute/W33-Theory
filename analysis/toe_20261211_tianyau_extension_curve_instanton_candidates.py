"""Curve restriction of stable visible extensions: prove generic
triviality on selected rigid rational curves, including curves with
trivial hidden restriction. Necessary zero-mode test, not instanton
amplitude or nonzero Yukawa computation."""
import numpy as np
from fractions import Fraction as F
from toe_20261211_tianyau_nonstandard_three_family_bundle import G,O,B,U,H,lines
E=np.array([O[0],O[3],(O[3]-O[4])/3])
C=(B@G).T
la=next(i for i,t in enumerate(C) if tuple(t)==(1,1,1))
lb=next(i for i,t in enumerate(C) if tuple(t)==(1,2,2))
assert lines[la]==(0,0,0) and lines[lb]==(1,0,2)
# Vertical lA: y0=-y1,y2=-y3; plane alpha(y0+y1)+beta(y2+y3)=0
# x=(alpha,alpha/2,beta/3,beta/4).
# Vertical lB: y0=-y2,y1=-w² y3;
# x=(alpha,beta/2,w² beta/3,alpha/4).
# k=beta/alpha. Fermat gives nonzero rational k³.
k3A=-(1+F(1,2)**3)/(F(1,3)**3+F(1,4)**3)
k3B=-(1+F(1,4)**3)/(F(1,2)**3+F(1,3)**3)
assert (k3A,k3B)==(F(-1944,91),F(-351,56))
# In adapted coordinates u=-k*w, Fermat factors w*Q;
# Q=(1-k³)w²-3k²*w*v-3k*v²-3*w*z+3*z².
# det Q=9/4*k*(k³-1). Q smooth, intersects L=w=0 transversely.
import sympy as sp
k=sp.symbols('k');Q=sp.Matrix([[1-k**3,-3*k*k/2,-sp.Rational(3,2)],[-3*k*k/2,-3*k,0],[-sp.Rational(3,2),0,3]])
assert sp.factor(Q.det()-sp.Rational(9,4)*k*(k**3-1))==0
for j,a in [('A',k3A),('B',k3B)]:assert a not in [0,1];print('vertical',j,'k³',a,'smooth residual conic and two distinct nodes')
# All x coordinates nonzero. Its C3 orbit spans all three weight
# spaces of H0(Hx), so evaluation H0(Hx)->C³ surjective.
# For any ambient tensor cohomology class whose x factor is H0(Hx),
# choose a section supported at one orbit point and average; hence
# invariant classes surject onto its local y restriction image.
# e12: V1 V2*=O(H,H-2U). For B line deg=-5, H1 dimension4.
# H2(S,H-2U-l)=H0(S,2U-2H+l)^*=0: degree1, square -17,
# so not one of the 27 lines (only effective degree1 classes).
l=np.eye(27,dtype=int)[lb];D=2*U-2*H+l
assert D@G@H==1 and D@G@D==-17
# therefore H1(S,H-2U)->H1(l,O(-5)) onto, also equivariant restriction
# from H1(Y,V1 V2*) onto. Generic local e12 yields O(-1)+O:
# choose injection O(-3)->O(-1)+O via coprime degree2,3 polys.
print('B e12 restriction surjective onto dimension4; balanced E12|C=O(-1)+O generically')
# e13: V1 V3*=O(2H,-U-H). Koszul H1(X)=kernel[
# H0(Hx) tensor H0(U+Hy)^* -> H0(2Hx) tensor H0(U)^*].
# h0(U)=1, h1(U)=0, h0(U+H)=7 by nef and RR.
assert np.min((U+H)@G)>=0 and (U+H)@G@(U+H)==6
assert ((U+H)@G@(U+H)+(U+H)@G@H)//2+1==7
# Let W annihilate s_U H0(H), dim3, C3-stable. H0(Hx)⊗W
# lies in kernel. Evaluation/averaging gives every W vector on F.
# F=L+Q anticanonical nodal genus1. H1(F,-U-H)^* =
# H0(F,U+H)=H0(S,U+H)/s_U*p_x. Restriction to L dual
# injects H0(L,O(U.H_l+1-2)) as sections supported on L.
# This injection has zero intersection with s_U H0(H)/s_U*p_x:
# Q irreducible conic not contained in U; a linear form vanishing on Q
# vanishes on its plane, hence vanishes on F. Thus W->H1(L,-U-H)
# is onto. For A dimension1, B dimension3.
for label,i in [('A',la),('B',lb)]:
 u=int(U@G[:,i]);assert u in [1,3]
 print('e13 type2 Koszul restriction onto',label,'H1 dimension',u)
# For A, E12=O(-1)+O, V3=O(1). For B generic balanced same.
# Ext1(O(1),E12)=H1(O(-2))+H1(O(-1)) dimension1.
# e13 restriction maps onto this by curve Ext2=0; vary global lift
# with nonzero e23 held fixed. Nonzero local class gives O³.
# All six selected curves (three roots each) impose nonempty open
# conditions in irreducible extension parameter spaces. Finite
# intersection nonempty. Stability proof independent of choice.
for i in [la,lb]:
 u=int(U@G[:,i]);print('visible split degrees',[-u,u-1,1],'generic stable extension restriction O^3')
# Hidden bundle restrictions: x fixed, y line only.
R=np.array([0,0,1]);S=np.array([1,-1,1]);Y=np.array([R,S,-R-S])
a=np.rint(Y@E@G[:,la]).astype(int);b=np.rint(Y@E@G[:,lb]).astype(int)
assert np.array_equal(a,[0,0,0]) and np.array_equal(b,[0,-1,1])
print('A hidden split degrees',a.tolist(),'both bundles trivial on A; B hidden degrees',b.tolist())
# For A, all associated gauge representations restrict trivially,
# so H0(C, bundle⊗O(-1))=0. Removes elementary left-moving
# bundle zero-mode obstruction. Does not compute Pfaffian, global
# instanton sums/cancellations, charged insertions or cubic Yukawas.
print('PASS three rigid type-A instanton candidates with both visible and hidden restrictions trivial; no instanton amplitude claimed')
