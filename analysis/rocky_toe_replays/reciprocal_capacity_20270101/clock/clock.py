"""Native ternary polar transport via an autonomous cursor and positive dark constraints."""
import math,json
import numpy as np
import scipy.linalg as la
from scipy.sparse import diags
import h27base as h

def actual():
 sqrtN=np.sqrt(np.array(h.N,dtype=float));M1=diags(sqrtN);M2=diags(1/sqrtN)
 rng=np.random.default_rng(2527)
 Y=rng.normal(size=(len(h.A),35))
 for D,Q in h.DQs:
  H=M1@Q@M2
  for k in range(5,0,-1):Y-=H@Y/(k*(k+2))
 V,s,_=la.svd(Y,full_matrices=False);assert s[26]>1e-3 and s[27]<1e-7
 V=V[:,:27];Cs=[V.T@(M1@M@M2@V) for M in h.Ms];Sw=[V.T@V[ids] for ids in h.Ss]
 R=Sw[1]@Sw[2];Ri=R.T;I=np.eye(27)
 if np.linalg.norm(R@Cs[0]@Ri-Cs[1])>1e-8:R,Ri=Ri,R
 assert all(np.linalg.norm(R@Cs[j]@Ri-Cs[(j+1)%3])<1e-8 for j in range(3))
 w=np.exp(2j*np.pi/3);P=[(I+w**(-j)*R+w**(-2*j)*(R@R))/3 for j in range(3)]
 T=sum(w**(-j)*Cs[j] for j in range(3))
 U,_=la.polar(T)
 X=U@(I-P[1])+U.conj().T@U.conj().T@P[1]
 return T,U,R,P,X

def mod_obstruction(p):
 C,S=h.logical(p)
 w=next(pow(x,(p-1)//3,p) for x in range(2,p) if pow(x,(p-1)//3,p)!=1)
 T=sum(pow(w,-j,p)*C[j] for j in range(3))%p
 M=(h.matpow(T,3,p)-np.eye(27,dtype=np.int64))%p
 rk=len(h.pivotrows(M,p))
 assert rk==27
 # Linear cycle constraints on 3 copies of 27D data (raw T on each edge).
 Z=np.zeros((27,27),np.int64);I=np.eye(27,dtype=np.int64)
 D=np.block([[T,-I,Z],[Z,T,-I],[-I,Z,T]])%p
 assert len(h.pivotrows(D,p))==81
 return dict(prime=p,raw_cycle_T_cubed_minus_I_rank=rk,raw_cycle_constraint_rank=81)

# Guaranteed interval from prior exact Sturm bounds contains all singular values.
SLO=.93
SHI=50.
ELL=math.pi/2+math.log(SHI/SLO)/2

def optimal_parameter(x,L):
 """Equal increments of the envelope metric integral sup_sigma dtheta_sigma."""
 if x==0:return 0.
 if x==L:return math.inf
 z=ELL*x/L
 if z<=math.pi/4:return math.tan(z)/SHI
 mid=math.log(SHI/SLO)/2
 if z<=math.pi/4+mid:return math.exp(2*(z-math.pi/4))/SHI
 return math.tan(math.pi/4+z-(math.pi/4+mid))/SLO

def ab(r):
 # Scale D so each singular-mode positive parent has gap >=1.
 if math.isinf(r):return 1/SLO,0.
 b=1/math.hypot(1,SLO*r);return r*b,b

def clock_params(L):
 r=np.array([optimal_parameter(x,L) for x in range(L+1)])
 coeff=np.array([ab(x) for x in r]);a,b=coeff.T
 links=np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1))/(L+1)
 time=math.pi*(L+1)/2
 return a,b,links,time

def ray_test(sigma,L,M):
 a,b,links,t=clock_params(L)
 # Each 2D singular sector of D_x=[a_x T,-b_x I] decouples exactly.
 # dark vector is (b_x,a_x*sigma)/sqrt(b_x^2+a_x^2*sigma^2).
 v=np.stack((b,a*sigma),axis=1);gap=np.sum(v*v,axis=1)
 assert min(gap)>=1-1e-12
 v/=np.sqrt(gap[:,None])
 overlaps=np.sum(v[:-1]*v[1:],axis=1)
 angles=np.arctan2(v[:,1],v[:,0])
 assert np.max(np.diff(angles))<=ELL/L+1e-12
 E=np.diag(links*overlaps,1);E+=E.T
 vals,vec=la.eigh(E);z=vec@(np.exp(-1j*t*vals)*vec[0])
 phase=(-1j)**L
 err_eff=np.linalg.norm(z-phase*np.eye(L+1)[-1])
 fid_eff=abs(z[-1])**2
 if M is None:return float(fid_eff),float(err_eff),None,None
 # Full time-independent 2(L+1)-dimensional cursor+rail Hamiltonian.
 # onsite bright state orthogonal to dark is (a_x*sigma,-b_x).
 B=np.stack((a*sigma,-b),axis=1)
 H=np.zeros((2*(L+1),)*2)
 for x in range(L+1):H[2*x:2*x+2,2*x:2*x+2]=M*np.outer(B[x],B[x])
 for x,j in enumerate(links):
  H[2*x:2*x+2,2*x+2:2*x+4]=j*np.eye(2);H[2*x+2:2*x+4,2*x:2*x+2]=j*np.eye(2)
 vals,vec=la.eigh(H);f=vec@(np.exp(-1j*t*vals)*vec[0])
 target=phase*np.eye(len(H))[-1];err=np.linalg.norm(f-target);fid=abs(f[-1])**2
 return float(fid_eff),float(err_eff),float(fid),float(err)

