"""Soft flavor and one-heavy proton-dressing comparators, not a lifetime calculation."""
import json,itertools,math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
P=Path(__file__).resolve().parent
def I(a,b,c):
 assert min(a,b,c)>0
 return quad(lambda t:t/((t+a)*(t+b)*(t+c)),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
assert abs(I(1,1,1)-.5)<1e-12
def rot(theta):
 c,s=math.cos(theta),math.sin(theta)
 return np.array([[c,-s],[s,c]])
def G(t,a,b,theta):return rot(theta)@np.diag([1/(t+a),1/(t+b)])@rot(theta).T
def mix(t,a,b,theta):return math.cos(theta)*math.sin(theta)*(1/(t+a)-1/(t+b))
rows=[]
for theta in (.1,.3,.6):
 for a,b in [(1,1),(.25,4.),(1.,4.),(.8,1.2)]:
  integ=quad(lambda t:t/(t+1)*G(t,a,b,theta)[0,1]/(t+1),0,np.inf,epsabs=1e-12)[0]
  predicted=math.sin(theta)*math.cos(theta)*(I(a,1,1)-I(b,1,1))
  assert abs(integ-predicted)<1e-11
  # identical CKM and fermionic alignment in all cases: gauge soft rotations independent
  rows.append(dict(theta=theta,mass_sq=[a,b],dressing=integ,relative_to_degenerate=.5**-1*integ))
near=[]
theta=.4;c=math.sin(2*theta)
for d in [.1,.03,.01,.003]:
 a,b=1-d,1+d
 D=quad(lambda t:t*mix(t,a,b,theta)/(t+1)**2,0,np.inf,epsabs=1e-14)[0]
 R=quad(lambda t:t*mix(t,a,b,theta)**2/(t+1),0,np.inf,epsabs=1e-14)[0]
 near.append(dict(split=d,dressing=D,radiative_mass_kernel=R,dressing_over_split=D/d,mass_over_split_squared=R/d**2))
assert abs(near[-1]['dressing_over_split']-c/6)<1e-5 and abs(near[-1]['mass_over_split_squared']-c**2/12)<1e-5
# Independent CKM and common absolute quark frame. CKM fixed by Uu^dagger Ud.
def plane(n,m,x):
 q=np.eye(3);q[np.ix_([n,m],[n,m])]=rot(x);return q
C=plane(1,2,.042)@plane(0,2,.0037)@plane(0,1,.225)
raw=[]
for phi in [0,.1,.4,.8,math.pi/2]:
 U=plane(1,2,phi);Yu=U@np.diag([.001,.5,130.]);Yd=U@C@np.diag([.0023,.045,2.3])
 assert np.max(abs(U.T@(U@C)-C))<1e-12
 assert np.max(abs(np.linalg.svd(Yu,compute_uv=False)[::-1]-[.001,.5,130.]))<1e-12
 assert np.max(abs(np.linalg.svd(Yd,compute_uv=False)[::-1]-[.0023,.045,2.3]))<1e-12
 raw.append(dict(common_rotation=phi,heavy_overlap_charm=abs(U[2,1]),heavy_overlap_strange=abs((U@C)[2,1]),CKM23=abs(C[1,2])))
# Direct light-light chirality spurion T in degenerate soft mass approximation.
v=174.;tanb=50.;vd=v/math.sqrt(1+tanb**2);vu=vd*tanb
Km=.0105/(4*math.pi);Kq=2*.07/(3*math.pi)
mass={'mu':(.103,Km,vd,vu),'e':(.00049,Km,vd,vu),'s':(.045,Kq,vd,vu),'d':(.0023,Kq,vd,vu),'c':(.50,Kq,vu,vd),'u':(.001,Kq,vu,vd)}
needed={k:dict(holomorphic_T_over_M=2*m/(K*vr),wrong_Higgs_T_over_M=2*m/(K*vw)) for k,(m,K,vr,vw) in mass.items()}
# D-flat wrong-Higgs ray with light L,e; choose actual (not conjugate) field components.
# H_u=(0,r), L=(0,r), H_d=(sqrt(2)r,0), e=r. Their squared components yield D=0 exactly.
norms={'Hu':(0,1),'L':(0,1),'Hd':(2,0),'e':(1,0)}
assert sum(norms[k][0]-norms[k][1] for k in ('Hu','L','Hd'))==0
Y2=1*sum(norms['Hu'])-sum(norms['L'])-sum(norms['Hd'])+2*sum(norms['e']);assert Y2==0
BL=-sum(norms['L'])+sum(norms['e']);assert BL==0
# Hu dagger L e nonzero. If tree Y on light pair absent, no F quartic on this ray.
# For equal positive quadratic M² per field and ignoring extra μ/holomorphic terms:
# V=5 M² r² -2 C*r³ +lambda r⁴. Nonnegative for all r iff lambda>=C²/(5 M²).
quartic=needed['mu']['wrong_Higgs_T_over_M']**2/5
out=dict(dressing_cases=rows,near_degenerate=near,leading_analytic={'dressing':c/6,'radiative':c*c/12},fixed_CKM_controls=raw,required_direct_terms=needed,
    D_flat_ray=norms,D_Y2=Y2,D_BL=BL,wrong_Higgs_muon_quartic_needed_equal_mass_comparator=quartic,
    assumptions='Pass13199 alpha conventions; degenerate gaugino/sfermion mass M; small LR insertion; zero-momentum one-loop comparator; no full lifetime, HYM normalization, metastability analysis or flavor fit')
(P/'soft.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
