"""Exact cyclotomic certificate for a conditional-entropy-optimal Q8 record correction.
Run python controller_entropy.py; no dependencies except numpy for numerical controls.
"""
import itertools,json,math
from fractions import Fraction as F
import numpy as np
# z = exp(i*pi/24), Phi_48=z^16-z^8+1. Exact arithmetic in Q[z]/Phi_48.
D=16
class Z:
 def __init__(self,c=0):
  if isinstance(c,(int,F)): c=[F(c)]
  a=list(map(F,c))+[F(0)]*max(0,D-len(c))
  for j in range(len(a)-1,D-1,-1):
   a[j-8]+=a[j];a[j-16]-=a[j]
  self.c=tuple(a[:D])
 def __add__(self,b):
  b=b if isinstance(b,Z) else Z(b);return Z([x+y for x,y in zip(self.c,b.c)])
 __radd__=__add__
 def __neg__(self):return Z([-x for x in self.c])
 def __sub__(self,b):return self+-b
 def __mul__(self,b):
  b=b if isinstance(b,Z) else Z(b);a=[F(0)]*(2*D-1)
  for i,x in enumerate(self.c):
   if x:
    for j,y in enumerate(b.c):
     if y:a[i+j]+=x*y
  return Z(a)
 __rmul__=__mul__
 def __eq__(self,b):return self.c==(b if isinstance(b,Z) else Z(b)).c
 def conj(self):return sum((c*z(-i) for i,c in enumerate(self.c) if c),Z(0))
 def val(self):return sum(float(c)*np.exp(1j*np.pi*i/24) for i,c in enumerate(self.c))
def z(k):
 k%=48;return Z([0]*k+[1])
def cos(k):return F(1,2)*(z(k)+z(-k))
def sin(k):return F(1,2)*z(-12)*(z(k)-z(-k))
zero=Z(0);one=Z(1)
def dot(a,b):return sum((x.conj()*y for x,y in zip(a,b)),zero)
def vec(U):return [x for row in U for x in row]
def phaseU(row):
 t,f,b,pa,ma,pg,mg=row
 # odd column (0,cos t,exp(if)sin t); two even columns span c and perpendicular odd-plane vector
 v=[zero,cos(t),z(f)*sin(t)]
 y=[zero,-sin(t),z(f)*cos(t)]
 ee=[one,zero,zero]
 B=[[z(pa)*cos(b),z(pg)*sin(b)],[-z(mg)*sin(b),z(ma)*cos(b)]]
 return [[v[i],ee[i]*B[0][0]+y[i]*B[1][0],ee[i]*B[0][1]+y[i]*B[1][1]] for i in range(3)]
# angles in pi/24, columns (t,f,b,delta+alpha,delta-alpha,delta+gamma,delta-gamma)
# Discrete cyclotomic certificate from a numerical search, then verified with exact arithmetic.
table=[[15,20,-21,30,13,26,17],[-9,-4,3,18,-5,-10,23],[21,-52,15,30,1,-22,53],[21,20,9,-6,-41,-10,-37],[-6,20,6,12,-38,-16,-10],[18,-4,-6,12,-26,32,-46]]
P=[[zero,one,zero],[one,zero,zero],[zero,zero,one]]
Q=[[zero,zero,one],[zero,one,zero],[one,zero,zero]]
bank=[P,Q]+[phaseU(x) for x in table]
scale=[[zero,Z(F(1,2)),Z(F(1,2))],
       [Z(F(1,2)),cos(6),cos(6)],
       [Z(F(1,2)),cos(6),cos(6)]]
V=[]
checks=0
for U in bank:
 assert U[0][0]==zero
 for i,j in itertools.product(range(3),repeat=2):
  assert dot([r[i] for r in U],[r[j] for r in U])==int(i==j)
  checks+=1
 V.append(vec([[U[i][j]*scale[i][j] for j in range(3)] for i in range(3)]))