def clock_test(sv):
 # Duplicate values are the paired reflection sectors; retaining a single copy
 # of each distinct singular value covers all 27 logical singular modes.
 vals=[]
 for s in sorted(sv):
  if not vals or abs(s-vals[-1])>1e-8:vals.append(float(s))
 assert len(vals)==18
 out=[]
 for L,M in [(8,25),(16,25),(32,100),(64,200),(128,400),(16,4),(32,4),(64,4),(128,4),(256,None)]:
  r=[ray_test(s,L,M) for s in vals]
  t=clock_params(L)[3]
  effbound=t*(1-math.cos(ELL/L))
  Bbound=math.sin(ELL/L)
  splitbound=None if M is None else 2*Bbound*(1+t*Bbound)/(M-2)
  z=dict(L=L,penalty=M,time=t,distinct_singular_modes=len(vals),
   effective_worst_fidelity=min(x[0] for x in r),effective_max_norm_error=max(x[1] for x in r),
   effective_norm_bound=effbound,offdiagonal_dark_bright_norm_bound=Bbound,full_worst_fidelity=None if M is None else min(x[2] for x in r),
   full_max_norm_error=None if M is None else max(x[3] for x in r),
   full_norm_bound=None if M is None else effbound+splitbound)
  print(z,flush=True);out.append(z)
 return out

def main():
 exact=[mod_obstruction(p) for p in (271,277)]
 T,U,R,P,X=actual()
 sv=np.linalg.svd(T,compute_uv=False);assert min(sv)>SLO and max(sv)<SHI
 # Raw composition is not recovered by taking the polar factor only at the end.
 W,_=la.polar(T.conj().T@T.conj().T)
 wrap_err=float(np.linalg.norm((W-U.conj().T@U.conj().T)@P[1],2))
 assert wrap_err>1e-3
 # A raw T-cycle parent has no dark kernel; positive energy is verified directly.
 I=np.eye(27);Z=np.zeros_like(I)
 D=np.block([[T,-I,Z],[Z,T,-I],[-I,Z,T]])
 raw_smin=float(np.linalg.svd(D,compute_uv=False)[-1])
 assert raw_smin>1e-3
 # Parallel dark transport proof: each infinitesimal ground vector is a real
 # singular-pair rotation, and at its endpoint transports U. Test discrete
 # Kato/nearest-subspace polar transport of full rank-27 projectors.
 a,b,links,t=clock_params(64)
 V,S,W=la.svd(T);V0=W.conj().T
 frames=[]
 for aa,bb in zip(a,b):
  scale=np.sqrt(bb*bb+aa*aa*S*S)
  frames.append(np.vstack((V0*(bb/scale),V*(aa*S/scale))))
 N=np.eye(27)
 min_overlap=1
 for F,G in zip(frames[:-1],frames[1:]):
  L,ss,Rr=la.svd(G.conj().T@F);N=L@Rr@N;min_overlap=min(min_overlap,float(min(ss)))
 K=frames[-1][27:]@N@frames[0][:27].conj().T
 kato_res=float(np.linalg.norm(K-U));assert kato_res<1e-10
 out=dict(exact_uniform_cycle=exact,raw_cycle_smin=raw_smin,polar_of_two_inverse_links_vs_two_polar_links_wrap_norm=wrap_err,
 actual_singular_min=float(min(sv)),actual_singular_max=float(max(sv)),envelope_length=ELL,
 kato_polar_transport_residual=kato_res,kato_min_frame_overlap=min_overlap,
 autonomous_cursor=clock_test(sv),
 corrected_shift_cube_residual=float(np.linalg.norm(X@X@X-I)),corrected_shift_weyl_residual=float(np.linalg.norm(R@X-np.exp(2j*np.pi/3)*X@R)))
 print(json.dumps(out,indent=2));open('clock.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
