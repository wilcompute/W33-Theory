import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np, scipy.linalg as la, scipy.sparse as sp, itertools,json
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
gam=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)];g5=gam[0]@gam[1]@gam[2]@gam[3]
B=np.array([[1,1,0],[1,0,1],[0,1,1]])
basis=np.eye(3,dtype=int)
def run(L,flux,m=1):
 coords=np.array(list(itertools.product(range(L),repeat=4)));N=len(coords);ind=np.arange(N);links=[]
 for mu in range(4):
  a=np.ones(N,complex)
  for i,j,k in flux:
   if mu==i:a*=np.exp(-2j*np.pi*k*coords[:,j]/L**2)
   if mu==j:a*=np.exp(2j*np.pi*k*coords[:,i]/L*(coords[:,j]==L-1))
  dest=coords.copy();dest[:,mu]=(dest[:,mu]+1)%L
  links.append(sp.csr_matrix((a,(ind,np.ravel_multi_index(dest.T,(L,)*4))),shape=(N,N)))
 def hop(v):
  steps=[(i,1 if k>0 else -1) for i,k in enumerate(v) for _ in range(abs(k))];P=sp.csr_matrix((N,N),dtype=complex);perms=sorted(set(itertools.permutations(steps)))
  for seq in perms:
   p=sp.eye(N,dtype=complex,format='csr')
   for i,s in seq:p=p@(links[i] if s>0 else links[i].getH())
   P+=p/len(perms)
  return P
 W=sp.eye(N,format='csr')*(3-m);D=sp.csr_matrix((4*N,4*N),dtype=complex)
 t=links[0];W-=.5*(t+t.getH());D+=sp.kron((t-t.getH())/2,gam[0])
 for i in range(3):
  for j in range(i+1,3):
   for sign in [1,-1]:
    p=np.linalg.solve(B,basis[i]+sign*basis[j]).round().astype(int);h=hop([0,*p]);W-=(h+h.getH())/6;D+=sp.kron((h-h.getH())/9,gam[i+1]+sign*gam[j+1])
  p=np.linalg.solve(B,2*basis[i]).round().astype(int);h=hop([0,*p]);D+=sp.kron((h-h.getH())/36,gam[i+1])
 H=sp.kron(sp.eye(N),g5)@(D+sp.kron(W,np.eye(4)));err=sp.linalg.norm(H-H.getH());assert err<1e-10
 ev=la.eigvalsh(H.toarray(),driver='evd',check_finite=False);gap=float(np.min(np.abs(ev)));idx=int((np.sum(ev<0)-np.sum(ev>0))//2)
 plaq=[]
 for i in range(4):
  for j in range(i+1,4):plaq.append(float(np.max(np.abs((links[i]@links[j]@links[i].getH()@links[j].getH()).diagonal()-1))))
 return dict(L=L,sites=N,flux=flux,m=m,index=idx,gap=gap,hermiticity=float(err),plaquetteMax=max(plaq))
def cases():
 f=[(0,1,1),(2,3,1)];g=[(0,1,2),(2,3,2)]
 return [(3,[],1),(3,f,1),(3,[(0,1,1),(2,3,-1)],1),(3,[(0,1,1)],1),(4,f,1),(4,f,.5),(4,f,1.5),(4,g,1),(5,g,1),(4,f,0),(4,f,2),(4,f,2.5),(4,f,3),(4,f,5)]
if __name__=='__main__':
 from pathlib import Path
 frozen=json.loads(Path(__file__).with_name('flux_results.json').read_text())
 out=[run(*c) for c in cases()]
 for a,b in zip(out,frozen):
  assert a['index']==b['index'] and abs(a['gap']-b['gap'])<1e-9 and abs(a['plaquetteMax']-b['plaquetteMax'])<1e-9,(a,b)
 print(json.dumps(out,indent=2))