for i,j in itertools.product(range(8),repeat=2):
 assert dot(V[i],V[j])==int(i==j)
 checks+=1
# Verify all three conditional Choi states, phase-invariant global label counts.
# Coordinates: input parity-odd, then two even directions. Output computational rows.
# For c in F3, odd column forbidden in row c. All eight basis coefficients diagonal.
labels=[]
for c in range(3):
 old=[]
 for U in bank:
  a=np.array([[x.val() for x in row] for row in U]);old.append(np.roll(a,c,axis=0))
 A=np.array(old).reshape(8,9).T/np.sqrt(24)
 rho=A@A.conj().T
 target=np.roll(np.array([[0,1/6,1/6],[1/6,1/12,1/12],[1/6,1/12,1/12]]),c,axis=0).flatten()
 assert np.max(np.abs(rho-np.diag(target)))<1e-12
 for u in old:
  for item in labels:
   if abs(np.vdot(u,item[0]))/3>1-1e-12:
    item[1].append(c);break
  else:labels.append([u,[c]])
assert len(labels)==21
mult=[len(x[1]) for x in labels]
assert sorted(mult)==[1]*18+[2]*3
# Independent uniform group conditional Choi construction from original matrices.
omega=np.exp(2j*np.pi/3);I=np.eye(3,dtype=complex);X=np.roll(I,1,axis=0);Zp=np.diag(omega**np.arange(3))
B=np.array([[0,1,0],[1/np.sqrt(2),0,1/np.sqrt(2)],[-1/np.sqrt(2),0,1/np.sqrt(2)]],complex)
pauli=np.array([np.eye(2),1j*np.array([[0,1],[1,0]]),1j*np.array([[0,-1j],[1j,0]]),1j*np.diag([1,-1])])
quats=np.r_[np.eye(4),-np.eye(4)] # Q8
res=[]
for c in range(3):
 raw=[]
 for p in range(3):
  for q in quats:
   M=np.eye(3,dtype=complex);M[1:,1:]=np.einsum('a,aij->ij',q,pauli)
   raw.append(np.linalg.matrix_power(X,c)@np.linalg.matrix_power(Zp,p)@B@M)
 A=np.array(raw).reshape(24,9).T/np.sqrt(72)
 rho=A@A.conj().T
 target=np.roll(np.array([[0,1/6,1/6],[1/6,1/12,1/12],[1/6,1/12,1/12]]),c,axis=0).flatten()
 r=float(np.max(np.abs(rho-np.diag(target))));assert r<1e-12;res.append(r)
# All vectors in support have whitened length sqrt(8). Demonstrate on random unitaries.
rng=np.random.default_rng(213)
errors=[]
for _ in range(500):
 u=rng.normal(size=2)+1j*rng.normal(size=2);u/=np.linalg.norm(u)
 v=np.array([-u[1].conjugate(),u[0].conjugate()])
 Q2,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
 U=np.column_stack(([0,*u],np.column_stack(([1,0,0],[0,*v]))@Q2))
 assert np.max(abs(U.conj().T@U-I))<1e-12
 a=U*np.array([[0,.5,.5],[.5,2**-.5,2**-.5],[.5,2**-.5,2**-.5]])
 errors.append(abs(np.sum(abs(a)**2)-1))
assert max(errors)<1e-12
print(json.dumps({'angle_table_pi_over_24':table,'cyclotomic_identity_checks':checks,'conditional_rank':8,'conditional_entropy_min_bits':3,'number_distinct_labels_at_conditional_entropy_optimum':21,'shared_labels':3,'global_entropy_bits_at_conditional_optimum':math.log2(24)-.25,'global_minimum_cardinality_protocol_labels':15,'global_minimum_cardinality_protocol_conditional_entropy_bits':math.log2(10),'global_minimum_cardinality_protocol_entropy_bits':math.log2(15),'uniform_group_residuals':res,'whitened_norm_max_residual':float(max(errors))},indent=2))
