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

def casimir(C,roots):
 B=C.reshape(27,-1);O=np.zeros((729,729),dtype=np.int64);Q=np.zeros((27,27),dtype=np.int64)
 for w,E in roots.items():
  # One representative of each opposite pair.
  if next(x for x in w if x)<0:continue
  O+=6*(np.kron(E,E.T)+np.kron(E.T,E))
  Q+=6*(E@E.T+E.T@E)
 for axis in range(3):
  A=gen(np.diag([1,-1,0]),axis);D=gen(np.diag([1,1,-2]),axis)
  O+=3*np.kron(A,A)+np.kron(D,D)
  Q+=3*A@A+D@D
 assert np.array_equal(Q,104*np.eye(27,dtype=np.int64))
 F=np.zeros((729,729),dtype=np.int64)
 for i,j in it.product(range(27),repeat=2):F[27*i+j,27*j+i]=1
 expected=2*np.eye(729,dtype=np.int64)+6*F-6*B.T@B
 assert np.array_equal(O,expected)
 # On symmetric part eigenvalue -52/12 (27bar) or +8/12 (351'); antisymmetric -4/12.
 return dict(matrix_entries=729**2,root_count=len(roots),C2_27='26/3',exchange_eigenvalues=['-13/3','-1/3','2/3'],multiplicities=[27,351,351],pair_casimir=['26/3','50/3','56/3'])

def pair(i,j):
 M=np.zeros((27,27),dtype=np.int64);M[i,j]=M[j,i]=1;return M

def singlets(C):
 n=[idx(0,2,i) for i in (1,2)]
 nt=[pair(n[0],n[0]),pair(n[0],n[1]),pair(n[1],n[1])]
 lp=[pair(idx(0,0,0),idx(0,1,i))-pair(idx(0,1,0),idx(0,0,i)) for i in (1,2)]
 tp=[sum(pair(idx(1,b,k),idx(2,k,2)) for k in range(3)) for b in (1,2)]
 M=np.array(nt+lp+tp)
 # Exact SM-singlet count on Y=0 symmetric slot: impose weak/color generators.
 Y=gen(np.diag([-1,-1,2]),0)+gen(np.diag([-4,2,2]),1)
 y=np.diag(Y);cand=[pair(i,j) for i in range(27) for j in range(i,27) if y[i]+y[j]==0]
 A=[]
 for axis,k in [(0,2),(2,3)]:
  for i,j in it.product(range(k),repeat=2):
   if i==j:continue
   K=np.zeros((3,3),int);K[i,j]=1;G=gen(K,axis)
   A.append(np.array([(G@P+P@G.T).ravel() for P in cand]).T)
 eq=np.concatenate(A);eq=eq[np.any(eq,axis=1)]
 rank=sp.Matrix(eq.tolist()).rank()
 assert len(cand)-rank==7
 for G in A:assert np.array_equal(G@np.array([[int(P[i,j]) for i in range(27) for j in range(i,27) if y[i]+y[j]==0] for P in M]).T,np.zeros((729,7),int))
 D=np.einsum('ijk,ajk->ai',C,M)
 assert np.linalg.matrix_rank(D)==2
 MB=np.array(nt+[3*lp[1]-2*tp[0],3*lp[0]+2*tp[1]])
 assert not np.any(np.einsum('ijk,ajk->ai',C,MB))
 assert np.array_equal(MB.reshape(5,-1)@MB.reshape(5,-1).T,np.diag([1,2,1,60,60]))
 # Exact cubic conjugate tensor invariant DDD contracted over all ordered components.
 p=np.argwhere(C);v=C[tuple(p.T)];W=v[:,None]*v[None,:];c3=np.zeros((5,5,5),int)
 for i,j,k in it.product(range(5),repeat=3):
  c3[i,j,k]=np.sum(W*MB[i,p[:,0,None],p[None,:,0]]*MB[j,p[:,1,None],p[None,:,1]]*MB[k,p[:,2,None],p[None,:,2]])
 nz={(i,j,k):int(c3[i,j,k]) for i,j,k in it.combinations_with_replacement(range(5),3) if c3[i,j,k]}
 assert nz=={(0,3,3):60,(1,3,4):-60,(2,4,4):60}
 # Check actual complex spectra, unit norm, cubic bound & quartic invariant.
 rng=np.random.default_rng(6351);floor=7/60;mx=0.;res=0.
 for _ in range(150):
  a,b,c,x,y=rng.normal(size=5)+1j*rng.normal(size=5)
  norm=sqrt(abs(a)**2+2*abs(b)**2+abs(c)**2+abs(x)**2+abs(y)**2)
  a,b,c,x,y=np.array([a,b,c,x,y])/norm
  u=np.array([a,b,c,x/sqrt(60),y/sqrt(60)])
  S=np.array([[a,b],[b,c]]);r2=abs(x)**2+abs(y)**2
  H=np.einsum('i,ijk->jk',u,MB)
  J=np.einsum('ijk,i,j,k',c3,u,u,u)
  target=3*(a*x*x-2*b*x*y+c*y*y)
  assert abs(J-target)<1e-12 and abs(J)<=2/sqrt(3)+1e-12
  mx=max(mx,abs(J))
  m=np.linalg.svd(H,compute_uv=False);s=np.linalg.svd(S,compute_uv=False)
  pred=np.sort(np.r_[s,np.repeat(3*sqrt(r2/60),4),np.repeat(2*sqrt(r2/60),6),np.zeros(15)])
  res=max(res,float(np.max(abs(np.sort(m)-pred))))
  assert res<1e-12 and abs(np.sum(m**4)-(np.sum(s**4)+floor*r2*r2))<1e-12
 return dict(zero_hypercharge_pairs=len(cand),singlet_constraint_rank=rank,sm_singlets=7,cubic_trace_rank=2,sm_351_prime_singlets=5,gram_diagonal=[1,2,1,60,60],nonzero_cubic_integer=[[*key,v] for key,v in nz.items()],doublet_over_triplet=1.5,spectral_checks=150,max_spectrum_residue=res,max_sample_cubic=mx,analytic_cubic_bound=2/sqrt(3),quartic_vector_coefficient=floor)

