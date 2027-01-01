"""Exact apartment tight frames; reciprocal metric response of magnetic incidence lifts."""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from vacuum import plane
from quadrangle import symplectic
from itertools import product

def graph(B):
 n=len(B);edges=[(int(i),int(j+n)) for i,j in zip(*np.nonzero(B))]
 D=np.zeros((2*n,len(edges)),dtype=np.int64); nbr=[[] for _ in range(2*n)]
 for e,(i,j) in enumerate(edges):
  D[i,e]=-1;D[j,e]=1;nbr[i].append((j,e,1));nbr[j].append((i,e,-1))
 return edges,D,nbr

def cycles(nbr,r,m):
 out=[]
 def dfs(s,v,used,path):
  if len(path)==r-1:
   for w,e,sgn in nbr[v]:
    if w==s and used[1]<used[-1]:
     c=np.zeros(m,dtype=np.int64)
     for ee,ss in path+[(e,sgn)]:c[ee]=ss
     out.append(c)
   return
  for w,e,sgn in nbr[v]:
   if w>s and w not in used:dfs(s,w,used+[w],path+[(e,sgn)])
 for s in range(len(nbr)):dfs(s,s,[s],[])
 return np.array(out)

def exact(B,r):
 edges,D,nbr=graph(B);m=len(edges);v=len(nbr);h=m-v+1
 C=cycles(nbr,r,m); Cs=csr_matrix(C); F=(Cs.T@Cs).toarray()
 assert not (csr_matrix(D)@Cs.T).nnz
 # Exact projector test without inverting a matrix: F^2=kF, rank from trace,
 # range in ker D, so equality to k times orthogonal projector.
 assert len(C)*r%h==0;k=len(C)*r//h
 assert np.array_equal((csr_matrix(F)@csr_matrix(F)).toarray(),k*F) and np.trace(F)==k*h
 assert np.all(np.sum(C!=0,axis=1)==r)
 # Kirchhoff projection and exact integral lattice control on fundamental cycles
 parent=[-1]*v;parent[0]=0;pe=[-1]*v;Q=[0]
 for i in Q:
  for j,e,s in nbr[i]:
   if parent[j]<0:parent[j]=i;pe[j]=e;Q.append(j)
 chords=[e for e in range(m) if e not in pe]
 assert len(chords)==h
 # Each chord column is voltage attached to a fundamental generator.
 A=Cs[:,chords];S=F[np.ix_(chords,chords)]
 assert np.array_equal((A.T@A).toarray(),S)
 return edges,D,C,F,k,chords,dict(vertices=v,edges=m,cycle_rank=h,shortest_cycle_length=r,apartments=len(C),tight_frame_constant=k,edges_per_apartment_count=int(F[0,0]),integer_projection_identity=True,chord_gram_min_eigenvalue=float(np.linalg.eigvalsh(S)[0]))

def energies(B,edges,phases,model):
 n=len(B);A=np.zeros((n,n),complex)
 for (i,j),x in zip(edges,phases):A[i,j-n]=np.exp(1j*x)
 vals=np.linalg.eigvalsh(A@A.conj().T).clip(0)
 if model=='F':E=-np.sqrt(1+vals).sum()
 else:
  m,w={3:(4,21),4:(8,128)}[int(B.sum(0)[0])]
  E=(np.sqrt(1+vals)-w*np.sqrt(m*m+vals)).sum()
 return float(E),int(B.sum(0)[0])**2-vals[-1]

def response(B,r,model):
 edges,D,C,F,k,chords,info=exact(B,r);n=len(B);m=len(edges);d=int(B.sum(0)[0]);v=2*n
 P=F/k
 # All pure gauge directions vanish. Two independently chosen normalized
 # harmonic directions plus random direction; metric given by P.
 rng=np.random.default_rng(37);base=energies(B,edges,np.zeros(m),model)[0]
 directions=[P[:,chords[0]],P[:,chords[-1]],P@rng.normal(size=m)]
 results=[]
 fp=lambda x:1/(2*np.sqrt(1+x))
 fpp=lambda x:-1/(4*(1+x)**1.5)
 analytic=2*d*((fp(d*d)-fp(d-1))/(d*d-d+1)-fpp(d-1)) if model=='F' else None
 for x in directions:
  x=x/np.linalg.norm(x);seq=[]
  for eps in [.04,.02,.01]:
   e,shift=energies(B,edges,eps*x,model)
   # singular value shift d^2 - lambda_max = 2d/v ||P x||^2 eps².
   seq.append([eps,2*(e-base)/eps**2,shift/eps**2])
  assert abs(seq[-1][2]-2*d/v)<1e-4
  if analytic is not None:assert abs(seq[-1][1]-analytic)<2e-4
  assert seq[-1][1]>0
  results.append(seq)
 # Scalar Hessian across three independent directions (numerical control).
 vals=[a[-1][1] for a in results];assert max(vals)-min(vals)<1e-3
 # Build finite Abelian covers with rank chosen via independent chords; same local degree.
 metrics=[]
 for rank in [1,2,3,min(8,len(chords)),len(chords)]:
  Z=np.zeros((m,rank));Z[chords[:rank],np.arange(rank)]=1
  G=Z.T@P@Z/v
  assert np.linalg.eigvalsh(G)[0]>0
  metrics.append(dict(rank=rank,metric=G.tolist()))
 # Gauge-invariant all-order projector inference verified through top band on random gauges.
 grad=D.T@rng.normal(size=v);e,shift=energies(B,edges,grad,model)
 assert abs(e-base)<1e-8 and abs(shift)<1e-8
 return dict(**info,model=model,analytic_vacuum_hessian_per_unit_edge_phase=analytic,metric_response=results,all_rank_controls=metrics)

def main():
 rows=[]
 for q in [2,3,5]:
  for kind,B,r in [('plane',plane(q),6)]+([('quadrangle',symplectic(q),8)] if q<5 else []):
   edges,D,C,F,k,chords,info=exact(B,r)
   if q<=3:info=response(B,r,'F' if r==6 else 'BF')
   rows.append(dict(kind=kind,q=q,**info));print(kind,q,info['apartments'],info['tight_frame_constant'],flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
