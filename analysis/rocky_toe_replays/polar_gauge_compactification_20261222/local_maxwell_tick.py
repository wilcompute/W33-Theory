"""Exact gauge-invariant local kick/drift update on the actual 85050-edge fibre."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np,json,math
import sympy as s
ns={'__file__':__file__};exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
B1,B2=ns['B1'],ns['B2'];L=B2@B2.T
g=int(np.max(np.asarray(abs(L).sum(axis=1)).ravel()))
# Cartesian spatial product contributes <=12 to Hodge bound.
n=math.isqrt(g+12)+1;h=F(1,n);assert h*h*(g+12)<4
rng=np.random.default_rng(129);A=rng.integers(-2,3,L.shape[0],dtype=np.int64)
E=B2@rng.integers(-1,2,B2.shape[1],dtype=np.int64)
assert np.all(B1@E==0)
a0=L@A
Eh=2*n*E-a0
An=2*n*n*A+Eh
En=2*n*n*Eh-L@An
assert np.all(B1@Eh==0) and np.all(B1@En==0)
def dot(x,y):return sum(int(a)*int(b) for a,b in zip(x,y))
def modified(a,ad,e,ed):
 la=L@a
 return F(dot(e,e),2*ed**2)+F(dot(a,la),2*ad**2)-F(dot(la,la),8*n*n*ad**2)
H0=modified(A,1,E,1);H1=modified(An,2*n*n,En,4*n**3);assert H0==H1
# Exact oscillator invariant for arbitrary h,U,K,lambda.
dt,U,K,lam=s.symbols('h U K lam',positive=True)
z=dt**2*U*K*lam
M=s.Matrix([[1-z/2,dt*U],[-dt*K*lam*(1-z/4),1-z/2]])
G=s.diag(K*lam*(1-z/4),U)
assert all(s.expand(a)==0 for a in M.T*G*M-G)
assert s.expand(M.det()-1)==0
rows=[]
for N in [4,8,16,32,64,128]:
 v=4*math.sin(math.pi/N)**2;omega=math.acos(1-float(h*h)*v/2)/float(h)
 rows.append({'N':N,'omega_times_N':omega*N})
print(json.dumps({'edge_count':len(A),'plaquette_count':B2.shape[1],'row_sum_bound_L':g,'discrete_step':str(h),'gauss_exact':True,'modified_energy_exact':str(H0),'oscillator_determinant_one':True,'modified_energy_invariant_symbolic':True,'dispersion':rows},indent=2))
