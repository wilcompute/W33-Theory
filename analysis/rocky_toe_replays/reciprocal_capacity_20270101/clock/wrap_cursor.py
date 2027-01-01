"""Static two-leg corrected Weyl-shift cursor: projected dynamics of each coherent tagged branch."""
import math,json
import numpy as np
from scipy.linalg import eigh,svd,polar
from scipy.sparse import bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
from clock import actual,optimal_parameter,ab,ELL

def frame(T,a,b):
 U,s,Vh=svd(T)
 V=Vh.conj().T
 g=np.sqrt(b*b+(a*s)**2)
 A=(V*(b/g))@Vh;B=(U*(a*s/g))@Vh
 return A,B

def path_branch(T1,T2,L):
 # Fixed sector label selects a two-leg address path. At the shared rail B,
 # the second frame includes the exact first-leg polar transport.
 U1,_=polar(T1);U2,_=polar(T2)
 Z=np.zeros_like(T1);F=[]
 for x in range(L+1):
  a,b=ab(optimal_parameter(x,L));A,B=frame(T1,a,b)
  F.append(np.vstack((A,B,Z)))
 for x in range(1,L+1):
  a,b=ab(optimal_parameter(x,L));A,B=frame(T2,a,b)
  F.append(np.vstack((Z,A@U1,B@U1)))
 assert len(F)==2*L+1
 assert np.linalg.norm(F[0][:9]-np.eye(9))<1e-10 and np.linalg.norm(F[-1][-9:]-U2@U1)<1e-10
 assert max(np.linalg.norm(A.conj().T@A-np.eye(9)) for A in F)<1e-10
 Q=[b.conj().T@a for a,b in zip(F,F[1:])]
 gap=max(np.linalg.norm(q-q.conj().T) for q in Q);assert gap<1e-9
 minover=min(np.linalg.eigvalsh((q+q.conj().T)/2)[0] for q in Q)
 assert minover>=math.cos(ELL/L)-1e-10
 n=2*L+1;links=np.sqrt(np.arange(1,n)*np.arange(n-1,0,-1))/n
 blocks=[[None]*n for _ in range(n)]
 for x,q in enumerate(Q):
  blocks[x][x+1]=csr_matrix(links[x]*q.conj().T);blocks[x+1][x]=csr_matrix(links[x]*q)
 H=bmat(blocks,format='csr')
 y=np.zeros((9*n,9),complex);y[:9]=np.eye(9)
 time=math.pi*n/2
 z=expm_multiply(-1j*time*H,y)
 ph=(-1j)**(n-1)
 ideal=np.zeros_like(z);ideal[-9:]=ph*np.eye(9)
 err=np.linalg.norm(z-ideal,2)
 fid=np.linalg.svd(z[-9:],compute_uv=False)[-1]**2
 return U2@U1,dict(worst_endpoint_fidelity=float(fid),max_coherent_norm_error=float(err),min_dark_overlap=float(minover),overlap_hermitian_residual=float(gap),rigorous_projected_norm_bound=time*(1-math.cos(ELL/L)))
def main():
 T,U,R,P,X=actual();F=[]
 for q in P:
  e,v=eigh((q+q.conj().T)/2);F.append(v[:,-9:])
 out=[]
 for L in [8,16,32,64]:
  rows=[]
  for j in range(3):
   if j==1:
    # TWO inverse transfers on the wrap path: 1 -> 0 -> 2.
    T1=F[0].conj().T@T.conj().T@F[1]
    T2=F[2].conj().T@T.conj().T@F[0]
   else:
    # Forward transfer then an identity relay.
    T1=F[(j+1)%3].conj().T@T@F[j];T2=np.eye(9)
   W,r=path_branch(T1,T2,L)
   target=F[(j+1)%3].conj().T@X@F[j]
   r['branch']=j;r['exact_kato_X_sector_residual']=float(np.linalg.norm(W-target))
   assert r['exact_kato_X_sector_residual']<1e-10
   rows.append(r)
  z=dict(L_per_leg=L,total_cursor_links=2*L,branch_results=rows)
  print(z,flush=True);out.append(z)
 print(json.dumps(out,indent=2));open('wrap_cursor.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
