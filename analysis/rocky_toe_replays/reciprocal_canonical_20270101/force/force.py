"""Cross-syndrome response in actual 27D protected exchange code and reciprocal oscillators."""
import json,math
from fractions import Fraction
from itertools import product
import numpy as np
import scipy.linalg as la
from scipy.sparse import diags,kron,eye,csr_matrix
from scipy.sparse.linalg import eigsh,expm_multiply
import h27base as h

def actual_spectrum():
 # Reconstruct actual pair operator from 8739 orbit-symmetric configurations.
 sqrtN=np.sqrt(np.array(h.N,dtype=float));M1=diags(sqrtN);M2=diags(1/sqrtN)
 rng=np.random.default_rng(2527);Y=rng.normal(size=(len(h.A),35))
 for D,Q in h.DQs:
  H=M1@Q@M2
  for k in range(5,0,-1):Y-=H@Y/(k*(k+2))
 U,s,_=la.svd(Y,full_matrices=False);assert s[26]>1e-3 and s[27]<1e-7
 U=U[:,:27];C=U.T@(M1@h.Ms[0]@M2@U)
 ev=la.eigvalsh(C);vals=np.rint(ev).astype(int)
 known=[-5,-2,0,1,2,4,5,7,7,8,9,10,12,13,15,15,17,19,20,22,23,25,28,33,35,44,55]
 assert list(vals)==known and np.max(abs(ev-vals))<1e-9
 return list(map(int,vals)),float(np.max(abs(ev-vals)))

# Individual transposition character ratio: contents of (6,5) / choose(11,2)
s=Fraction(4,11);var=1-s*s
pairs=list(product((-1,1),repeat=2))
def channel(lam,Delta=4.):
 c=Fraction(lam,55)
 probs=[(1+s*(a+b)+c*a*b)/4 for a,b in pairs]
 assert all(p>=0 for p in probs) and sum(probs)==1
 keep=[i for i,p in enumerate(probs) if p]
 v=np.sqrt([float(probs[i]) for i in keep])
 A=np.diag([pairs[i][0]-float(s) for i in keep]);B=np.diag([pairs[i][1]-float(s) for i in keep])
 P=np.outer(v,v);Q=np.eye(len(v))-P;H=Delta*Q
 G=np.array([[v@A@Q@A@v,v@A@Q@B@v],[v@B@Q@A@v,v@B@Q@B@v]])
 assert np.max(abs(G-np.array([[float(var),float(c-s*s)],[float(c-s*s),float(var)]])))<1e-12
 # Exact reduction checks: both uncentered errors are commuting involutions.
 Ag=A+float(s)*np.eye(len(v));Bg=B+float(s)*np.eye(len(v))
 assert np.linalg.norm(Ag@Ag-np.eye(len(v)))<1e-13 and np.linalg.norm(Bg@Bg-np.eye(len(v)))<1e-13
 return H,A,B,v,G,probs

def static(lam,Delta=4.,g=.6):
 H,A,B,v,G,p=channel(lam,Delta);dim=len(v)
 # Finite difference of actual ground branch Hessian and QGT via projectors.
 def energy(x,y):
  e,U=la.eigh(H+g*(x*A+y*B));return e[0],U[:,0]
 h=2e-4;E0,_=energy(0,0)
 xx=(energy(h,0)[0]+energy(-h,0)[0]-2*E0)/h**2
 yy=(energy(0,h)[0]+energy(0,-h)[0]-2*E0)/h**2
 xy=(energy(h,h)[0]+energy(-h,-h)[0]-energy(h,-h)[0]-energy(-h,h)[0])/(4*h*h)
 pred=-2*g*g*G/Delta
 err=float(np.max(abs(np.array([[xx,xy],[xy,yy]])-pred)));assert err<1e-6
 # Align phases of perturbed ground states before central derivatives.
 def aligned(x,y):
  u=energy(x,y)[1];return u*np.sign(v@u)
 Q=np.eye(dim)-np.outer(v,v)
 D=np.array([(aligned(h,0)-aligned(-h,0))/(2*h),(aligned(0,h)-aligned(0,-h))/(2*h)]).T
 qgt=D.T@Q@D;qe=float(np.max(abs(qgt-g*g*G/Delta**2)));assert qe<1e-7
 # One physical differential displacement x, y=-x. λ=55 is exactly dark.
 e,psi=energy(.7,-.7)
 force=-g*float(psi@(A-B)@psi)
 c=Fraction(lam,55)
 z=dict(lam=lam,joint_probabilities=[str(q) for q in p],syndrome_dimension=dim,
  cross_syndrome=str(c-s*s),normalized_cross_overlap=str((c-s*s)/var),
  mixed_force_hessian=float(pred[0,1]),differential_hessian=float(-4*g*g*(1-float(c))/Delta),
  fd_hessian_residual=err,qgt_residual=qe,energy_at_differential_x_point7=float(e),force_at_differential_x_point7=force)
 if lam==55:assert abs(e)<1e-12 and abs(force)<1e-12 and np.linalg.norm((A-B)@v)<1e-12
 return z

def osc(n=16):
 a=diags(np.sqrt(np.arange(1,n)),1,shape=(n,n),format='csr')
 x=(a+a.T)/math.sqrt(2);h0=diags(np.arange(n)+.5,format='csr')
 return x,h0

