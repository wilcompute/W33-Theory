"""Exact local cube optical constraint and Regge symbol/kinetic compatibility.
Squared edge variations centered at edge midpoints. No supplied continuum ADM waves.
"""
from pathlib import Path
import itertools as it, json, math
import numpy as np
import sympy as sp
from scipy.linalg import null_space
D=np.array([(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)])
index={tuple(x):i for i,x in enumerate(D)}
axis=np.eye(3,dtype=int)
E=list(it.combinations(range(4),2))
T=[]
for perm in it.permutations(range(3)):
 v=np.vstack([np.zeros(3,int),np.cumsum(axis[list(perm)],axis=0)])
 edges=[(index[tuple(v[b]-v[a])],(v[a]+v[b])/2) for a,b in E]
 # h vec uses diag then xy,xz,yz; d^T h d
 A=np.array([[*(d*d),2*d[0]*d[1],2*d[0]*d[2],2*d[1]*d[2]]for d in [v[b]-v[a]for a,b in E]],float)
 R=np.linalg.inv(A);F=[]
 # independent barycentric gradient normals
 B=np.linalg.inv(np.column_stack([np.ones(4),v]))
 normals=-B[1:,:].T
 normals/=np.linalg.norm(normals,axis=1)[:,None]
 # local exact dihedral deficit slope wrt squared edge lengths, linear in h
 for a,b in E:
  i,j=sorted(set(range(4))-{a,b});n,m=normals[i],normals[j]
  sine=np.sqrt(max(0,1-(n@m)**2))
  r=[]
  for k in range(6):
   H=None
   h=R[:,k]
   H=np.array([[h[0],h[3],h[4]],[h[3],h[1],h[5]],[h[4],h[5],h[2]]])
   dn=-.5*(np.eye(3)-np.outer(n,n))@H@n;dm=-.5*(np.eye(3)-np.outer(m,m))@H@m
   r.append(-(dn@m+n@dm)/sine)
  F.append(r)
 # local Hessian of spatial Regge curvature action l epsilon
 L=np.array([np.linalg.norm(v[b]-v[a]) for a,b in E])
 S=np.diag(1/(2*L))@np.array(F)
 assert np.max(abs(S-S.T))<1e-14
 # kinetic quadratic mass from piecewise constant metrics
 P=np.diag([1,1,1,2,2,2]);t=np.array([1,1,1,0,0,0]);M=R.T@P@R/6;MD=R.T@(P-np.outer(t,t))@R/6
 T.append((edges, S, M,MD))
def symbol(k):
 k=np.array(k,float)
 G=2j*np.sin(D@k/2)[:,None]*D
 C=np.array([np.cos((k[1]-k[2])/2),np.cos((k[0]-k[2])/2),np.cos((k[0]-k[1])/2),-np.cos(k[2]/2),-np.cos(k[1]/2),-np.cos(k[0]/2),1])
 H=np.zeros((7,7),complex);M=H.copy();MD=H.copy()
 for ed,S,Q,QD in T:
  U=np.zeros((6,7),complex)
  for j,(i,x) in enumerate(ed): U[j,i]=np.exp(1j*x@k)
  H+=U.conj().T@S@U;M+=U.conj().T@Q@U;MD+=U.conj().T@QD@U
 # vertex lumped curvature: H=diag(1/(2 l))*d epsilon/d s
 SR=2*(np.sum(D*D,axis=1)*np.cos(D@k/2))@H
 L=np.vstack([np.eye(6),-C[:6]]) # body direction eliminated exactly
 H6=L.conj().T@H@L;M6=L.conj().T@M@L;MD6=L.conj().T@MD@L
 S6=SR@L;G6=G[:6]
 rank=np.linalg.matrix_rank(np.vstack([G6.conj().T,S6]),tol=1e-8)
 return G,C,H,M,MD,SR,L,H6,M6,MD6,S6,G6,rank
