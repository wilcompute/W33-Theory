import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
import numpy as np, scipy.linalg as la, scipy.sparse as sp,itertools as it,json,sys
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
g=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)];g5=g[0]@g[1]@g[2]@g[3];B=np.array([[1,1,0],[1,0,1],[0,1,1]]);e=np.eye(3,dtype=int)
def run(L,T,m0=-2,mw=1):
 shape=(T,L,L,L);c=np.array(list(it.product(*[range(k) for k in shape])));N=len(c);n=2*N
 k=2*np.pi*c[:,1:]/L;v=np.column_stack([m0+np.cos(k).sum(axis=1),np.sin(k)]);v/=np.linalg.norm(v,axis=1)[:,None];G=v[:,0,None,None]*I+1j*(v[:,1,None,None]*X+v[:,2,None,None]*Y+v[:,3,None,None]*Z)
 links=[];blocks=[];dests=[]
 for mu in range(4):
  d=c.copy();d[:,mu]=(d[:,mu]+1)%shape[mu];j=np.ravel_multi_index(d.T,shape);dests.append(j)
  if mu==0:a=np.where((c[:,0]==T-1)[:,None,None],G,I)
  else:
   P=G@G[j].conj().transpose(0,2,1);ang=np.arccos(np.clip(P.trace(axis1=1,axis2=2).real/2,-1,1));f=c[:,0]/T;ss=np.sin(ang)
   if np.any((abs(ss)<1e-10)&(ang>1)):raise ValueError('antipodal link')
   a=np.cos(f*ang)[:,None,None]*I+np.divide(np.sin(f*ang),ss,out=f.copy(),where=abs(ss)>1e-12)[:,None,None]*(P-np.cos(ang)[:,None,None]*I)
   assert np.max(abs(a@a.conj().transpose(0,2,1)-I))<1e-9
  blocks.append(a);rows=(2*np.arange(N)[:,None,None]+np.arange(2)[None,:,None]+np.zeros((1,1,2),int)).ravel();cols=(2*j[:,None,None]+np.arange(2)[None,None,:]+np.zeros((1,2,1),int)).ravel();links.append(sp.csr_matrix((a.ravel(),(rows,cols)),shape=(n,n)))
 def hop(v):
  steps=[(i,1 if k>0 else -1) for i,k in enumerate(v) for _ in range(abs(k))];P=sp.csr_matrix((n,n),dtype=complex);seqs=sorted(set(it.permutations(steps)))
  for seq in seqs:
   p=sp.eye(n,dtype=complex,format='csr')
   for i,s in seq:p=p@(links[i] if s>0 else links[i].getH())
   P+=p/len(seqs)
  return P
 W=(3-mw)*sp.eye(n,format='csr');t=links[0];W-=.5*(t+t.getH());D=sp.kron((t-t.getH())/2,g[0])
 for i in range(3):
  for j in range(i+1,3):
   for s in [1,-1]:
    h=hop([0,*np.linalg.solve(B,e[i]+s*e[j]).round().astype(int)]);W-=(h+h.getH())/6;D+=sp.kron((h-h.getH())/9,g[i+1]+s*g[j+1])
  h=hop([0,*np.linalg.solve(B,2*e[i]).round().astype(int)]);D+=sp.kron((h-h.getH())/36,g[i+1])
 H=sp.kron(sp.eye(n),g5)@(D+sp.kron(W,np.eye(4)));err=sp.linalg.norm(H-H.getH());assert err<1e-10
 p=0
 for i in range(4):
  for j in range(i+1,4):
   a=blocks[i]@blocks[j][dests[i]]@blocks[i][dests[j]].conj().transpose(0,2,1)@blocks[j].conj().transpose(0,2,1);p=max(p,float(np.max(np.linalg.norm(a-I,ord=2,axis=(1,2)))))
 ev=la.eigvalsh(H.toarray(),driver='evd',check_finite=False);gap=float(min(abs(ev)));idx=int((sum(ev<0)-sum(ev>0))//2)
 return dict(L=L,T=T,m0=m0,mw=mw,matrix=4*n,index=idx,gap=gap,plaquette=p,hermiticity=float(err))
if __name__=='__main__':
 from pathlib import Path
 frozen=json.loads(Path(__file__).with_name('gauge_results.json').read_text())['winding']
 for b in frozen:
  a=run(b['L'],b['T'],b['m0'],b['mw'])
  assert a['index']==b['index'] and abs(a['gap']-b['gap'])<1e-9 and abs(a['plaquette']-b['plaquette'])<1e-9,(a,b)
  print(json.dumps(a),flush=True)
