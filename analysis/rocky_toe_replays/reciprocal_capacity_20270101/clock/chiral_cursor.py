"""First-degree autonomous polar cursor, with isolated dark midgap rather than dark ground."""
import json,math
import numpy as np
from scipy.linalg import eigh
from clock import actual,clock_params,ELL
def mode(sigma,L,M):
 a,b,links,t=clock_params(L)
 H=np.zeros((3*(L+1),)*2)
 for x in range(L+1):
  H[3*x,3*x+2]=H[3*x+2,3*x]=M*a[x]*sigma
  H[3*x+1,3*x+2]=H[3*x+2,3*x+1]=-M*b[x]
 for x,j in enumerate(links):
  H[3*x:3*x+3,3*x+3:3*x+6]=j*np.eye(3);H[3*x+3:3*x+6,3*x:3*x+3]=j*np.eye(3)
 vals,V=eigh(H)
 # There are L+1 central eigenvalues; all other bands remain outside [-M+1,M-1].
 cen=np.sum(abs(vals)<=1+1e-8);assert cen==L+1
 assert all(abs(z)>=M-1-1e-8 for z in vals if abs(z)>1+1e-8)
 z=V@(np.exp(-1j*t*vals)*V[0]);target=np.zeros_like(z);target[-2]=(-1j)**L
 return float(abs(z[-2])**2),float(np.linalg.norm(z-target)),float(np.linalg.norm(z[2::3])**2)
def main():
 T,*_=actual();S=np.linalg.svd(T,compute_uv=False);sv=[]
 for s in sorted(S):
  if not sv or abs(s-sv[-1])>1e-8:sv.append(s)
 out=[]
 for L,M in [(8,25),(16,25),(32,100),(64,200),(128,400),(16,4),(32,4),(64,4),(128,4)]:
  v=[mode(s,L,M) for s in sv];t=clock_params(L)[3]
  r=dict(L=L,penalty=M,time=t,worst_endpoint_fidelity=min(a for a,b,c in v),max_coherent_norm_error=max(b for a,b,c in v),max_bus_occupation=max(c for a,b,c in v),
   rigorous_norm_bound=t*(1-math.cos(ELL/L))+2*math.sqrt(2)*math.sin(ELL/L)*(1+t*math.sin(ELL/L))/(M-2))
  print(r,flush=True);out.append(r)
 print(json.dumps(out,indent=2));open('chiral_cursor.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
