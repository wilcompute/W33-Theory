"""Finite-order integer-defect Schrieffer-Wolff: directed four-corner control."""
import numpy as np
from scipy.linalg import expm,eigvalsh
import math,json
from pathlib import Path
ROOT=Path(__file__).parent

def comm(A,B):return A@B-B@A
def walls(x):return sum(((x>>j)&1)!=((x>>((j+1)%4))&1) for j in range(4))
def go():
 n=256;lam=.8
 E=np.array([walls(s>>4)+walls(s%16) for s in range(n)],float)
 H0=np.diag(E);V=np.zeros((n,n))
 # homogeneous degree-two control, CG corner amplitude 1, all pure/CG flag flips
 for s in range(n):
  for j in range(4):
   V[s^(1<<j),s]=-lam
   V[s^(1<<j)^(1<<(j+4)),s]=-1
 P=np.flatnonzero(E==0);Q=np.flatnonzero(E>0);assert len(P)==4
 R=1/E[Q];U=V[np.ix_(P,Q)];B=V[np.ix_(Q,Q)]
 d2=4*(lam**2/2+1/4)
 assert np.max(abs((U*R)@U.T-np.eye(4)*d2))<1e-12
 T=d2*(U*R**2)@U.T-(U*R)@B@np.diag(R)@B@(U.T*R[:,None])
 assert np.ptp(np.diag(T))<1e-12
 d4=-T[0,0]
 a=2.5*lam**4;b=2.5/8
 expected=np.zeros((4,4));ix={s:i for i,s in enumerate(P)}
 for i,s in enumerate(P):
  expected[ix[s^15],i]=-a
  expected[ix[s^255],i]=-b
 assert np.max(abs(T+np.eye(4)*d4-expected))<1e-12
 M=6
 H=[H0,V,np.eye(n)*d2,np.zeros((n,n)),np.eye(n)*d4,np.zeros((n,n)),np.zeros((n,n))]
 delta=E[:,None]-E[None,:];mask=delta!=0
 gens=[];errs=[]
 for k in range(1,M+1):
  S=np.divide(H[k],delta,out=np.zeros_like(H[k]),where=mask)
  assert np.max(abs(S+S.T))<1e-10
  gens.append(S)
  # H -> exp(ad h^k S) H, formal coefficient series
  old=H;new=[x.copy() for x in old]
  for j in range(M+1):
   X=old[j]
   for r in range(1,(M-j)//k+1):
    X=comm(S,X)/r
    new[j+r*k]+=X
  H=new
  errs.append(float(np.max(abs(H[k][mask]))))
 assert max(errs)<1e-9
 low=[H[j][np.ix_(P,P)] for j in range(M+1)]
 assert max(np.max(abs(low[j])) for j in [1,2,3,5])<1e-10
 assert np.max(abs(low[4]-expected))<1e-10
 check=[]
 for h in (.12,.08,.05,.03):
  full=H0+h*V+np.eye(n)*(h*h*d2+h**4*d4)
  for k,S in enumerate(gens,1):
   A=expm(h**k*S);full=A@full@A.T
  approx=sum(h**j*x for j,x in enumerate(H))
  check.append(dict(h=h,offblock_norm=float(np.linalg.norm(full*mask,2)),full_remainder_norm=float(np.linalg.norm(full-approx,2)),scaled_offblock=float(np.linalg.norm(full*mask,2)/h**7),low_error_scaled=float(np.max(abs(eigvalsh(full)[:4]/h**4-eigvalsh(expected))))))
 return dict(ambient_dimension=n,defect_ground_dimension=4,order=M,d2=d2,d4=d4,offdiagonal_coefficient_residuals=errs,leading_ground_error=float(np.max(abs(low[4]-expected))),leading_eigenvalues=eigvalsh(expected).tolist(),controls=check)
if __name__=='__main__':
 d=go();print(json.dumps(d,indent=2));(ROOT/'local_sw.json').write_text(json.dumps(d,indent=2)+'\n')
