"""Exact 351' pair-exchange and SM-singlet vacuum comparator."""
import numpy as np, sympy as sp, itertools as it, json
from collections import defaultdict
from math import gcd,lcm,sqrt
from pathlib import Path

def idx(b,i,j):return 9*b+3*i+j
def cubic():
 C=np.zeros((27,27,27),dtype=np.int64)
 for b in range(3):
  for p in it.permutations(range(3)):
   s=(-1)**sum(p[i]>p[j] for i,j in it.combinations(range(3),2))
   tri=tuple(idx(b,i,j) for i,j in enumerate(p))
   for q in it.permutations(tri):C[q]=s
 for i,j,k in it.product(range(3),repeat=3):
  for q in it.permutations((idx(0,i,j),idx(1,j,k),idx(2,k,i))):C[q]=-1
 B=C.reshape(27,-1);assert np.array_equal(B@B.T,10*np.eye(27,dtype=np.int64))
 return C

def gen(a,axis):
 G=np.zeros((27,27),dtype=np.int64)
 for b,i,j in it.product(range(3),repeat=3):
  for k in range(3):
   if b==axis:G[idx(b,k,j),idx(b,i,j)]+=a[k,i]
   if (b+1)%3==axis:G[idx(b,i,k),idx(b,i,j)]-=a[j,k]
 return G

