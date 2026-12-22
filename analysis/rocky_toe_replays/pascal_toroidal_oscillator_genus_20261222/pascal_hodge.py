import numpy as np,itertools,json,sympy as s
from collections import defaultdict,Counter
T=[(0,1,2),(0,3,1),(0,2,3),(1,3,2)]
Cs=[tuple((i+t)%7 for t in (0,1,3)) for i in range(7)]+[tuple((i+t)%7 for t in (0,3,2)) for i in range(7)]
K12=[[0,1,3],[0,1,6],[0,2,7],[0,2,11],[0,3,10],[0,4,8],[0,4,10],[0,5,9],[0,5,11],[0,6,7],[0,8,9],[1,2,4],[1,2,5],[1,3,7],[1,4,11],[1,5,9],[1,6,8],[1,7,9],[1,8,10],[1,10,11],[2,3,6],[2,3,8],[2,4,7],[2,5,10],[2,6,10],[2,8,9],[2,9,11],[3,4,5],[3,4,9],[3,5,8],[3,6,11],[3,7,11],[3,9,10],[4,5,7],[4,6,9],[4,6,10],[4,8,11],[5,6,8],[5,6,11],[5,7,10],[6,7,9],[7,8,10],[7,8,11],[9,10,11]]
def orient(faces):
 faces=[tuple(sorted(f)) for f in faces];ed=defaultdict(list)
 for i,f in enumerate(faces):
  for a,b in zip(f,f[1:]+f[:1]):ed[tuple(sorted((a,b)))].append((i,1 if a<b else -1))
 assert all(len(v)==2 for v in ed.values());adj=defaultdict(list)
 for v in ed.values():
  (i,a),(j,b)=v;adj[i].append((j,-a*b));adj[j].append((i,-a*b))
 z={0:1};Q=[0]
 for i in Q:
  for j,t in adj[i]:
   val=t*z[i]
   if j in z:assert z[j]==val
   else:z[j]=val;Q.append(j)
 assert len(Q)==len(faces)
 return [f if z[i]==1 else (f[0],f[2],f[1]) for i,f in enumerate(faces)]
def hodge(faces):
 F=orient(faces);n=len(set(sum(map(list,F),[])));E=list(itertools.combinations(range(n),2));idx={e:j for j,e in enumerate(E)}
 B=np.zeros((n,len(E)),int);C=np.zeros((len(E),len(F)),int)
 for k,(a,b) in enumerate(E):B[a,k]=-1;B[b,k]=1
 for j,f in enumerate(F):
  for a,b in zip(f,f[1:]+f[:1]):C[idx[tuple(sorted((a,b)))],j]=1 if a<b else -1
 assert np.max(abs(B@C))==0
 L=B.T@B+C@C.T;Ld=C.T@C
 assert np.array_equal(B@B.T,n*np.eye(n,dtype=int)-np.ones((n,n),int))
 assert all(np.count_nonzero(C[i])==2 for i in range(len(E)))
 g=(2-n+len(E)-len(F))//2;tr=int(np.trace(L));tr2=int(np.trace(L@L));var=tr2//len(E)-(tr//len(E))**2
 assert tr==4*len(E) and tr2==2*len(E)*(n+4) and var*(var+2)==48*g
 v=np.linalg.eigvalsh(L);assert np.count_nonzero(abs(v)<1e-8)==2*g
 # Swapped primal/dual incidence exactly same edge Hodge operator after consistent dual orientation.
 dual=np.array(C.T@C);A=3*np.eye(len(F),dtype=int)-dual
 assert np.max(abs(A))<=1
 x=s.Symbol('lambda');poly=s.factor(s.Matrix(Ld.tolist()).charpoly(x).as_expr())
 return dict(n=n,E=len(E),F=len(F),g=g,energy_mean=4,variance=var,rotor_label=var+1,dual_polynomial=str(poly),harmonic=2*g,frequencies=np.sqrt(np.maximum(v,0)).tolist())
if __name__=="__main__":
 rows=[hodge(F) for F in (T,Cs,K12)]
 print(json.dumps(rows,indent=2))
