"""Explicit 27-dimensional code-preserving, filtration-breaking paired pulse."""
import numpy as np,itertools as it,json,pathlib
from scipy.linalg import expm
P=pathlib.Path(__file__).parent
def Wd(d,x,z):
 w=np.exp(2j*np.pi/d);X=np.roll(np.eye(d,dtype=complex),x,axis=0);Z=np.diag(w**(z*np.arange(d)))
 return w**(x*z*pow(2,-1,d)%d)*(X@Z)
def W(v):return np.kron(Wd(3,v[0],v[3]),Wd(9,v[1],-v[2]))
def logical(v):return np.kron(Wd(3,v[0],v[3]),Wd(3,v[1],-v[2]))
B=np.zeros((9,3),complex)
for a,k in it.product(range(3),repeat=2):B[a+3*k,a]=1/np.sqrt(3)
V=np.kron(np.eye(3),B);Pe=V@V.conj().T
a=(0,1,0,0);b=(0,0,0,1)
A=W(a);C=W(b);H=A+A.conj().T+C+C.conj().T
assert np.linalg.norm(H@Pe-Pe@H)<1e-12
t=4*np.pi/9;U=expm(-1j*t*H);Ulog=V.conj().T@U@V
assert np.linalg.norm(U@V-V@Ulog)<1e-12
def pair(a,b):return (-a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1])%3
def T(a,v):return tuple((x+pair(a,v)*y)%3 for x,y in zip(v,a))
out=[]
for v in it.product(range(3),repeat=4):
 target=logical(T(a,T(b,v)));actual=Ulog@logical(v)@Ulog.conj().T
 phase=np.trace(target.conj().T@actual)/9
 out.append(np.max(np.abs(actual-phase*target)))
 assert abs(abs(phase)-1)<1e-12
assert max(out)<1e-12
# Demonstrate not a physical mixed-Weyl isometry, using Z9 primitive.
Q=U@W((0,0,1,0))@U.conj().T
overlaps=[abs(np.trace(W(w).conj().T@Q)/27) for w in it.product(range(3),range(9),range(9),range(3))]
assert max(overlaps)<.999
# Show averaged Hamiltonians isolate individual directions, then Pauli phases yield both quadratures.
# Pauli D commutes A, conjugates C by omega.
D=logical((1,0,0,0));K=V.conj().T@H@V
F=sum(np.linalg.matrix_power(D,j)@K@np.linalg.matrix_power(D.conj().T,j) for j in range(3))/3
assert np.max(np.abs(F-(logical(a)+logical(a).conj().T)))<1e-12
# 40 nonzero projective directions, real and imaginary quadrature for each.
pts=[]
for v in it.product(range(3),repeat=4):
 if any(v) and next(x for x in v if x)==1:pts.append(v)
S=[]
for v in pts:
 X=logical(v);S.extend([X+X.conj().T,1j*(X-X.conj().T)])
gram=np.array([[np.trace(x@y).real for y in S] for x in S]);assert np.max(abs(gram-18*np.eye(80)))<1e-10
outdict={'dwell_time':t,'logical_Clifford_residual':max(out),'code_leakage_norm':np.linalg.norm(U@V-V@Ulog),'maximum_Weyl_overlap_outside_code':max(overlaps),'full_su9_orthogonal_generators':len(S),'Lie_Gram_residual':np.max(abs(gram-18*np.eye(80)))}
(P/'pulse.json').write_text(json.dumps(outdict,indent=2)+'\n');print(json.dumps(outdict,indent=2))
