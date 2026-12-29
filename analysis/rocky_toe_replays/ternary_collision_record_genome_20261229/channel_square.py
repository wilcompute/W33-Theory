"""Native Wigner-induced coCP maps and explicit two-step EB construction."""
import numpy as np, json, itertools
from prior_magic_pair import group,wigner,pair,pt,pure
rng=np.random.default_rng(71829)
def dsdata(ds):
 g,ad,su,ha,ch=group(ds);n=len(g)
 D=np.zeros((n,n,n,n),complex)
 for a,b in itertools.product(range(n),repeat=2):
  D[a,b,ad[:,a],np.arange(n)]=ch[b,ha[a]]*ch[b]
 return g,ad,su,ha,ch,D
def phi(rho,data,A):
 g,ad,su,ha,ch,D=data;n=len(g);W=wigner(rho,ad,su,ha,ch)
 out=np.zeros_like(A,dtype=complex)
 for q,z in itertools.product(range(n),repeat=2):
  U=D[su[0,ad[q,q]],su[0,z]]
  out+=W[q,z]*(U@A@U.conj().T)
 return out
def choi(f,n):
 out=np.zeros((n*n,n*n),complex)
 for i,j in itertools.product(range(n),repeat=2):
  A=np.zeros((n,n),complex);A[i,j]=1
  out[i*n:(i+1)*n,j*n:(j+1)*n]=f(A)/n
 return out
def prep(tau,sig,data,A):
 n=len(A);D=data[-1];out=np.zeros_like(A,dtype=complex)
 for a,b in itertools.product(range(n),repeat=2):
  U=D[a,b];E=U@tau@U.conj().T/n;B=U@sig@U.conj().T
  out+=np.trace(E@A)*B
 return out
def pure_random(n):
 v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v);return pure(v)
def test_qutrit(ds):
 data=dsdata(ds);g,ad,su,ha,ch,D=data;n=len(g);P=np.eye(n)[su[0]];out=[]
 for i in range(10):
  r=pure_random(n) if i%2 else np.eye(n)/n*.28+.72*pure_random(n)
  s=pure_random(n)
  # Φρ = random Weyl using W; normalized Choi is exactly PT of surviving pair.
  J=choi(lambda A:phi(r,data,A),n);exact=pt(pair(r,ad,su),n);assert np.max(abs(J-exact))<1e-10
  # Schrödinger multipliers on symmetric Weyl basis.
  errs=[]
  for a,b in itertools.product(range(n),repeat=2):
   w=D[a,b];z=np.trace(r@D[su[0,a],ad[b,b]])
   errs.append(np.max(abs(phi(r,data,w)-z*w)))
  assert max(errs)<1e-10
  # For exponent-three labels, multiplier χρ(-v). For measure/prepare seed ρ and output PσP,
  # multiplier Tr(ρ D(v))? compute signs by direct superoperator check.
  # For each D(v), Tr(E_u D(v)) = ω^{-s(u,v)} Tr(ρ D(v))/n.
  # Fourier expansion of B_u = Σ_v Tr(σ D(v)†) ω^{s(u,v)} D(v)/n.
  # Hence multiplier χρ(v) χσ(-v). Choose tau=PρP, sig=σ to get χρ(-v) χσ(-v).
  T=P@r@P
  E=choi(lambda A:prep(T,s,data,A),n)
  C=choi(lambda A:phi(s,data,phi(r,data,A)),n)
  err=np.max(abs(E-C));assert err<1e-10
  out.append(dict(case=i,choiMin=float(np.linalg.eigvalsh(J).min()),coCPMin=float(np.linalg.eigvalsh(pt(J,n)).min()),compositionMin=float(np.linalg.eigvalsh(C).min()),compositionPTMin=float(np.linalg.eigvalsh(pt(C,n)).min()),measurePrepareResidual=float(err),multiplierResidual=float(max(errs))))
 return dict(group=ds,rows=out)
def composition_fast(r,s,data):
 g,ad,su,ha,ch,D=data;n=len(g)
 # coefficient distribution in labels (q,z) convolved, since the label map is additive.
 W=wigner(r,ad,su,ha,ch);V=wigner(s,ad,su,ha,ch);J=np.zeros((n*n,n*n),complex)
 for q,z in itertools.product(range(n),repeat=2):
  p=np.sum(W*V[np.ix_(su[q],su[z])])
  U=D[su[0,ad[q,q]],su[0,z]];b=U.T.ravel()/np.sqrt(n)
  J+=p*pure(b)
 return J
def counter():
 out=[]
 for ds in ([5],[7],[9],[3,9],[11]):
  data=dsdata(ds);n=len(data[0]);best=(0,None,None)
  for i in range(24):
   r=pure_random(n);s=r if i%2==0 else pure_random(n)
   J=composition_fast(r,s,data);v=np.linalg.eigvalsh(pt(J,n)).min()
   assert np.linalg.eigvalsh(J).min()>-1e-10
   if v<best[0]:best=(v,r,s)
   if v<-.001:break
  v,r,s=best
  out.append(dict(group=ds,trials=i+1,minPT=float(v),rho=(None if r is None else dict(real=r.real.tolist(),imag=r.imag.tolist())),sigma=(None if s is None else dict(real=s.real.tolist(),imag=s.imag.tolist()))))
 return out
def explicit_example():
 data=dsdata([3]);n=3;r=np.array([[53,22,20],[22,24,4+13j],[20,4-13j,23]])/100
 J=choi(lambda A:phi(r,data,A),n);E=choi(lambda A:phi(r,data,phi(r,data,A)),n)
 norm=lambda M:float(np.linalg.svd(M.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n),compute_uv=False).sum())
 return dict(singlePTMin=float(np.linalg.eigvalsh(pt(J,n)).min()),singleCCNR=norm(J),doubleCCNR=norm(E),doublePTMin=float(np.linalg.eigvalsh(pt(E,n)).min()))
if __name__=='__main__':
 print(json.dumps(dict(exponent3=[test_qutrit(d) for d in ([3],[3,3])],general=counter(),boundExample=explicit_example()),indent=2))
