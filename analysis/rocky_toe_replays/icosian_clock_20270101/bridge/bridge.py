"""Actual spin-3/2 shear vs Dirac velocity+clock Clifford modules."""
import sympy as s,json
from pathlib import Path
I=s.I;r=s.Rational;rt=s.sqrt;j=r(3,2);m=[j-k for k in range(4)]
Jp=s.zeros(4)
for k in range(1,4):Jp[k-1,k]=rt(j*(j+1)-m[k]*(m[k]+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2*I),s.diag(*m)]
E=[s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
sm=lambda M:M.applyfunc(s.simplify)
G=[sm(rt(r(2,3))*sum((e[k,l]*(J[k]*J[l]+J[l]*J[k])/2 for k in range(3)for l in range(3)),s.zeros(4)))for e in E]
sig=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
D=[s.kronecker_product(sig[2],x)for x in sig]+[s.kronecker_product(x,s.eye(2))for x in sig[:2]]
assert sm(G[0]*G[1]*G[2]*G[3]*G[4])==sm(D[0]*D[1]*D[2]*D[3]*D[4])
# Solve U D_i = G_i U exact in the actual supplied bases.
basis=[]
for a in range(4):
 for b in range(4):
  u=s.zeros(4);u[a,b]=1;basis.append(u)
M=s.Matrix.hstack(*[s.Matrix([v for d,g in zip(D,G)for v in u*d-g*u])for u in basis])
ns=M.nullspace();assert len(ns)==1
U=sm(s.Matrix(4,4,list(ns[0])));scale=s.simplify(s.trace(U.H*U)/4);assert sm(U.H*U-scale*s.eye(4))==s.zeros(4)
U=sm(U/rt(scale));assert sm(U.H*U)==s.eye(4) and all(sm(U*d*U.H-g)==s.zeros(4)for d,g in zip(D,G))
JD=[s.kronecker_product(s.eye(2),a)/2 for a in sig]
def action(J,G):
 A=[sm(s.Matrix(5,5,lambda i,k:s.trace(G[i]*(-I*(j*G[k]-G[k]*j)))/4)) for j in J]
 for a,j in zip(A,J):
  for k in range(5): assert sm(-I*(j*G[k]-G[k]*j)-sum((a[i,k]*G[i]for i in range(5)),s.zeros(4)))==s.zeros(4)
 Cas=sm(-sum((a*a for a in A),s.zeros(5)))
 return A,Cas
left,CL=action(J,G);right,CR=action([sm(U*x*U.H) for x in JD],G)
assert CL==6*s.eye(5); assert CR.eigenvals()=={2:3,0:2}
# Any rotational-equivariant tuple map intertwines Casimirs, hence zero (spectra disjoint).
assert sm(CR-6*s.eye(5)).det()!=0
out=dict(intertwiner_U=[[str(x)for x in row]for row in U.tolist()],complex_kernel_dim=len(ns),exact_clifford_intertwiner=True,spin2_casimir=str(CL.eigenvals()),dirac_velocity_clock_casimir=str(CR.eigenvals()),physical_rotation_equivariant_linear_map_dimension=0)
(Path(__file__).parent/'bridge.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
