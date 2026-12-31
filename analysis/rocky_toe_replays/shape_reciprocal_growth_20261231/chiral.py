"""Momentum-selective auxiliary self-energy: exact dark corner nodes and thermodynamic charge obstruction."""
import itertools as it,json
import numpy as np
from math import gamma,pi
from scipy.special import expit
from scipy.integrate import quad
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);sig=[sx,sy,sz]
def parts(k,L,p,Delta):
 k=np.array(k);sv=np.sin(k);s=np.linalg.norm(sv);M=float(np.sum(1-np.cos(k)));D=sum((a*b for a,b in zip(sv,sig)),np.zeros((2,2),complex))
 W=M*np.eye(L)-np.diag(np.ones(L-1),-1)
 v=float(Delta*np.prod((1+np.cos(k))/2)**p)
 C=np.vstack([W, v*np.eye(L)[-1]])
 # reordered A+aux then B
 H=np.block([[np.kron(np.eye(L+1),D),np.kron(C,np.eye(2))],[np.kron(C.T,np.eye(2)),-np.kron(np.eye(L),D)]])
 return M,s,D,W,v,C,H
def exact_weight(M,v,L):
 if M==0:return 1.
 a=v*v*sum(M**(-2*j) for j in range(1,L+1))
 return a/(1+a)
def residue(k,L,p,Delta):
 M,s,D,W,v,C,H=parts(k,L,p,Delta)
 U,S,V=np.linalg.svd(C,full_matrices=True);a=U[:,-1]
 assert np.linalg.norm(C.T@a)<1e-11 and min(S)>1e-7
 Z=np.vstack([np.kron(a[:,None],np.eye(2)),np.zeros((2*L,2))])
 assert np.linalg.norm(H@Z-Z@D)<1e-10
 # original-slab projection includes A and B but not aux
 w=float(np.sum(abs(a[:-1])**2));pred=exact_weight(M,v,L)
 assert abs(w-pred)<1e-10
 ens=np.linalg.eigvalsh(H);ref=np.sort([-s,s]+[e for q in S for e in [-np.sqrt(q*q+s*s)]*2+[np.sqrt(q*q+s*s)]*2])
 assert np.max(abs(ens-ref))<1e-10
 return w,pred,min(S),s,Z,H
# Exact rectangular block rank and all corner node residues.
cases=[];rng=np.random.default_rng(41)
for L in [1,2,4,8,12]:
 for p in [1,2,3]:
  for Delta in [.3,1.,4.]:
   for bits in it.product([0,1],repeat=3):
    k=np.pi*np.array(bits);w,pred,mg,s,Z,H=residue(k,L,p,Delta);r=sum(bits)
    assert abs(w-(1. if r==0 else 0.))<1e-12
    e=np.linalg.eigvalsh(H);assert sum(abs(e)<1e-9)==2
    # Full conserved charge density restricts to identity on each normalized spin mode.
    assert np.linalg.norm(Z.T.conj()@Z-np.eye(2))<1e-12
    cases.append(dict(L=L,p=p,Delta=Delta,corner=list(bits),full_zero_multiplicity=2,original_pole_residue=w,massive_singular_min=mg,chirality=(-1)**r))
# Generic momenta and group velocity independently: exact branch E=|sin k|, even for tiny w.
generic=[]
for L in [1,4,8]:
 for p in [1,2,3]:
  for j in range(16):
   k=rng.uniform(-np.pi,np.pi,size=3);w,pred,mg,s,Z,H=residue(k,L,p,1.)
   D=sum((a*b for a,b in zip(np.sin(k),sig)),np.zeros((2,2),complex))
   e,u=np.linalg.eigh(D);vec=Z@u[:,1]
   vr=[]
   for a in range(3):
    d=np.zeros(3);d[a]=1e-5;hp=parts(k+d,L,p,1.)[-1];hm=parts(k-d,L,p,1.)[-1]
    cur=float(np.real(vec.conj()@((hp-hm)/(2e-5))@vec));expected=float(np.sin(k[a])*np.cos(k[a])/s);assert abs(cur-expected)<1e-8
    vr.append(abs(cur-expected))
   generic.append(dict(L=L,p=p,expected_weight=pred,actual_weight=w,max_current_residual=max(vr)))
# Asymptotic on generic radial direction avoiding form factor nodal planes.
scaling=[];direction=np.array([.3,.4,np.sqrt(.75)])
for L in [1,4,8]:
 for p in [1,2,3]:
  for r in [1,2,3]:
   corner=np.array([pi]*r+[0.]*(3-r));K=sum((2*r)**(-2*j) for j in range(1,L+1));C=K*16**(-p*r)*np.prod(direction[:r]**(4*p))
   vals=[]
   for eps in [.1,.05,.025,.0125]:
    M,s,D,W,v,Cmat,H=parts(corner+eps*direction,L,p,1.);w=exact_weight(M,v,L)
    vals.append(dict(eps=eps,weight=w,ratio=w/(C*eps**(4*p*r))))
   assert abs(vals[-1]['ratio']-1)<.002
   scaling.append(dict(L=L,p=p,corner_order=r,power=4*p*r,controls=vals))
