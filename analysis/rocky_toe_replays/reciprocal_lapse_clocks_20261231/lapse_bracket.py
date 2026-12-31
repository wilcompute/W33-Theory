"""Finite lattice normal-normal Dirac bracket and phase-order witness."""
import json
import numpy as np
from scipy.linalg import expm
from scipy.sparse import diags, eye, kron, csr_matrix
from scipy.sparse.linalg import expm_multiply
sx=np.array([[0,1],[1,0]],complex); sz=np.diag([1,-1]); I=np.eye(2)
def build(n,m=0.7,r=0):
 a=2*np.pi/n; x=np.arange(n)*a
 S=csr_matrix((np.ones(n),(np.arange(n),(np.arange(n)+1)%n)),shape=(n,n))
 p=(S-S.T)/(-0+2j*a); W=(2*eye(n)-S-S.T)*min(r,1)/(2*a)
 if r==2: W=(W@W)*a
 H=kron(p,sz)+kron(m*eye(n)+W,sx)
 N=1+.35*np.cos(x)+.2*np.sin(2*x); M=1+.25*np.sin(x)-.17*np.cos(2*x)
 Np=-.35*np.sin(x)+.4*np.cos(2*x); Mp=.25*np.cos(x)+.34*np.sin(2*x)
 def smear(f): 
  d=kron(diags(f),I)
  return (d@H+H@d)/2
 A,B=smear(N),smear(M)
 C=1j*(A@B-B@A)
 b=N*Mp-M*Np
 bprime=N*(-.25*np.sin(x)+.68*np.cos(2*x))-M*(-.35*np.cos(x)-.8*np.sin(2*x))
 psi=np.kron(np.exp(2j*x)/np.sqrt(n),np.array([np.sqrt(.6),1j*np.sqrt(.4)]))
 target=np.kron((2*b-.5j*bprime)*np.exp(2j*x)/np.sqrt(n),np.array([np.sqrt(.6),1j*np.sqrt(.4)]))
 D=(N+np.roll(N,-1))*(np.roll(M,-1)+np.roll(M,-2))-(M+np.roll(M,-1))*(np.roll(N,-1)+np.roll(N,-2))
 T=csr_matrix((-1j*D/(16*a*a),(np.arange(n),(np.arange(n)+2)%n)),shape=(n,n))
 exact=kron(T+T.conj().T,I)
 residual=float(np.linalg.norm((C-exact).toarray())) if r==0 else None
 if r==0: assert residual<1e-9
 err=float(np.linalg.norm(C@psi-target))
 vals=np.sin(x)/a
 # Norm difference between the two orderings; leading i[H_N,H_M] magnitude.
 order=[]
 if n==48:
  for t in [.04,.02,.01,.005,.0025]:
   ab=expm_multiply(-1j*t*A,expm_multiply(-1j*t*B,psi))
   ba=expm_multiply(-1j*t*B,expm_multiply(-1j*t*A,psi))
   # ab-ba = -t²[A,B] psi = i t² C psi
   re=float(np.linalg.norm((ab-ba)/(1j*t*t)-C@psi))
   order.append(dict(t=t,normalized_order_residual=re,fringe_dark_probability=float(np.linalg.norm(ab-ba)**2/4)))
 return dict(n=n,spacing=a,m=m,wilson=r,exact_lattice_identity_residual=residual,smooth_state_bracket_error=err,bracket_norm=float(np.linalg.norm(C@psi)),order=order)
rows=[build(n,m,r) for n in [48,96,192,384] for m in [.7,2.] for r in [0.,1.,2.]]
for r in [0.,1.,2.]:
 z=[a['smooth_state_bracket_error'] for a in rows if a['wilson']==r and a['m']==.7]
 assert z[-1]<z[0]/4
# Exact finite-cycle no-go to close every pair by a one-hop shift:
# delta at x and x+2 gives a nonzero two-hop commutator (for n>=5), but disjoint one-hop shift has no entry.
def localized(n):
 a=1.; S=np.roll(np.eye(n),-1,axis=1); p=(S-S.T)/(2j*a)
 x=np.zeros(n); y=x.copy(); x[0]=1;y[2]=1
 A=(np.diag(x)@p+p@np.diag(x))/2
 B=(np.diag(y)@p+p@np.diag(y))/2
 C=1j*(A@B-B@A)
 return dict(n=n,two_hop_magnitude=float(abs(C[0,2])),one_hop_weight=float(sum(abs(C[i,(i+1)%n]) for i in range(n))))
local=[localized(n) for n in [7,8,17,32]]
assert all(abs(z['two_hop_magnitude']-1/16)<1e-12 and z['one_hop_weight']==0 for z in local)
# All-momentum masses and leading error scaling, exact zeros by nonnegative Wilson term.
disp=[]
for n in [48,96,192,384]:
 a=2*np.pi/n; k=2*np.pi*np.arange(n)/n
 for r in [0,1,2]:
  w=(1-np.cos(k))**r/a if r else np.zeros(n)
  E=np.hypot(np.sin(k)/a,w)
  disp.append(dict(n=n,regulator=r,zero_nodes=int(sum(E<1e-10)),edge_gap=float(E[n//2])))
  assert sum(E<1e-10)==(2 if r==0 else 1)
print(json.dumps(dict(rows=rows,localized=local,dispersion=disp),indent=2))
