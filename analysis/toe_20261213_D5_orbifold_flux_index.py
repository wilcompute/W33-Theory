"""Conditional chiral D5 reflection compactification: exact lattice descent, flux index, overlap test."""
import numpy as np,sympy as sp,itertools as it,json
from pathlib import Path
from scipy.linalg import eigvalsh
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
I=sp.eye(5)
# Standard D5 and D4 bases (simple roots), orthogonal circle 2e5.
D=sp.Matrix.hstack(*[I[:,i]-I[:,i+1] for i in range(4)],I[:,3]+I[:,4])
H=sp.Matrix.hstack(I[:,0]-I[:,1],I[:,1]-I[:,2],I[:,2]-I[:,3],I[:,2]+I[:,3],2*I[:,4])
assert abs(D.det())==2 and abs(H.det())==4
S=smith_normal_form(D.inv()*H,domain=ZZ)
assert sorted(abs(x) for x in S.diagonal())==[1,1,1,1,2]
glue=I[:,0]+I[:,4];assert all(x.is_Integer for x in D.inv()*glue)
assert not all(x.is_Integer for x in H.inv()*glue)
assert all(x.is_Integer for x in H.inv()*(2*glue))
reflection=sp.diag(1,1,1,1,-1)
assert all(x.is_Integer for x in D.inv()*reflection*D)
# Projection to horizontal Z4, pullback unit-charge flux from base.
def pf(A):return A[0,1]*A[2,3]-A[0,2]*A[1,3]+A[0,3]*A[1,2]
F=sp.zeros(5);F[0,1]=1;F[1,0]=-1;F[2,3]=3;F[3,2]=-3
assert reflection.T*F*reflection==F
FD=D.T*F*D;FH=H.T*F*H
assert all(x.is_Integer for x in FD)
baseidx=pf(F[:4,:4]);coveridx=abs(pf(FH[:4,:4]))
assert baseidx==3 and coveridx==6
# In product cover T4_D4 x S1_(2), free glide (e1,1). y-constant
# spinors descend to base T4_Z4 exactly, cutting index in half.
# Reflection P=gamma5_ext tensor Gamma5_int anticommutes tangent Dirac
# matrices and commutes normal gamma, so massless equation covariant.
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]);Id=np.eye(2)
G=[np.kron(X,Id),np.kron(Y,Id),np.kron(Z,X),np.kron(Z,Y)]
C=G[0]@G[1]@G[2]@G[3];assert np.allclose(C@C,np.eye(4))
P=np.kron(C,C)
ext=[np.kron(g,np.eye(4)) for g in G];internal=[np.kron(C,g) for g in G]+[np.kron(C,C)]
assert all(np.allclose(P@g+g@P,0) for g in ext+internal[:4])
assert np.allclose(P@internal[-1]-internal[-1]@P,0)
# Numerical overlap index independently on rectangular base 2-tori,
# with uniform plaquette flux and Wilson kernel. Product index equals 3.
def overlap_index(N,flux,m0=1):
 n=N*N;I=np.eye(n,dtype=complex);Tx=np.zeros((n,n),complex);Ty=Tx.copy()
 ix=lambda x,y:(x%N)*N+y%N
 for x,y in it.product(range(N),repeat=2):
  a=ix(x,y);Tx[a,ix(x+1,y)]=np.exp(-2j*np.pi*flux*y/N**2)
  Ty[a,ix(x,y+1)]=np.exp(2j*np.pi*flux*x/N) if y==N-1 else 1
 pla=Tx@Ty@Tx.conj().T@Ty.conj().T
 assert np.max(abs(pla-np.exp(2j*np.pi*flux/N**2)*I))<1e-12
 W=(2-m0)*I-(Tx+Tx.conj().T+Ty+Ty.conj().T)/2
 D0=np.kron(W,Id)+np.kron((Tx-Tx.conj().T)/2,X)+np.kron((Ty-Ty.conj().T)/2,Y)
 HH=np.kron(I,Z)@D0;assert np.max(abs(HH-HH.conj().T))<1e-12
 ev=eigvalsh(HH);idx=-int(round(np.sign(ev).sum()/2))
 assert abs(idx)==abs(flux) and min(abs(ev))>.1
 return dict(N=N,flux=flux,index=idx,kernel_gap=float(min(abs(ev))))
rows=[overlap_index(N,q) for N in [6,8,10] for q in [-3,-1,0,1,3]]
assert all(next(x for x in rows if x['N']==N and x['flux']==1)['index']*next(x for x in rows if x['N']==N and x['flux']==3)['index']==3 for N in [6,8,10])
out=dict(D5_to_D4_circle_glue='Z2',D5_basis=np.array(D,dtype=int).tolist(),D4_circle_basis=np.array(H,dtype=int).tolist(),glue_vector=list(map(int,glue)),
 horizontal_projection='Z4',reflection_fixed_components_before_glide=2,reflection_fixed_components_after_glide=1,
 integral_flux_on_D5=np.array(FD,dtype=int).tolist(),flux_quanta=[1,3],
 cover_T4_index=int(coveridx),descended_T4_index=int(baseidx),orbifold_4D_chiral_index_magnitude=3,
 overlap_index_rows=rows,
 scope='Conditional continuum construction: charge-one massless 9D Dirac in supplied internal gauge representation, pulled-back positive horizontal U(1) flux, trivial circle holonomy and reflection parity. At y=0 and1 fixed slices identified by glide; y=1/2 quotient has free horizontal shift. Orbifold projects one external chirality. Numerical 2D overlap product comparator, not native E8 Dirac index. No derivation of flux (1,3), Spin10 gauge origin, anomaly inflow, backreaction, supersymmetry or full particle spectrum.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_D5_orbifold_flux_index.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
