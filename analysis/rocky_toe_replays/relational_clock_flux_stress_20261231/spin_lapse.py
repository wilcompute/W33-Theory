"""3D spinorial lapse brackets via exact finite Fourier matrix elements."""
import json,numpy as np
from scipy.linalg import expm,polar
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
pauli=[sx,sy,sz]; A=[np.kron(sz,s) for s in pauli]; beta=np.kron(sx,np.eye(2)); Sig=[np.kron(np.eye(2),s) for s in pauli]; I=np.eye(4)
def dot(v,arr): return sum(x*y for x,y in zip(v,arr))
def H(k,m,a,reg):
 k=np.array(k)
 if a==0: return dot(k,A)+m*beta
 return dot(np.sin(a*k)/a,A)+(m+(sum(1-np.cos(a*k))**reg/a if reg else 0))*beta
def single(l,s,k,m,a,reg):
 l,s,k=map(np.array,[l,s,k]); h=lambda p:H(p,m,a,reg)
 # H_l H_s then H_s H_l, each exact anticommutator vertex.
 ab=(h(k+s)+h(k+l+s))@(h(k)+h(k+s))/4
 ba=(h(k+l)+h(k+l+s))@(h(k)+h(k+l))/4
 C=1j*(ab-ba)
 scalar=1j*np.dot(s-l,k+(l+s)/2)*I
 spin=-dot(np.cross(l,s),Sig)/2
 return C,scalar,spin
rng=np.random.default_rng(113)
test=[]
for j in range(150):
 l,s,k=rng.integers(-3,4,(3,3)); m=rng.uniform(0,3)
 c,d,o=single(l,s,k,m,0,0); residual=np.linalg.norm(c-d-o)
 assert residual<1e-12
 test.append(dict(l=l.tolist(),s=s.tolist(),k=k.tolist(),m=m,residual=float(residual),scalar_only_error=float(np.linalg.norm(c-d))))
# Hermitian cos/sin profiles, compare full smooth waves with finite lattice.
modesN={(0,0,0):1,(1,0,0):.25,(-1,0,0):.25,(0,1,1):.1j,(0,-1,-1):-.1j}
modesM={(0,0,0):1,(0,1,0):.2j,(0,-1,0):-.2j,(1,0,1):.15,(-1,0,-1):.15}
k=np.array([1,2,-1]); psi=np.array([1,1j,.4,-.2j]); psi=psi/np.linalg.norm(psi)
def wave(a,reg,m):
 exact={}; out={}; orb={}
 for l,n in modesN.items():
  for s,q in modesM.items():
   dest=tuple(np.array(l)+np.array(s)+k)
   C,D,O=single(l,s,k,m,a,reg)
   for dic,op in [(exact,D+O),(out,C),(orb,D)]:
    dic[dest]=dic.get(dest,0)+n*q*op@psi
 return float(np.sqrt(sum(np.linalg.norm(out[t]-exact[t])**2 for t in out))),float(np.sqrt(sum(np.linalg.norm(orb[t]-exact[t])**2 for t in out)))
rows=[]
for n in (24,48,96,192,384):
 for reg in (0,1,2):
  for m in (.7,2):
   err,spin=wave(2*np.pi/n,reg,m)
   rows.append(dict(n=n,regulator=reg,m=m,error=err,omitted_spin_error=spin))
# Affine strain commutator: each symmetric linear map has no antisymmetric first-order
# frame rotation. Their polar group commutator produces the antisymmetric [A,B].
P=np.array([[1,0,0],[0,-1,0],[0,0,0.]])
Q=np.array([[0,1,0],[1,0,0],[0,0,0.]])
C=P@Q-Q@P
rot=[]
for t in (.1,.05,.025,.0125):
 Cg=expm(t*P)@expm(t*Q)@expm(-t*P)@expm(-t*Q)
 R,U=polar(Cg)
 err=np.linalg.norm((R-np.eye(3))/t**2-C)
 phi=np.arctan2(R[1,0],R[0,0])
 rot.append(dict(t=t,normalized_rotation_error=float(err),angle=float(phi),stretch_norm=float(np.linalg.norm(U-np.eye(3))),spin_half_angle=float(phi/2)))
assert rot[-1]['normalized_rotation_error']<rot[0]['normalized_rotation_error']/8
# Sign check: real lapses N=cos x, M=cos y at x=y=pi/2 have cross-grad +z.
# Spin term is +sigma_z/2, observable phase difference in the next-order loop.
print(json.dumps(dict(exact_fourier=test,waves=rows,affine_holonomy=rot),indent=2))