def finite_checks():
 rows=[];maxG=0;maxH=0;maxS=0;minscalar=1e9;bad=[]
 for n in [3,4,5,6,8]:
  for p in it.product(range(n),repeat=3):
   if p==(0,0,0):continue
   k=np.array(p)*2*np.pi/n;k=(k+np.pi)%(2*np.pi)-np.pi
   G,C,H,M,MD,SR,L,H6,M6,MD6,S,G6,rank=symbol(k)
   maxG=max(maxG,float(np.max(abs(C@G))));maxH=max(maxH,float(np.max(abs(H@G))));maxS=max(maxS,float(np.max(abs(S@G6))))
   minscalar=min(minscalar,float(np.linalg.norm(S)))
   # quotient by gauge, constrain scalar curvature: two-dimensional transverse space if rank=4
   B=null_space(np.vstack([G6.conj().T,S[None,:]]))
   if B.shape[1]!=2:
    bad.append((n,p,B.shape[1],float(np.linalg.norm(S))))
   else:
    K=-B.conj().T@H6@B;P=B.conj().T@M6@B
    v=np.linalg.eigvalsh(K)
    vals=np.linalg.eigvalsh(B.conj().T@MD6@B)
    # consistency of scalar and momentum under supplied tetrahedral DeWitt kinetic
    # A first-class Hamiltonian requires (S MD6^-1) on image G†
    if np.linalg.matrix_rank(MD6,tol=1e-8)==6:
     x=np.linalg.solve(MD6,S.conj());fit=G6@np.linalg.lstsq(G6,x,rcond=None)[0]
     defect=np.linalg.norm(x-fit)/max(1e-15,np.linalg.norm(x))
    else:defect=None
    rows.append(dict(n=n,p=p,minimum_R_curvature_positive=float(v[0]),maximum_R_curvature_positive=float(v[1]),kinetic_minimum=float(vals[0]),kinetic_maximum=float(vals[1]),scalar_preservation_defect=defect))
 assert maxG<1e-12 and maxH<1e-12 and maxS<1e-11
 return dict(cases=len(rows),zero_scalar_or_rank_failures=bad,max_cube_vertex_null=maxG,max_regge_vertex_null=maxH,max_scalar_vertex_null=maxS,min_scalar_norm=minscalar,minimum_positive_curvature=min(x["minimum_R_curvature_positive"] for x in rows),minimum_dewitt_kinetic=min(x["kinetic_minimum"] for x in rows),max_scalar_preservation_defect=max(x["scalar_preservation_defect"] or 0 for x in rows),samples=[x for x in rows if x["n"]==4 and x["p"] in [(1,0,0),(1,1,0),(1,1,1),(2,0,0),(2,2,0),(2,2,2)]],worst_curvature=sorted(rows,key=lambda x:(round(x["minimum_R_curvature_positive"],10),x["n"],x["p"]))[:5],worst_kinetic=sorted(rows,key=lambda x:(round(x["kinetic_minimum"],10),x["n"],x["p"]))[:5])
def raw_shift_failures():
 # Independent tetrad-integrated DeWitt metric and natural local scalar:
 # eliminate shifts by stationary Schur form if nonsingular; singular cross
 # coupling is a consistency failure, not repaired by pseudoinverse.
 rows=[];sing=0;inconsistent=[];negative=[];minval=1e9;maxcross=0
 for n in (3,4,5,6,8):
  for p in it.product(range(n),repeat=3):
   if p==(0,0,0):continue
   k=np.array(p)*2*np.pi/n;k=(k+np.pi)%(2*np.pi)-np.pi
   *_,H,M,MD,S,G,rank=symbol(k)
   B=null_space(np.vstack([G.conj().T,S[None,:]]))
   A=G.conj().T@MD@G
   nul=null_space(A,rcond=1e-10)
   if nul.shape[1]:
    sing+=1;cross=float(np.linalg.norm(nul.conj().T@G.conj().T@MD@B));maxcross=max(maxcross,cross)
    if cross>1e-8:
     inconsistent.append(dict(n=n,p=p,residual=cross));continue
   P=B.conj().T@(MD-MD@G@np.linalg.pinv(A,rcond=1e-10)@G.conj().T@MD)@B
   vals=np.linalg.eigvalsh(P);minval=min(minval,float(vals[0]))
   if vals[0]<-1e-9:negative.append(dict(n=n,p=p,eigenvalues=vals.tolist()))
   rows.append(dict(n=n,p=p,minimum_reduced_kinetic=float(vals[0])))
 return dict(cases=len(rows),singular_shift_cases=sing,inconsistent_count=len(inconsistent),negative_count=len(negative),min_reduced_kinetic=minval,max_singular_cross=maxcross,inconsistent_example=inconsistent[0],negative_example=sorted(negative,key=lambda x:(round(x['eigenvalues'][0],10),x['n'],x['p']))[0])
def main():
 res=dict(momentum_scan=finite_checks(),raw_shift_failures=raw_shift_failures())
 print(json.dumps(res,indent=2))
 Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':main()