def phase(k):
 # Normalize cubic coefficient g=1 and norm ||H||_F=1.
 c=7/60
 if k==0:return dict(x=1/3,y=0.,z=2/3,energy=-2/sqrt(3))
 # For fixed t=largest neutral Takagi value, minimize z over allowed range.
 # The two relevant open branches have unique positive stationary roots;
 # boundaries included for independent robust verification of global min.
 zfun=lambda t: np.clip((k*(1-t*t)+1.5*t)/(k*(1+c)),max(0,1-2*t*t),1-t*t)
 def ev(t):
  x=t*t;z=zfun(t);y=max(0.,1-x-z)
  if y<1e-14:y=0.;z=1-x
  return -3*t*z+k*(x*x+y*y+c*z*z),x,y,z
 polys=[[4*k*(1+c),9.,-4*k*c,-3.],
        [(8*c+4)*k*k,9*k,-4*c*k*k-4.5,-3*k],
        [0.,k*c,1.5,-k*c], # upper clip boundary
        [0.,k*(1+2*c),1.5,-k*c], # lower clip boundary
        [4*k*(2+4*c),18.,-8*k*c,-3.]] # y=x derivative (not min for g>0)
 ts=[0.,1.,1/sqrt(2)]
 for p in polys:
  ts.extend(float(r.real) for r in np.roots(p) if abs(r.imag)<1e-10 and 0<r.real<1)
 val,x,y,z=min(ev(t) for t in ts)
 return dict(x=x,y=y,z=z,energy=val)

def phase_diagram():
 from scipy.optimize import brentq
 c=7/60;xcrit=sqrt(c)/(sqrt(2)+sqrt(c));kcrit=1.5*sqrt(xcrit)/(c*(1-xcrit))
 rows=[]
 for k in [0.,.1,1.,3.,5.,kcrit*(1-1e-6),kcrit,kcrit*(1+1e-6),8.,10.,20.,100.,1000.]:
  a=phase(k)
  if k<kcrit:assert a["y"]<1e-10
  if k>kcrit:assert a["y"]>1e-10
  a.update(k=k,neutral_ratio=sqrt(a['y']/a['x']),neutral_rank=1 if a['y']<1e-12 else 2)
  rows.append(a)
 # Numerically independent minimization over the whole constrained rectangle.
 # In coordinates x=a², y=b² and z>=0, force x>=y by x=(1-z)*p, p>=.5.
 # 1000x1000 grids provide a conservative test (not used to derive optimizer).
 z=np.linspace(0,1,1001)[:,None];p=np.linspace(.5,1,1001)[None,:]
 xx=(1-z)*p;yy=(1-z)*(1-p)
 errs=[]
 for row in rows:
  k=row['k']
  v=-3*np.sqrt(xx)*z+k*(xx**2+yy**2+c*z**2)
  err=float(v.min()-row['energy']);assert -1e-9<err<.002;errs.append(err)
 # A tiny mass hierarchy is not forced: find tuning of invariant coupling.
 targets={}
 for rat in [1/16,1/256]:
  kk=brentq(lambda k:sqrt(phase(k)['y']/phase(k)['x'])-rat,kcrit,100.)
  targets[str(rat)]=dict(k=kk,relative_offset=(kk-kcrit)/kcrit)
 # Family-blind coupling rank and doublet/triplet masses tied by same Takagi F.
 F=np.array([[2,1,0],[1,3,1],[0,1,2.]])
 s=phase(10.)
 Sterile=np.kron(np.diag(np.sqrt([s['x'],s['y']])),F)
 sv=np.linalg.svd(F,compute_uv=False)
 lp=3*sqrt(s['z']/60)*sv;tp=2*sqrt(s['z']/60)*sv
 assert np.linalg.matrix_rank(Sterile)==6 and np.linalg.matrix_rank(np.kron(np.diag([1.,0.]),F))==3
 assert np.allclose(lp/tp,1.5)
 # A universal single 351' Yukawa F is diagonalizable simultaneously in all
 # its SM singlet mass blocks; mixing is not selected by the scalar vacuum.
 return dict(critical_quartic_over_cubic=kcrit,critical_x=xcrit,rows=rows,coarse_grid_checks=len(errs),coarse_grid_max_residual=max(errs),hierarchy_tuning=targets,single_351_family_rank=[3,6],universal_CG_ratio=(lp/tp).tolist())

