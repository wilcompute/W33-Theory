"""Exact flux point group, Clifford irreducibility, and explicit W33 Payne magnetic intertwiner."""
import numpy as np,itertools as it,json
from collections import Counter
from pathlib import Path
F=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
G=[]
for p in it.permutations(range(4)):
 for s in it.product([-1,1],repeat=4):
  g=np.eye(4,dtype=int)[:,p]*s
  if np.array_equal(g.T@F@g,F):G.append(g)
assert len(G)==24
# All signed permutations preserve the quadratic transition sign (all Fij odd).
u=np.array([0,1,1,1]);v=np.array([1,0,2,1]);B=np.column_stack([u,v])
coords={tuple(B@np.array([a,b])%3):(a,b) for a,b in it.product(range(3),repeat=2)}
images={tuple(np.column_stack([coords[tuple(g@u%3)],coords[tuple(g@v%3)]]).ravel()) for g in G}
SL={tuple(a) for a in it.product(range(3),repeat=4) if (a[0]*a[3]-a[1]*a[2])%3==1}
assert images==SL
orders=Counter(next(i for i in range(1,13) if np.array_equal(np.linalg.matrix_power(g,i),np.eye(4))) for g in G)
assert orders=={1:1,2:1,3:8,4:6,6:8}
# Point group plus magnetic translations acts projectively as the qutrit Clifford group.
# Two-copy adjoint invariants of translations: W_a tensor W_-a.
# Point group transitive on nonzero a, phases cancel; commutant dimension2.
orb={tuple(np.array(M).reshape(2,2)@np.array([1,0])%3) for M in SL};assert len(orb)==8
w=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,w,w*w])
def rho(g):
 a,b,d=g;return w**((a+2*b*d)%3)*np.linalg.matrix_power(X,b)@np.linalg.matrix_power(Z,d)
H=list(it.product(range(3),repeat=3));ix={g:i for i,g in enumerate(H)}
def mul(g,h):
 a,b,d=g;c,e,f=h
 return ((a+c+b*f-d*e)%3,(b+e)%3,(d+f)%3)
assert all(np.allclose(rho(mul(g,h)),rho(g)@rho(h)) for g,h in it.product(H,repeat=2))
# W33 raw shell coordinates from BT1789: form(g,h)=a-c+b*f-d*e.
def adj(g,h):
 a,b,d=g;c,e,f=h
 return g!=h and (a-c+b*f-d*e)%3==0
A=np.array([[adj(g,h) for h in H]for g in H],int)
V=np.array([[g!=h and g[1:]==h[1:] for h in H]for g in H],int)
P=A+V;assert np.all(P.sum(1)==10) and np.array_equal(P@P,5*np.eye(27,dtype=int)-4*P+5*np.ones((27,27),int))
# Matrix coefficient Fourier embeddings: L_h T_j = T_j rho(h).
Ts=[np.array([rho(g).conj().T[j,:]/3 for g in H]) for j in range(3)]
assert np.max(abs(np.column_stack(Ts).conj().T@np.column_stack(Ts)-np.eye(9)))<1e-12
for h in H:
 inv=tuple(-x%3 for x in h);perm=[ix[mul(inv,g)] for g in H]
 assert np.array_equal(P[np.ix_(perm,perm)],P)
 for T in Ts:assert np.max(abs(T[perm]-T@rho(h)))<1e-12
# Actual graph action on magnetic family representation: Payne adjacency
# is right convolution; 3x3 block on multiplicity space, not family factor.
T=np.column_stack(Ts);AP=T.conj().T@P@T
M=np.array([[np.trace(AP[3*i:3*i+3,3*j:3*j+3])/3 for j in range(3)]for i in range(3)])
assert np.max(abs(AP-np.kron(M,np.eye(3))))<1e-12
ev=np.linalg.eigvalsh(M);assert np.max(abs(ev-np.rint(ev)))<1e-10
# Bergman projector diagonal: rho(x)=3 sum_n s(n) exp(-pi sqrt(3)|n|²/2) exp(2pi i n^T F x).
# Distinct Fourier labels since F invertible. Parseval: int rho²=9 theta^4.
# Product Gram on normalized Sym² has trace int rho², dim6, hence scalar 3/2 theta^4.
theta=sum(np.exp(-np.pi*np.sqrt(3)*n*n) for n in range(-20,21))
c=float(1.5*theta**4)
mag=json.loads((Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_projector_lift.json').read_text())
err=float(max(abs(np.array(mag['grid_rows'][-1]['product_Gram_eigenvalues'])-c)))
assert err<1e-9
out=dict(exact_product_Gram_scalar='(3/2) [sum_{n in Z} exp(-pi sqrt(3) n^2)]^4',product_Gram_scalar=c,normalized_Yukawa_singular_value=float(np.sqrt(c)),analytic_numeric_residual=err,
 flux_point_group_order=len(G),point_group_element_orders={str(k):v for k,v in orders.items()},magnetic_symplectic_image='SL(2,3)',projective_clifford_group_order=216,
 two_copy_commutant_dimension=2,symmetric_square_irreducible=True,
 Payne_group_law='(a,b,d)*(c,e,f)=(a+c+b f-d e,b+e,d+f) mod3',
 Schr_rep='omega^(a+2bd) X^b Z^d',Fourier_embedding='T_j(g)=row_j(rho(g)^dagger)/3',
 Payne_multiplicity_block_eigenvalues=np.rint(ev).astype(int).tolist(),
 scope='Exact point group and abstract Clifford irreducibility force the continuum multiplication Gram scalar on Sym² (provided full metric and cocycle symmetry). Payne regular shell embeds three copies of the magnetic irrep by explicit matrix coefficients; choice of generators/basis is not canonical, trinification gauge intertwiner not established. Graph spectrum on multiplicity not family factor.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_flux_Clifford_Payne.json').write_text(json.dumps(out,indent=2))