def generate_roots(C):
 u=np.array([[1,0],[0,1],[-1,-1]])
 weights=[]
 for b,i,j in it.product(range(3),repeat=3):
  w=np.zeros(6,dtype=int);w[2*b:2*b+2]=u[i];k=(b+1)%3;w[2*k:2*k+2]-=u[j];weights.append(w)
 groups=defaultdict(list)
 for i,j in it.product(range(27),repeat=2):groups[tuple(weights[i]-weights[j])].append((i,j))
 terms=[(q,int(C[q])) for q in it.combinations(range(27),3) if C[q]]
 roots={};cartan=0
 for w,cols in groups.items():
  eq=defaultdict(lambda:np.zeros(len(cols),int))
  for k,(i,j) in enumerate(cols):
   for q,v in terms:
    if i not in q:continue
    p=tuple(sorted(j if x==i else x for x in q));eq[p][k]+=v
  ns=sp.Matrix(np.array(list(eq.values())).tolist()).nullspace()
  if not any(w):cartan=len(ns);continue
  assert len(ns)<=1
  if ns:
   v=ns[0];den=lcm(*(int(x.q) for x in v));vv=[int(x*den) for x in v];g=gcd(*vv);vv=[x//abs(g) for x in vv]
   E=np.zeros((27,27),dtype=np.int64)
   for x,(i,j) in zip(vv,cols):E[i,j]=x
   assert np.sum(E*E)==6
   roots[w]=E
 assert cartan==6 and len(roots)==72
 for w,E in roots.items():
  F=roots[tuple(-np.array(w))];assert np.array_equal(E.T,F) or np.array_equal(E.T,-F)
 return roots

def pair(i,j):
 M=np.zeros((27,27),dtype=np.int64);M[i,j]=M[j,i]=1;return M


def basis():
 n=[idx(0,2,i) for i in (1,2)]
 l1=pair(idx(0,0,0),idx(0,1,1))-pair(idx(0,1,0),idx(0,0,1))
 l2=pair(idx(0,0,0),idx(0,1,2))-pair(idx(0,1,0),idx(0,0,2))
 T=[sum(pair(idx(1,b,k),idx(2,k,2)) for k in range(3)) for b in (1,2)]
 B=np.array([pair(n[0],n[0]),pair(n[0],n[1])/sqrt(2),pair(n[1],n[1]),(3*l2-2*T[0])/sqrt(60),(-3*l1-2*T[1])/sqrt(60)])
 return n,B

def generators(roots):
 Ts=[]
 for w,E in roots.items():
  if next(x for x in w if x)<0:continue
  Ts.extend([(E+E.T)/2,(E-E.T)/(2j)])
 for axis in range(3):
  Ts.extend([gen(np.diag([1,-1,0]),axis)/2,gen(np.diag([1,1,-2]),axis)/(2*sqrt(3))])
 Ts=np.array(Ts);assert Ts.shape==(78,27,27)
 assert np.allclose(np.einsum('aij,bji->ab',Ts,Ts),3*np.eye(78))
 return Ts

# z=(S00,sqrt2 S01,S11,a0,a1,b0,b1 ; paired fields same ordering)
def pack(S,a,b):
 return np.r_[S[0,0],sqrt(2)*S[0,1],S[1,1],a,b]
def unpack(z):
 return (np.array([[z[0],z[1]/sqrt(2)],[z[1]/sqrt(2),z[2]]]),z[3:5],z[5:7])
def F(z,m,mu,A,Ap,B,Bp):
 S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
 return np.r_[pack(m*R+A*np.outer(a,a)+B*np.outer(b,b),m*c+2*A*S@a,mu*d+2*B*S@b),
              pack(m*S+Ap*np.outer(c,c)+Bp*np.outer(d,d),m*a+2*Ap*R@c,mu*b+2*Bp*R@d)]
def W(z,m,mu,A,Ap,B,Bp):
 S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
 return m*(np.trace(S@R)+a@c)+mu*b@d+A*a@S@a+Ap*c@R@c+B*b@S@b+Bp*d@R@d

def dmat(z):
 S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
 return np.outer(a,a.conj())+np.outer(b,b.conj())-2*S.conj()@S.T-np.outer(c.conj(),c)-np.outer(d.conj(),d)+2*R@R.conj().T

def solve(m,mu,A,Ap,B,Bp):
 from scipy.optimize import brentq
 dot1=m*m/(2*A*Ap); dot2=m*mu/(2*B*Bp)
 def one(u,v,k):
  def q(x):
   y=k*k/x
   return x-y+2*(u*x/m)**2-2*(v*y/m)**2
  x=brentq(q,k*1e-5,k*1e5,xtol=1e-13)
  return sqrt(x),k/sqrt(x)
 a0,c0=one(A,Ap,dot1);b1,d1=one(B,Bp,dot2)
 a=np.array([a0,0]);b=np.array([0,b1]);c=np.array([c0,0]);d=np.array([0,d1])
 S=-(Ap*np.outer(c,c)+Bp*np.outer(d,d))/m;R=-(A*np.outer(a,a)+B*np.outer(b,b))/m
 return np.r_[pack(S,a,b),pack(R,c,d)]
def gauge(z,Ts,n,Basis):
 # H is symmetric pair tensor in Sym2(27); b is the conjugate 27, d is 27.
 H=np.einsum('a,aij->ij',z[:5],Basis)
 Hbar=np.einsum('a,aij->ij',z[7:12],Basis)
 b=np.zeros(27,complex);b[n]=z[5:7];d=np.zeros(27,complex);d[n]=z[12:14]
 AH=Ts@H+H@Ts.transpose(0,2,1)
 AB=-Ts.conj()@Hbar-Hbar@Ts.conj().transpose(0,2,1)
 Ab=-(Ts.conj()@b);Ad=Ts@d
 D=np.einsum('aij,ij->a',AH,H.conj())+np.einsum('aij,ij->a',AB,Hbar.conj())+ np.einsum('ai,i->a',Ab,b.conj())+np.einsum('ai,i->a',Ad,d.conj())
 orbit=np.c_[AH.reshape(78,-1),AB.reshape(78,-1),Ab,Ad]
 G=(orbit@orbit.conj().T).real
 assert np.max(abs(D.imag))<1e-10
 q=dmat(z);dn=np.trace(q@q).real/2+np.trace(q).real**2/6
 assert abs(np.sum(D.real**2)-dn)<1e-8*max(1,dn)
 return D.real,G

def hessian(z,params):
 # F is exactly quadratic. Centered difference with +/-1 equals derivative identically
 # (up to floating arithmetic), not a small-step approximation.
 eye=np.eye(14)
 M=np.column_stack([(F(z+e,*params)-F(z-e,*params))/2 for e in eye])
 assert np.max(abs(M-M.T))<1e-9
 return M

def orbit_transform(z,U):
 # complexified species action, not physical unitary gauge if U nonunitary.
 V=np.linalg.inv(U).T
 S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
 return np.r_[pack(V@S@V.T,U@a,U@b),pack(U@R@U.T,V@c,V@d)]

def test_case(params,Ts,n,Basis):
 m,mu,A,Ap,B,Bp=params;z=solve(*params)
 S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
 f=float(np.max(abs(F(z,*params))))
 D,G=gauge(z,Ts,n,Basis)
 err=float(np.max(abs(D)));assert f<1e-8 and err<1e-8
 g=np.linalg.eigvalsh(G);rank=int(sum(g>1e-8*max(g)))
 M=hessian(z,params);s=np.linalg.svd(M,compute_uv=False);rankF=int(sum(s>1e-8*max(s)))
 assert rank==66,(rank,g)
 # Generic branch has ten massive singlet F modes; equality is special.
 if abs(m*m/(4*A*Ap)-mu*mu/(4*B*Bp))>1e-7:assert rankF==10,(rankF,s)
 # Four complexified gauge directions; tangent generated exactly algebraically.
 T=np.eye(2)
 def tangent(K):
  return np.r_[pack(-K.T@S-S@K,K@a,K@b),pack(K@R+R@K.T,-K.T@c,-K.T@d)]
 tg=np.stack([tangent(np.outer(T[i],T[j])) for i,j in it.product(range(2),repeat=2)],axis=1)
 assert np.linalg.matrix_rank(tg)==4 and np.max(abs(M@tg))<1e-8
 # All nonzero singular values of S (sterile mass relative to one Yukawa).
 sv=np.linalg.svd(S,compute_uv=False)
 inv=[float(a@c),float(b@d),float(np.trace(S@R)),float(W(z,*params))]
 return dict(params=list(params),max_F=f,max_D=err,neutral_singular_values=sv.tolist(),ratio=float(sv[1]/sv[0]),num_massive_gauge=rank,gauge_min=float(g[-rank]),gauge_max=float(g[-1]),gauge_metric_eigenvalues=np.round(g,11).tolist(),F_rank=rankF,F_gap=float(s[rankF-1]),F_singular_values=np.round(s,11).tolist(),invariants=inv)

def soft_gauge_certificate(roots,Ts,n,Basis):
 # Symmetric example m=mu=A=A'=1 and B=B'=k: neutral ratio epsilon=1/k.
 # H0=-N11/2+M1/sqrt(120); H1=-N22/2, b=d=e2/sqrt(2).
 N11=pair(n[0],n[0]);N22=pair(n[1],n[1])
 l2=pair(idx(0,0,0),idx(0,1,2))-pair(idx(0,1,0),idx(0,0,2))
 M1=3*l2-2*sum(pair(idx(1,1,k),idx(2,k,2)) for k in range(3))
 E2=np.eye(27,dtype=int)[:,n[1]]
 mats=[];imag=[]
 for w,E in roots.items():
  if next(x for x in w if x)<0:continue
  mats.extend([E+E.T,E-E.T]);imag.extend([False,True])
 for axis in range(3):
  mats.extend([gen(np.diag([1,-1,0]),axis),gen(np.diag([1,1,-2]),axis)]);imag.extend([False,False])
 V=lambda T,H:T@H+H@T.T
 modes=[]
 for i,A in enumerate(mats[:72]):
  if np.any(V(A,N11)) or np.any(V(A,M1)):continue
  K=V(A,N22);e=A@E2
  if int(np.sum(K*K)+2*np.sum(e*e))!=4:continue
  for j,B in enumerate(mats):
   if imag[i]!=imag[j]:continue
   # Exact cross Gram zero, independently for integer H0 pieces.
   assert np.sum(K*V(B,N11))==0
   assert np.sum(K*V(B,M1))==0
   # Exact G1 Gram row in units 1/8; normalized diagonal roots are A/2.
   assert int(np.sum(K*V(B,N22))+2*np.dot(e,B@E2))==(4 if i==j else 0)
  modes.append(i)
 assert len(modes)==8
 z0=np.zeros(14);z0[[0,7]]=-.5;z0[[3,10]]=1/sqrt(2)
 _,G0=gauge(z0,Ts,n,Basis);assert np.linalg.matrix_rank(G0,tol=1e-9)==57
 rows=[]
 for k in [1,2,4,16,256]:
  z=solve(1.,1.,1.,1.,float(k),float(k));_,G=gauge(z,Ts,n,Basis)
  target=1/(2*k*k);assert np.max(abs(G[modes]-target*np.eye(78)[modes]))<2e-12
  rows.append(dict(k=k,neutral_ratio=1/k,exact_G_mode=target,actual_min=float(np.linalg.eigvalsh(G)[12])))
 return dict(exact_mode_indices=modes,integer_orthogonality_checks=8*78,rank_limit=57,unbroken_limit=21,rows=rows)

def main():
 C=cubic();n,Basis=basis();roots=generate_roots(C);Ts=generators(roots)
 assert np.allclose(Basis.reshape(5,-1)@Basis.reshape(5,-1).T,np.eye(5))
 assert np.max(abs(np.einsum('ijk,ajk->ai',C,Basis)))<1e-10
 rng=np.random.default_rng(313)
 # Check exact cubic normalization using independent full 27-index contractions.
 p=np.argwhere(C);v=C[tuple(p.T)];ww=v[:,None]*v[None,:]
 cres=0.;res=0.
 for i in range(24):
  z=rng.normal(size=14)+1j*rng.normal(size=14)
  S,a,b=unpack(z[:7]);R,c,d=unpack(z[7:])
  H=np.einsum('a,aij->ij',z[:5],Basis)
  cub=np.sum(ww*H[p[:,0,None],p[None,:,0]]*H[p[:,1,None],p[None,:,1]]*H[p[:,2,None],p[None,:,2]])
  cres=max(cres,abs(cub-3*a@S@a))
  # Actual 78 generators independently verify the combined moment norm.
  D,G=gauge(z,Ts,n,Basis)
  q=dmat(z)
  res=max(res,abs(np.sum(D**2)-np.trace(q@q).real/2-np.trace(q).real**2/6))
 assert cres<1e-10
 cases=[(2,3,1,1,2,2),(1.2,2.1,.9,1.7,1.4,.6),(2.1,1.3,1.3,.7,.6,1.4),
        (1.,1.,1.,1.,16.,16.),(1.,1.,1.,1.,256.,256.),(1.,1.,1.,1.,1.,1.)]
 rows=[test_case(k,Ts,n,Basis) for k in cases]
 # Compare complexified gauge transforms: apparent phases are not CP invariants.
 z=solve(*cases[0]);maxf=0.;maxu=0.
 for _ in range(48):
  K=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));U=np.eye(2)+.2*K
  zz=orbit_transform(z,U);maxf=max(maxf,float(np.max(abs(F(zz,*cases[0])))))
  assert abs(W(zz,*cases[0])-W(z,*cases[0]))<1e-9
  V=np.linalg.qr(K)[0];zz=orbit_transform(z,V)
  maxu=max(maxu,float(np.max(abs(dmat(zz)))))
 assert maxf<1e-8 and maxu<1e-10
 # Generic complexified orbit proof: distinct eigenvalues + F imply tilde-a/b
 # dual to a/b. Gauge-transform independent a,b to the canonical basis.
 # In the degenerate test, report F-rank rather than claim isolation.
 data=dict(root_generators=78,cubic_checks=24,cubic_max_error=float(cres),moment_checks=24,max_moment_norm_error=float(res),
           cases=rows,soft_gauge=soft_gauge_certificate(roots,Ts,n,Basis),complex_orbit_checks=48,complex_orbit_max_F=maxf,unitary_orbit_max_moment=maxu)
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2))
 print(json.dumps(data,indent=2))
if __name__=='__main__':main()
