"""Actual unnormalized additive local marked-cell parent, fixed microscopic coefficient."""
import math,json,numpy as np
from scipy.linalg import eigh,svdvals
from scipy.sparse import diags,bmat
from processor import maxnorm
from clock import actual
def mode(sigma,N,L,mu=4):
 M=N*L;J=1/(N+L-1);t=math.pi/(2*J);s=np.arange(M+1)/M
 rho=sigma/7;lam=8*np.hypot(1-s,rho*s);theta=np.arctan2(rho*s,1-s);delta=np.diff(theta)
 k=J*np.sqrt(np.arange(1,M+1)*np.arange(M,0,-1));V=diags([k,k],[-1,1]);A=diags([k*np.cos(delta),k*np.cos(delta)],[-1,1]);B=diags([k*np.sin(delta),-k*np.sin(delta)],[-1,1])
 # no division by number of cells: same coefficient mu*8 per local mark.
 E=diags(mu*M*lam)
 H=bmat([[A,B.T,None],[B,A,E],[None,E,V]],format='csr')
 C=diags(1/(mu*M*lam))@B
 bound=2*maxnorm(C)+t*maxnorm(V@C-C@A)+t*maxnorm(A-V)
 e,W=eigh(H.toarray());v=W@(np.exp(-1j*t*e)*W[0]);target=np.zeros(len(v),complex);target[M]=(-1j)**M
 err=np.linalg.norm(v-target);assert err<bound+1e-8
 return float(abs(v[M])**2),float(err),float(bound),float(np.sum(abs(v[2*(M+1):])**2))
def main():
 T,*_=actual();sv=[]
 for s in sorted(svdvals(T)):
  if not sv or abs(s-sv[-1])>1e-8:sv.append(s)
 out=[]
 for N,L in [(4,4),(8,8),(16,16)]:
  a=[mode(s,N,L) for s in sv]
  r=dict(N=N,L=L,cells=N*L,local_cell_coefficient=4,worst_fidelity=min(x[0] for x in a),worst_coherent_error=max(x[1] for x in a),rigorous_bound=max(x[2] for x in a),max_final_bus=max(x[3] for x in a))
  print(r,flush=True);out.append(r)
 print(json.dumps(out,indent=2));open('fixed_cell.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