# Exact ball integral coefficient for integrated elementary spectral weight.
ball=[]
for p in [1,2,3]:
 for r in [1,2,3]:
  alpha=[4*p]*r+[0.]*(3-r);B=np.prod([gamma((x+1)/2) for x in alpha])/gamma(1+sum((x+1)/2 for x in alpha))
  K=sum((2*r)**(-2*j) for j in range(1,9))
  # numerical quadrature over sphere via independent Monte Carlo importance-free uniform balls
  v=rng.normal(size=(200000,3));v/=np.linalg.norm(v,axis=1)[:,None];v*=rng.random(len(v))[:,None]**(1/3)
  estimate=4*pi/3*np.mean(np.prod(abs(v[:,:r])**(4*p),axis=1));rel=abs(estimate-B)/B
  assert rel<.15
  ball.append(dict(p=p,corner_order=r,power=3+4*p*r,ball_integral=float(B),monte_carlo_estimate=float(estimate),relative_error=float(rel),spectral_coefficient_L8=float(K*16**(-p*r)*B/(2*pi)**3)))
# Exact determinant ratio and explicit uniform-in-L massive-band gap.
detchecks=[];uniform=[]
for L in [1,2,4,8,12]:
 for p in [1,2,3]:
  for Delta in [.3,1.,4.]:
   s0=.2;c0=np.sqrt(1-s0*s0);v0=Delta*((1+c0)/2)**(3*p);m0=3*(1-c0)
   g0=min(s0,c0,min(1.,v0)-m0);assert g0>0
   minactual=100
   for k in [np.pi*np.array(b) for b in it.product([0,1],repeat=3)]+[rng.uniform(-np.pi,np.pi,size=3) for _ in range(12)]:
    M,s,D,W,v,C,H=parts(k,L,p,Delta)
    S=np.linalg.svd(C,compute_uv=False);minactual=min(minactual,float(np.sqrt(s*s+min(S)**2)))
    assert minactual>=g0-1e-10
    zz=.3+.7j
    # reordered A+aux then B; eliminate aux pair at indices 2L,2L+1
    aidx=np.array([2*L,2*L+1]);eidx=np.delete(np.arange(4*L+2),aidx);mat=zz*np.eye(4*L+2)-H
    eff=mat[np.ix_(eidx,eidx)]-mat[np.ix_(eidx,aidx)]@np.linalg.solve(mat[np.ix_(aidx,aidx)],mat[np.ix_(aidx,eidx)])
    ldet=np.linalg.slogdet(eff);mv=np.array([(zz*zz-s*s-x*x)**2 for x in S]);pn=np.prod(mv/abs(mv));ln=np.sum(np.log(abs(mv)))
    err=max(abs(ldet[0]-pn),abs(ldet[1]-ln));assert err<1e-9
    detchecks.append(float(err))
   uniform.append(dict(L=L,p=p,Delta=Delta,uniform_massive_gap_lower=g0,min_sampled_massive_gap=minactual))
# Thermodynamic low-T conserved-charge response of the exact unpaired band only.
# Brillouin torus integral factorizes into 8 equivalent low-energy corners; midpoint cube quadrature.
sus=[];n=120;x=(np.arange(n)+.5)*2*pi/n-pi;s2=np.sin(x)**2
s=np.sqrt(s2[:,None,None]+s2[None,:,None]+s2[None,None,:])
for T in [.2,.1,.05,.03]:
 f=expit(-s/T);chi=2*np.mean(f*(1-f))/T
 sus.append(dict(T=T,chi_per_q_squared=float(chi),chi_over_T_squared=float(chi/T**2),eight_cones_target=8/6))
# Numerical continuum integral; 8 cones, each contributes q² T²/6.
I=quad(lambda x:x*x*expit(-x)*(1-expit(-x)),0,80)[0];assert abs(I-pi*pi/6)<1e-11
assert abs(sus[-1]['chi_over_T_squared']-8/6)<.05
print(json.dumps(dict(corner_cases=len(cases),corners=cases,generic_current_cases=len(generic),generic=generic,scaling=scaling,integrated_spectral=ball,charge_susceptibility=sus,continuum_integral=I,determinant_checks=len(detchecks),determinant_max_residual=max(detchecks),uniform_massive_gap_examples=uniform,scope="local quadratic dispersive-auxiliary self-energy comparator, not actual isolated interacting mirror self-energy"),indent=2))
