"""Exact strain-clock invariant of equal spin-one tetrahedral singlet."""
import numpy as np,json,itertools as it
from scipy.linalg import eigh,expm
n=3;Jz=np.diag([1.,0,-1]);Jp=np.array([[0,np.sqrt(2),0],[0,0,np.sqrt(2)],[0,0,0]])
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),Jz];I=np.eye(3)
def loc(i,A):
 x=np.array([[1.]])
 for j in range(4):x=np.kron(x,A if j==i else I)
 return x
S=[[loc(i,A) for A in J] for i in range(4)]
C=sum(sum(S[i][a] for i in range(4))@sum(S[i][a] for i in range(4)) for a in range(3))
v,U=eigh(C);P=U[:,v<1e-9];assert P.shape[1]==3
# real basis as Casimir matrix real; numerical complex phases removed by reconstructing real eigenvectors
v,U=eigh(C.real);P=U[:,v<1e-9]
def dot(i,j):return P.T@sum(S[i][a]@S[j][a] for a in range(3))@P
A,B,D=[dot(0,j) for j in [1,2,3]];Id=np.eye(3)
assert np.linalg.norm(A+B+D+2*Id)<1e-12
assert max(np.linalg.norm(dot(0,j)-dot(*[k for k in range(1,4) if k!=j])) for j in [1,2,3])<1e-12
chi=1j*(A@dot(1,2)-dot(1,2)@A)
lam=eigh(chi,eigvals_only=True);omega0=lam[-1];chi=chi/omega0
X=[a+2*Id/3 for a in (A,B,D)]
rng=np.random.default_rng(5);rows=[]
for i in range(150):
 d=rng.normal(size=3);d-=d.mean();d*=rng.uniform(.01,1.2);omega=rng.uniform(.2,2.)
 T=sum(x*y for x,y in zip(d,X));H=omega*chi+T
 tr2=np.trace(H@H).real;tr3=np.trace(H@H@H).real
 assert abs(tr2-(2*omega**2+7*np.dot(d,d)))<1e-10
 assert abs(tr3-30*np.prod(d))<1e-10
 eig=eigh(H,eigvals_only=True)
 assert np.max(abs(eig**3-(omega**2+3.5*np.dot(d,d))*eig-10*np.prod(d)))<1e-10
 rows.append(dict(d=d.tolist(),omega=omega,trace2=tr2,trace3=tr3,levels=eig.tolist(),level_spacing_difference=float((eig[2]-eig[1])-(eig[1]-eig[0]))))
# all 6 orientations of a one-zero coefficient preserve exact equidistance for all amplitude
sweet=[]
for d in it.permutations((1.,-1.,0.)):
 for a in [.01,.1,1.,10.]:
  H=chi+sum(a*x*y for x,y in zip(d,X));eig=eigh(H,eigvals_only=True);tar=np.sqrt(1+7*a*a)
  assert max(abs(eig-np.array([-tar,0,tar])))<1e-10
  sweet.append(dict(d=d,a=a,gap=float(eig[2]),res=float(max(abs(eig-np.array([-tar,0,tar]))))))
scaling=[]
for a in [.2,.1,.05,.025,.0125,.00625]:
 d=a*np.array([2.,-1.,-1.]);H=chi+sum(x*y for x,y in zip(d,X));eig=eigh(H,eigvals_only=True)
 scaling.append(dict(a=a,middle=float(eig[1]),middle_over_a3=float(eig[1]/a**3),avg_gap=float((eig[2]-eig[0])/2),normalized_gap_shift=float(((eig[2]-eig[0])/2-1)/a**2)))
print(json.dumps(dict(volume_spectrum=lam.tolist(),random_controls=rows,sweet_directions=sweet,small_strain=scaling),indent=2))
