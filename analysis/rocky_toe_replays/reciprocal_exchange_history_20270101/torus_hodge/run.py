"""Exact weighted primal/dual harmonic decomposition on the Csaszar/Szilassi torus."""
import sympy as s
from collections import deque
from itertools import combinations
from pathlib import Path
from sympy.matrices.normalforms import smith_normal_form
import json,random
P=Path(__file__).parent
def invs(A):
 return [abs(int(x)) for x in smith_normal_form(A,domain=s.ZZ).diagonal() if abs(x)>1]
def obj(A):
 return [[str(x) for x in row] for row in A.tolist()]
def incidence(n,edges):
 M=s.zeros(n,len(edges))
 for k,(i,j) in enumerate(edges):M[i,k]=-1;M[j,k]=1
 return M
def cycle(M):
 # choose a spanning tree, solve exact reduced incidence
 n,m=M.shape;T=[]
 for k in range(m):
  if M[:,T+[k]].rank()>len(T):T.append(k)
  if len(T)==n-1:break
 other=[k for k in range(m) if k not in T]
 R=M[:-1,T]; assert abs(R.det())==1
 V=s.zeros(m,len(other)); Q=-R.inv()*M[:-1,other]
 for k,i in enumerate(other):V[i,k]=1
 for k,i in enumerate(T):V[i,:]=Q[k,:]
 assert M*V==s.zeros(n,len(other));return V,other
def extension(M,F):
 C,idx=cycle(M);F=F[:,:-1];f=F[idx,:];assert C*f==F
 for i,j in combinations(range(C.cols),2):
  U=f.row_join(s.eye(C.cols)[:,[i,j]])
  if abs(U.det())==1:return F,C[:,[i,j]],C
 raise AssertionError("no primitive two-cycle extension found")
def hodge(F,H,G):
 K=F.T*G*F;A=H.T*G*H-H.T*G*F*K.inv()*F.T*G*H
 return A,K
def trees(M,W):
 return (M[:-1,:]*W*M[:-1,:].T).det()
def main():
 E=list(combinations(range(7),2)); idx={e:i for i,e in enumerate(E)}
 B=incidence(7,E)
 tri=[(i,(i+1)%7,(i+3)%7) for i in range(7)]+[(i,(i+3)%7,(i+2)%7) for i in range(7)]
 F=s.zeros(21,14)
 for j,t in enumerate(tri):
  for a,b in zip(t,t[1:]+t[:1]):
   F[idx[tuple(sorted((a,b)))],j]=1 if a<b else -1
 assert B*F==s.zeros(7,14) and F*s.ones(14,1)==s.zeros(21,1)
 assert all(sum(abs(z) for z in F[i,:])==2 for i in range(21))
 D=F.T
 Fb,X,C=extension(B,F)
 Db,Y,H=extension(D,B.T)
 Q=X.T*Y;assert abs(Q.det())==1
 # intrinsic displacement lattice
 dv={1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
 W=s.Matrix([dv[(j-i)%7] for i,j in E]);assert B*W==s.zeros(7,2) and F.T*W==s.zeros(14,2)
 assert W.rank()==2 and abs(W[[idx[(0,1)],idx[(0,2)]],:].det())==1
 # full rank primitive harmonic basis, exact orthogonal lattice index
 cut=B.T[:,:-1]; dualcut=F[:,:-1]; Z=cut.row_join(dualcut).row_join(W)
 G0=W.T*W; L=B[:-1,:]*B[:-1,:].T; Ld=D[:-1,:]*D[:-1,:].T
 dets=[int(x.det()) for x in (L,Ld,G0)]; assert Z.T*Z==s.diag(L,Ld,G0)
 assert int(abs(Z.det()))**2==dets[0]*dets[1]*dets[2]
 # each metric exact rational comparison
 rng=random.Random(20270101);rows=[]
 for k in range(25):
  diag=[s.Integer(1)]*21 if k==0 else [s.Rational(rng.randint(1,7),rng.randint(1,7)) for _ in E]
  G=s.diag(*diag); Gi=G.inv()
  A,K=hodge(Fb,X,G);Adual,Kdual=hodge(Db,Y,Gi)
  assert Adual==Q.T*A.inv()*Q
  Tp=trees(B,Gi); Td=trees(D,G)
  assert A.det()*Td==G.det()*Tp
  assert K.det()==Td and Kdual.det()==Tp
  assert (C.T*G*C).det()==G.det()*Tp
  assert (H.T*Gi*H).det()==Gi.det()*Td
  rows.append(dict(case=k,metric=obj(A),dualmetric=obj(Adual),det=str(A.det()),primal_tree=str(Tp),dual_tree=str(Td),prod_weights=str(G.det())))
 out=dict(primal_edges=len(E),faces=len(tri),primal_rank=C.cols,dual_rank=H.cols,intersection_pairing=obj(Q),unweighted_tree_counts=dets[:2],harmonic_gram=obj(G0),harmonic_smith=invs(G0),cut_smith=invs(L),dual_cut_smith=invs(Ld),orthogonal_lattice_index=int(abs(Z.det())),periods=obj(W.T*X),dual_periods=obj(W.T*Y),weighted_cases=rows)
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='weighted_cases'},indent=2))
if __name__=='__main__':main()