def family_and_cp(C):
 # Verify the R-column SU2 transformation rotates the three neutral and
 # two vectorlike singlet directions as S->U* S U^dagger, w->U w.
 n=[idx(0,2,i) for i in (1,2)]
 nt=[pair(n[0],n[0]),pair(n[0],n[1]),pair(n[1],n[1])]
 lp=[pair(idx(0,0,0),idx(0,1,i))-pair(idx(0,1,0),idx(0,0,i)) for i in (1,2)]
 tp=[sum(pair(idx(1,b,k),idx(2,k,2)) for k in range(3)) for b in (1,2)]
 MB=np.array(nt+[3*lp[1]-2*tp[0],3*lp[0]+2*tp[1]],dtype=float)
 MB[3:]/=sqrt(60)
 def assemble(S,w):return np.einsum('i,ijk->jk',[S[0,0],S[0,1],S[1,1],w[0],-w[1]],MB)
 rng=np.random.default_rng(27);err=0.
 for _ in range(30):
  U,r=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
  V=np.eye(3,dtype=complex);V[1:,1:]=U;V[0,0]=1/np.linalg.det(U)
  A=np.zeros((27,27),complex)
  for b,i,j in it.product(range(3),repeat=3):
   H=np.zeros((3,3),complex);H[i,j]=1
   if b==1:H=V@H
   elif b==0:H=H@V.conj().T
   A[9*b:9*b+9,idx(b,i,j)]=H.ravel()
  v=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));S=(v+v.T)/2
  w=rng.normal(size=2)+1j*rng.normal(size=2)
  err=max(err,float(np.max(abs(A@assemble(S,w)@A.T-assemble(U.conj()@S@U.conj().T,U@w)))))
 assert err<1e-12
 # Show explicit cubic maximizer and rank-two vacuum have real gauges.
 # A real scalar energy cannot pick conjugate phases. Here, the remaining
 # species phase is removable by diag(1,e^{it}) in the embedding.
 real_checks=0
 for k in [0.,5.,10.,20.]:
  r=phase(k);S=np.diag(np.sqrt([r['x'],r['y']]));w=np.array([sqrt(r['z']),0.])
  p=np.exp(1j*.729);S=S.astype(complex);S[1,1]*=p
  U=np.diag([1,np.exp(1j*.729/2)])
  assert np.max(abs((U.conj()@S@U.conj().T).imag))<1e-12 and np.allclose(U@w,w)
  real_checks+=1
 return dict(species_U2_checks=30,max_covariance_residual=err,real_gauge_checks=real_checks)


