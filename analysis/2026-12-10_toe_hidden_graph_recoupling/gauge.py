import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np, scipy.linalg as la, scipy.sparse as sp, itertools as it,json
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
g=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)];g5=g[0]@g[1]@g[2]@g[3];B=np.array([[1,1,0],[1,0,1],[0,1,1]]);e=np.eye(3,dtype=int)
def run(L,q,theta=0,db=False):
 c=np.array(list(it.product(range(L),repeat=4)));N=len(c);nc=2 if db else 1;n=N*nc;U=[]
 for mu in range(4):
  a=np.ones(N,complex)
  for i,j in [(0,1),(2,3)]:
   if mu==i:a*=np.exp(-2j*np.pi*q*c[:,j]/L**2)
   if mu==j:a*=np.exp(2j*np.pi*q*c[:,i]/L*(c[:,j]==L-1))
  d=c.copy();d[:,mu]=(d[:,mu]+1)%L;u=sp.csr_matrix((a,(np.arange(N),np.ravel_multi_index(d.T,(L,)*4))),shape=(N,N))
  if db:u=sp.kron(u,np.cos(theta)*I+1j*np.sin(theta)*[X,Y,Z,X][mu],format='csr')
  U.append(u)
 def hop(v):
  steps=[(i,1 if k>0 else -1) for i,k in enumerate(v) for _ in range(abs(k))];P=sp.csr_matrix((n,n),dtype=complex);seqs=sorted(set(it.permutations(steps)))
  for seq in seqs:
   p=sp.eye(n,dtype=complex,format='csr')
   for i,s in seq:p=p@(U[i] if s>0 else U[i].getH())
   P+=p/len(seqs)
  return P
 W=2*sp.eye(n,format='csr');t=U[0];W-=.5*(t+t.getH());D=sp.kron((t-t.getH())/2,g[0])
 for i in range(3):
  for j in range(i+1,3):
   for s in [1,-1]:
    h=hop([0,*np.linalg.solve(B,e[i]+s*e[j]).round().astype(int)]);W-=(h+h.getH())/6;D+=sp.kron((h-h.getH())/9,g[i+1]+s*g[j+1])
  h=hop([0,*np.linalg.solve(B,2*e[i]).round().astype(int)]);D+=sp.kron((h-h.getH())/36,g[i+1])
 H=sp.kron(sp.eye(n),g5)@(D+sp.kron(W,np.eye(4)));err=sp.linalg.norm(H-H.getH());assert err<1e-10
 v=la.eigvalsh(H.toarray(),driver='evd',check_finite=False);p=max(la.norm((U[i]@U[j]@U[i].getH()@U[j].getH())[:nc,:nc].toarray()-np.eye(nc),2) for i in range(4) for j in range(i+1,4))
 return dict(L=L,q=q,theta=theta,db=db,index=int((sum(v<0)-sum(v>0))//2),gap=float(min(abs(v))),plaquette=float(p),matrix=4*n,hermiticity=float(err))
if __name__=='__main__':
 from pathlib import Path
 cases=[(3,1),(3,-1),(4,-2),(4,4),(5,4),(3,1,0,True),(3,1,.1,True),(3,1,.25,True),(3,-1,.25,True),(3,0,.25,True),(3,1,.5,True)]
 frozen=json.loads(Path(__file__).with_name('gauge_results.json').read_text())
 for c,b in zip(cases,frozen):
  a=run(*c);assert a['index']==b['index'] and abs(a['gap']-b['gap'])<1e-9 and abs(a['plaquette']-b['plaquette'])<1e-9,(a,b)
  print(json.dumps(a),flush=True)