def twoosc(lam,n=12,Delta=4.,g=.4):
 H,A,B,v,G,p=channel(lam,Delta);d=len(v);x,h0=osc(n);I=eye(n,format='csr');Id=eye(d,format='csr')
 X=kron(x,I);Y=kron(I,x);K=kron(h0,I)+kron(I,h0);XY=kron(x,x)
 HH=kron(csr_matrix(H),eye(n*n))+kron(Id,K)+g*kron(csr_matrix(A),X)+g*kron(csr_matrix(B),Y)
 ev,U=eigsh(HH,k=2,which='SA',v0=np.linspace(1,2,HH.shape[0]));i=np.argsort(ev);ev=ev[i];psi=U[:,i[0]]
 ex=float(psi@kron(Id,X)@psi);ey=float(psi@kron(Id,Y)@psi)
 cov=float(psi@kron(Id,XY)@psi)-ex*ey
 # reduced shared geometry state, mixed after tracing unobserved syndrome
 q=psi.reshape(d,n*n);rho=q.T@q
 PT=rho.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
 neg=float(-np.sum(np.minimum(la.eigvalsh(PT),0)))
 edge=float(np.sum(abs(q.reshape(d,n,n)[:,-1,:])**2)+np.sum(abs(q.reshape(d,n,n)[:,:,-1])**2))
 # Quadratic Born-Oppenheimer covariance after integrating out virtual syndrome.
 stiff=np.eye(2)-2*g*g*G/Delta
 k,u=la.eigh(stiff);pred=u@np.diag(1/(2*np.sqrt(k)))@u.T
 return dict(lam=lam,oscillator_truncation=n,ground_energy=float(ev[0]),gap=float(ev[1]-ev[0]),actual_xy_covariance=cov,quadratic_predicted_covariance=float(pred[0,1]),geometry_negativity=neg,cutoff_edge_probability=edge,
  mean_xy=[ex,ey])
def diffosc(lam,n=40,Delta=4.,g=.8,times=(.5,1.,2.,4.)):
 H,A,B,v,G,p=channel(lam,Delta);d=len(v);x,h0=osc(n);Id=eye(d,format='csr')
 HH=kron(csr_matrix(H),eye(n))+kron(Id,h0)+g*kron(csr_matrix(A-B),x)
 init=np.zeros((d,n));init[:,0]=v;init=init.ravel().astype(complex)
 outs=[]
 for t in times:
  z=expm_multiply(-1j*t*HH,init);q=z.reshape(d,n);rho=q.T@q.conj()
  # trace distance to the decoupled λ=55 vacuum. This is a record distinguishability.
  diff=rho.copy();diff[0,0]-=1
  tv=float(np.sum(abs(la.eigvalsh(diff)))/2)
  leak=float(1-np.linalg.norm(v@q)**2)
  edge=float(np.sum(abs(q[:,-1])**2))
  xv=float(np.trace(rho@(x@x).toarray()).real)
  outs.append(dict(time=t,oscillator_distance_from_vacuum=tv,syndrome_nonzero_probability=leak,oscillator_x_squared=xv,cutoff_edge_probability=edge))
 return dict(lam=lam,n=n,g=g,records=outs)

def energy_transparency_counter():
 # Exact correctable logical⊗syndrome architecture with different gaps.
 # E = I_logical tensor X_s, KL gram I, but parent is not syndrome-energy transparent.
 out=[]
 for D in [1.,2.,4.]:
  f=.5
  H=np.array([[0.,f],[f,D]])
  e,v=la.eigh(H);force=-float(v[:,0]@np.array([[0,1],[1,0]])@v[:,0])
  expected=(D-math.sqrt(D*D+4*f*f))/2;assert abs(e[0]-expected)<1e-12
  out.append(dict(gap=D,static_ground_energy=float(e[0]),force=force,weak_susceptibility=-2/D,syndrome_spectral_gram_at_gap=1))
 return out

def main():
 vals,sres=actual_spectrum()
 stat=[static(v) for v in sorted(set(vals))]
 # actual 27 channels covered by their 25 distinct Casimir eigenvalues.
 two=[twoosc(v) for v in [-5,0,5,7,8,15,28,44,55]]
 two_deep=[twoosc(v,16) for v in [-5,7,8,55]]
 diff=[diffosc(v) for v in [-5,7,28,55]]
 # verify cutoff convergence for strong contrast
 deeper=diffosc(-5,n=56)
 assert max(abs(a['oscillator_distance_from_vacuum']-b['oscillator_distance_from_vacuum']) for a,b in zip(diff[0]['records'],deeper['records']))<1e-7
 out=dict(actual_C_pair_eigenvalues=vals,actual_spectrum_numeric_residual=sres,individual_mean=str(s),individual_variance=str(var),
  exact_cross_sign_threshold=str(55*s*s),all_static_response=stat,
  reciprocal_two_oscillators=two,cutoff_two_oscillators=two_deep,
  reciprocal_differential_quench=diff,cutoff_differential_quench=deeper,
  energy_transparency_counterexample=energy_transparency_counter())
 print(json.dumps(out,indent=2));open('force.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