def two_sources(C):
 # Normalized 27 cubic singlet tensors share the physical vectorlike
 # pair supports with the 351' but have equal triplet and doublet weights.
 n=[idx(0,2,i) for i in (1,2)]
 lp=[pair(idx(0,0,0),idx(0,1,i))-pair(idx(0,1,0),idx(0,0,i)) for i in (1,2)]
 L=[lp[1],-lp[0]]
 T=[sum(pair(idx(1,b,k),idx(2,k,2)) for k in range(3)) for b in (1,2)]
 for i in range(2):assert np.array_equal(C[n[i]],-L[i]-T[i])
 # Pair kernel exact: neutral source P351(hh^T)=hh^T.
 rng=np.random.default_rng(1618);maxerr=0.;bounderr=0.
 for _ in range(80):
  h=rng.normal(size=2)+1j*rng.normal(size=2);w=rng.normal(size=2)+1j*rng.normal(size=2)
  hh=np.outer(h,h);ww=np.outer(w.conj(),w.conj())
  x=np.zeros(27,dtype=complex);x[n]=h
  assert np.max(abs(C.reshape(27,-1)@np.outer(x,x).ravel()))<1e-12
  lam,g,mu=1.1,.7,1.8
  K=lam*hh+g*ww;S=K/mu**2
  F=lambda A:mu**2*np.sum(abs(A)**2)-2*np.vdot(A,K).real
  target=-(lam**2*np.linalg.norm(h)**4+g**2*np.linalg.norm(w)**4+2*lam*g*((np.vdot(h,w.conj())**2).real))/mu**2
  maxerr=max(maxerr,abs(F(S)-target));assert abs(F(S)-target)<1e-10
  assert F(S+.01*np.ones((2,2)))>F(S)
  q=(lam*np.linalg.norm(h)**2+g*np.linalg.norm(w)**2)**2
  assert -mu**2*F(S)<=q+1e-10
  # Free alignment of the two source species saturates lowest energy
  # but leaves exactly one massive sterile species.
  w0=(h/np.linalg.norm(h)*np.linalg.norm(w)).conj()
  K0=lam*hh+g*np.outer(w0.conj(),w0.conj())
  bounderr=max(bounderr,abs(np.linalg.norm(K0)**2-q));assert np.linalg.matrix_rank(K0,tol=1e-10)==1
  assert bounderr<1e-9
  # With two non-collinear externally selected directions, rank can be two.
  assert np.linalg.matrix_rank(K,tol=1e-10)==2
 return dict(actual_27_channel_pair_weights=[-1,-1],actual_351_prime_pair_weights=[3,-2],normalized_27_denominator=sqrt(10),normalized_351_denominator=sqrt(60),source_checks=80,max_square_completion_residual=maxerr,max_alignment_residual=bounderr,free_aligned_rank=1,noncollinear_source_rank=2)


def dterm_certificate(C,roots):
 n=[idx(0,2,i) for i in (1,2)]
 nt=[pair(n[0],n[0]),pair(n[0],n[1]),pair(n[1],n[1])]
 lp=[pair(idx(0,0,0),idx(0,1,i))-pair(idx(0,1,0),idx(0,0,i)) for i in (1,2)]
 tp=[sum(pair(idx(1,b,k),idx(2,k,2)) for k in range(3)) for b in (1,2)]
 MB=np.array(nt+[3*lp[1]-2*tp[0],-3*lp[0]-2*tp[1]])
 basis=np.array([[MB[i]@MB[j].T for j in range(5)] for i in range(5)])
 rr=sp.symbols("r0:5",real=True);ii=sp.symbols("i0:5",real=True)
 z=sp.Matrix([x+sp.I*y for x,y in zip(rr,ii)])
 expr=0;nonzero=0;count=0
 def moment(G,fac,den):
  nonlocal expr,nonzero,count
  m=np.einsum('ab,jkba->jk',G,basis)
  pol=sp.expand((z.T*sp.Matrix(m.tolist())*z.conjugate())[0]*fac)
  assert sp.im(pol)==0
  if pol:nonzero+=1
  expr+=pol**2/den
  count+=1
 for w,E in roots.items():
  if next(x for x in w if x)<0:continue
  moment(E+E.T,1,1);moment(E-E.T,-sp.I,1)
 for axis in range(3):
  moment(gen(np.diag([1,-1,0]),axis),1,1)
  moment(gen(np.diag([1,1,-2]),axis),1,3)
 S=sp.Matrix([[z[0],z[1]],[z[1],z[2]]]);w=sp.Matrix([z[3],z[4]]) # raw basis; normalized w=sqrt60*w
 Q=60*w*w.conjugate().T-2*S.conjugate()*S.T
 pred=sp.trace(Q*Q)/2+sp.trace(Q)**2/6
 assert sp.expand(expr-pred)==0
 return dict(moment_generators=count,nonzero_singlet_moments=nonzero,exact_real_polynomial_terms=len(sp.Poly(sp.expand(expr),rr+ii).terms()),identity_verified=True,nonzero_Dflat_rank=1)

def main():
 C=cubic()
 roots=generate_roots(C)
 data=dict(casimir=casimir(C,roots),singlets=singlets(C),phase=phase_diagram(),cp=family_and_cp(C),two_sources=two_sources(C),dterm=dterm_certificate(C,roots))
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2))
 print(json.dumps(data,indent=2))
if __name__=='__main__':main()
