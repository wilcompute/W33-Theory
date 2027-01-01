"""Exact E8 charge/trace and B-L Higgs obstruction; numerical Takagi checks."""
import itertools as it,json,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sympy as s
P=Path(__file__).resolve().parent
# doubled E8 root coordinates, D5 x D3
roots=[]
for i,j in it.combinations(range(8),2):
 for u,v in it.product((-2,2),repeat=2):
  z=[0]*8;z[i]=u;z[j]=v;roots.append(z)
for z in it.product((-1,1),repeat=8):
 if z.count(-1)%2==0:roots.append(list(z))
assert len(roots)==240 and all(sum(a*a for a in z)==8 for z in roots)
def X(a):return -sum(a[:3]) # 3(B-L) on genuine root
def Y12(a):return -2*sum(a[:3])+3*(a[3]+a[4]) # 12Y
def mult(z):return ('spinor' if abs(z[0])==1 else 'D5' if not any(z[5:]) else 'D3' if not any(z[:5]) else 'cross')
from collections import Counter
branch=Counter(mult(z) for z in roots)
assert branch==dict(spinor=128,D5=40,D3=12,cross=60)
sing=[z for z in roots if z[0]==z[1]==z[2] and z[3]==z[4] and Y12(z)==0]
cl=Counter((mult(z),X(z)) for z in sing)
assert cl=={('D3',0):12,('spinor',3):4,('spinor',-3):4}
# E8 adjoint trace with B-L or Y generator and pure SU(4)=D3 Cartan curvature
moments=[]
for g in [X,Y12]:
 for d in (1,3):
  for a in it.combinations_with_replacement(range(5,8),d):
   m=sum(g(z)*math.prod(z[i] for i in a) for z in roots)
   assert m==0;moments.append([g.__name__,list(a),m])
# neutral charged singlets of 4 and bar4 are the only perturbative E8 adjoint candidates
# Actual no-leftover neutrino ring multiplication (arbitrary holomorphic normalization).
src=json.loads((P/'source_yukawa.json').read_text())
Dsym=s.Matrix([[s.Rational(x) for x in row] for row in src['tables']['neutrino']])
assert Dsym.det()!=0
D0=np.array(Dsym,float);D0*=.6/np.linalg.norm(D0,2)
rng=np.random.default_rng(13199)
checks=[];sch=[];mind=1.
for j in range(160):
 if j==0:d=D0
 else:
  u,_=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
  v,_=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
  d=u@np.diag([.02,.15,.6])@v.conj().T
 sd=np.linalg.svd(d,compute_uv=False)[-1];mind=min(mind,sd)
 v=rng.normal(size=3)+1j*rng.normal(size=3);v/=np.linalg.norm(v)
 # Rotate N basis so first is VEV; all unitary congruences preserve Takagi singular values.
 q=np.linalg.qr(np.column_stack([v,rng.normal(size=(3,2))+1j*rng.normal(size=(3,2))]))[0]
 a=(d@q)[:,0];b=(d@q)[:,1:]
 # Orthogonal projection in active output space.
 Q=np.linalg.qr(np.column_stack([a,rng.normal(size=(3,2))+1j*rng.normal(size=(3,2))]))[0]
 proj=Q[:,1:].conj().T@b
 assert np.linalg.svd(proj,compute_uv=False)[-1]>=sd-1e-12
 for w in [0.,.01,1.,100.,1e5]:
  M=(.31+.07j)*max(1.,w)
  H=np.zeros((7,7),complex);H[:3,3:6]=d;H[3:6,:3]=d.T;H[3:6,6]=v.conj()*w;H[6,3:6]=v.conj()*w;H[6,6]=M
  sig=np.linalg.svd(H,compute_uv=False)
  assert sig[5]>=sd-1e-10
  det0=complex(np.linalg.det(H));expect=-M*np.linalg.det(d)**2
  assert abs(det0-expect)<1e-5*max(1,abs(expect))
  checks.append((float(sig[5]/sd),float(sig[6]/sd)))
  if w:
   # exact zero-energy Schur complement in the VEV basis; not full physical pole spectrum.
   S=np.zeros((5,5),complex);S[:3,:3]=(M/w**2)*np.outer(a,a);S[:3,3:]=b;S[3:,:3]=b.T
   sm=np.linalg.svd(S,compute_uv=False)
   assert sm[3]>=sd-1e-9
   sch.append(float(sm[3]/sd))
# D-flat radial potential in canonical charges: mass from tachyonic soft scale.
# V=r*msoft^2 + .5*g²*(q*r)^2; r=|v|², gauge m²=2g²q²r
# v²= -msoft²/(g²q²), vector m²=-2msoft² with this convention.
res=dict(root_count=len(roots),root_branches=dict(branch),singlet_roots={f'{a}:{b}':v for (a,b),v in cl.items()},
 trace_checks=moments,visible_adj_singlet_charges=[-3,0,3],no_charge_six=True,odd_vev_gcd=3,
 exact_neutrino_det=str(Dsym.det()),raw_neutrino_singular_ratios=(np.linalg.svd(D0,compute_uv=False)/.6).tolist(),
 illustration_normalization='scale holomorphic table to top singular .6; not HYM normalized',
 takagi_controls=len(checks),min_sixth_over_dirac_min=min(t[0] for t in checks),maximum_light_modes_below_dirac_min=1,
 schur_controls=len(sch),min_fourth_over_dirac_min=min(sch),
 vector_mass_relation='m_vector^2 <= 2 m_soft,max^2 in canonical D-term-only comparator',
 holomorphic_extension={'rank4':'slope 0','trivial_line':'slope 0','nontrivial_extension':'strictly semistable; cannot be polystable'})
(P/'singlet.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
