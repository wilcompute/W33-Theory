"""Native affine charged defects, parent spectrum and actual gauge-coupled hopping."""
import itertools as it,math,json
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
q=3;N=9;nu=1/3
def mx(x):return float(np.max(np.abs(x)))
def local():
 pts=list(it.product(range(3),repeat=2));ix={p:i for i,p in enumerate(pts)}
 st=[list(it.combinations(range(N),n))for n in range(N+1)]
 loc=[{s:i for i,s in enumerate(x)}for x in st]
 P=np.zeros((len(st[3]),4),np.int64)
 for d,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
  u=set(pts)
  while u:
   a=min(u);ls=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)];z=[ix[p]for p in ls];sg=(-1)**sum(i>j for i,j in it.combinations(z,2));P[loc[3][tuple(sorted(z))],d]=sg;u.difference_update(ls)
 assert mx(P.T@P-3*np.eye(4))==0
 def loss(n,i):
  a=[];b=[];v=[]
  for j,s in enumerate(st[n]):
   if i in s:
    k=s.index(i);a.append(loc[n-1][s[:k]+s[k+1:]]);b.append(j);v.append((-1)**k)
  return sp.csr_matrix((v,(a,b)),shape=(len(st[n-1]),len(st[n])),dtype=np.int64)
 E=np.hstack([loss(3,i)@P for i in range(9)])
 A=np.hstack([loss(4,i).T@P for i in range(9)])
 assert mx(E.T@E-np.eye(36))==0 and mx(A.T@A-2*np.eye(36))==0
 C=P/np.sqrt(3);Ap=A/np.sqrt(2)
 # Check projected annihilator coefficients and full one-particle gain/loss basis.
 for i in range(9):
  X=E.T@loss(3,i)@C;Y=C.T@loss(4,i)@Ap
  X0=np.zeros((36,4));X0[4*i:4*i+4]=np.eye(4)/np.sqrt(3)
  Y0=np.zeros((4,36));Y0[:,4*i:4*i+4]=np.eye(4)*np.sqrt(2/3)
  assert mx(X-X0)<1e-14 and mx(Y-Y0)<1e-14
 # Exact integer matrix 3*H3 parent on each local count sector via spectators.
 B=3*np.eye(len(st[3]),dtype=np.int64)-P@P.T
 spectra=[(0,0),(0,0),(0,0),(0,3),(10,12),(28,30),(57,60),(100,100),(160,160),(240,240)]
 Hs=[];rows=[]
 for n in range(10):
  dim=len(st[n]);H=np.zeros((dim,dim),dtype=np.int64)
  if n>=3:
   for r in it.combinations(range(N),n-3):
    L=np.zeros((len(st[3]),dim),dtype=np.int64)
    for j,s in enumerate(st[n]):
     if not set(r)<=set(s):continue
     x=list(s);sg=1
     for i in r:
      k=x.index(i);sg*=(-1)**k;x.pop(k)
     L[loc[3][tuple(x)],j]=sg
    H+=L.T@B@L
  l,u=spectra[n];I=np.eye(dim,dtype=np.int64)
  if l==u:assert mx(H-l*I)==0;mult=dim
  else:
   assert mx((H-l*I)@(H-u*I))==0
   mult=int((u*dim-np.trace(H))/(u-l));assert 0<mult<dim
  f=-5*(n-2)*(n-3)+6*(n-2)*(n-3)*(n-4)**2 # numerator 3*f
  assert l+f>=0
  Hs.append(sp.csr_matrix((H+f*I)/3))
  rows.append(dict(active_count=n,dimension=dim,three_body_spectrum_numerator=[l,u],lower_multiplicity=mult,number_shift_numerator=f,final_gap_min=(l+f)/3))
 assert mx((Hs[4]@A))==0 and mx(Hs[3]@P)==0
 assert sum((x['lower_multiplicity'] if x['final_gap_min']==0 else 0) for x in rows)==76
 return st,loc,Hs,{2:sp.csr_matrix(E),3:sp.csr_matrix(C),4:sp.csr_matrix(Ap)},rows
def two_site(total,st,Hs,D):
 states=[];H0=[];Ps=[];labels=[]
 for n in range(max(0,total-N),min(N,total)+1):
  m=total-n;states.extend(a+tuple(i+9 for i in b)for a,b in it.product(st[n],st[m]))
  H0.append(sp.kron(Hs[n],sp.eye(len(st[m])),format='csr')+sp.kron(sp.eye(len(st[n])),Hs[m],format='csr'))
  if n in D and m in D:
   Ps.append(sp.kron(D[n],D[m],format='csr'));labels.extend([n]* (D[n].shape[1]*D[m].shape[1]))
  else:Ps.append(sp.csr_matrix((len(st[n])*len(st[m]),0)))
 P=sp.block_diag(Ps,format='csr');H0=sp.block_diag(H0,format='csr')
 idx={s:i for i,s in enumerate(states)};rr=[];cc=[];v=[]
 b=np.array([sum(i>=9 for i in s)for s in states])
 for j,s in enumerate(states):
  for i in s:
   if i>=9 or i+9 in s:continue
   dst=tuple(sorted((set(s)-{i})|{i+9}));k=idx[dst]
   assert b[k]==b[j]+1
   rr.append(k);cc.append(j);v.append((-1)**sum(i<a<i+9 for a in s))
 T=sp.csr_matrix((v,(rr,cc)),shape=H0.shape,dtype=float);K=T+T.T
 assert mx((P.T@P-sp.eye(P.shape[1])).data)<1e-12 if (P.T@P-sp.eye(P.shape[1])).nnz else True
 assert mx((H0@P).data)<1e-12 if (H0@P).nnz else True
 # total=5: static compensator +1 at A; total=6 both neutral initially.
 E=3-b;assert np.all(E==np.array([sum(i<9 for i in s)-3+(6-total)for s in states]))
 # positive fermion right shift lowers oriented compact E
 assert all(E[i]==E[j]-1 for i,j in zip(rr,cc))
 return H0,K,P,b,np.array(labels),len(v)
def evolve_lanczos(H,x,t,m):
 # Fully reorthogonalized Lanczos from one exact input state, comparing
 # nested approximations independently. Return unitary evolution in Krylov.
 Q=np.zeros((len(x),m),float);a=np.zeros(m);b=np.zeros(m-1);Q[:,0]=x
 n=m
 for j in range(m):
  z=H@Q[:,j]
  a[j]=np.dot(Q[:,j],z)
  if j<m-1:
   z-=Q[:,:j+1]@(Q[:,:j+1].T@z)
   z-=Q[:,:j+1]@(Q[:,:j+1].T@z)
   b[j]=np.linalg.norm(z)
   if b[j]<1e-12:n=j+1;break
   Q[:,j+1]=z/b[j]
 val,V=eigh_tridiagonal(a[:n],b[:n-1])
 c=V@(np.exp(-1j*t*val)*V[0])
 return Q[:,:n]@c,n
def ed(st,Hs,D):
 out=[]
 for total in (5,6):
  H0,K,P,b,lab,edges=two_site(total,st,Hs,D)
  B=P.T@K@P;C=P.T@K@K@P
  if total==5:
   assert mx((B@B-sp.eye(B.shape[0])/9).toarray())<1e-12
   assert mx((C-sp.eye(B.shape[0])*11/3).toarray())<1e-12
   target_leak=32/9
   j=0 # hole at A
  else:
   v=np.where(lab==3)[0];j=int(v[0]);Z=(C-B@B)[v,:][:,v]
   assert mx(Z.toarray())<1e-12
   assert mx((B@B)[v,:][:,v].toarray()-4*np.eye(len(v)))<1e-12
   target_leak=0
  mu=.5;sigma=.4
  diag=mu*((total-b-3)**2+(b-3)**2)+sigma*(3-b)**2
  V=-K+sp.diags(diag);Hp=P.T@V@P
  x=np.zeros(P.shape[1]);x[j]=1;phys=P@x
  detune=sigma/2 if total==5 else (2*mu+sigma)/2
  hop=1/3 if total==5 else 2
  tt=math.pi/(2*math.sqrt(hop*hop+detune*detune))
  tar=expm_multiply(-1j*tt*Hp,x);ref=P@tar
  rows=[]
  for delta in (10,20,40,80):
   H=delta*H0+V
   y,n1=evolve_lanczos(H,phys,tt,90);z,n2=evolve_lanczos(H,phys,tt,140)
   res=float(np.linalg.norm(y-z))
   # If nested projection discrepancy exceeds tolerance, extend once.
   if res>1e-9:
    y=z;z,n2=evolve_lanczos(H,phys,tt,220);res=float(np.linalg.norm(y-z))
   assert res<1e-7
   p=P.T@z
   rows.append(dict(parent_strength=delta,projected_fidelity=float(abs(np.vdot(ref,z))**2),code_leakage=max(0.,1-float(np.vdot(p,p).real)),Krylov_replay_residual=res,Krylov_dimension=n2,
    defect_transfer_or_pair_probability=float(np.sum(abs(z[b==2 if total==5 else b!=3])**2))))
  out.append(dict(total_particles=total,dimension=H0.shape[0],good_subspace_dimension=P.shape[1],oriented_bare_hops=edges,bare_initial_leakage_generator_squared=target_leak,time=tt,ideal_probability=hop**2/(hop**2+detune**2),rows=rows))
 return out
# projected local basis 0, holes1..9, interstitials10..18. Local charge parity
# actual q=3 vacuum odd, defects even. Projected c_i acts without logical d.
def ch(a):return -1 if 1<=a<=9 else 1 if a>=10 else 0
def ann(a,i):
 if a==0:return i+1,1/math.sqrt(3)
 if a==10+i:return 0,math.sqrt(2/3)
 return None
def cre(a,i):
 if a==0:return i+10,math.sqrt(2/3)
 if a==1+i:return 0,1/math.sqrt(3)
 return None
def apply(s,site,i,create):
 k=cre(s[site],i) if create else ann(s[site],i)
 if k is None:return None
 v,a=k
 sign=(-1)**sum(3+ch(x)for x in s[:site])
 r=list(s);r[site]=v
 return tuple(r),sign*a
def projected_chain():
 out=[]
 for total in (0,-1):
  L=3;states=[s for s in it.product(range(19),repeat=L)if sum(map(ch,s))==total];ix={s:i for i,s in enumerate(states)}
  def flux(s):
   rho=np.array([ch(x)for x in s]);rho[0]-=total
   E=np.cumsum(rho)[:-1];assert np.array_equal(np.diff(np.r_[0,E,0]),rho)
   return E
  rr=[];cc=[];vv=[];hops=0
  for j,s in enumerate(states):
   for x in range(L-1):
    y=x+1
    for a,b in ((x,y),(y,x)):
     for i in range(9):
      k=apply(s,a,i,False)
      if k is None:continue
      t,u=k;k=apply(t,b,i,True)
      if k is None:continue
      t,v=k
      delta=flux(t)-flux(s);want=np.zeros(L-1,int);want[x]=-1 if a==x else 1
      assert np.array_equal(delta,want)
      rr.append(ix[t]);cc.append(j);vv.append(-u*v);hops+=1
  H=sp.csr_matrix((vv,(rr,cc)),shape=(len(states),len(states)))
  assert mx((H-H.T).data)<1e-14 if (H-H.T).nnz else True
  num=np.array([sum(ch(x)!=0 for x in s)for s in states]);Es=np.array([sum(flux(s)**2)for s in states])
  x=np.zeros(len(states));x[ix[(0,0,0)if total==0 else (1,0,0)]]=1
  rows=[]
  for mu in (.5,2,8):
   sigma=.4;A=H+sp.diags(mu*num+sigma*Es);y=expm_multiply(-3j*A,x);p=abs(y)**2
   prob=np.zeros(L)
   for s,pp in zip(states,p):prob+=pp*np.array([ch(k)==-1 for k in s])
   rows.append(dict(rest_cost=mu,mean_defects=float(p@num),extra_pair_probability=float(sum(p[num>abs(total)])),hole_density=prob.tolist(),electric_energy=sigma*float(p@Es),norm_residual=abs(float(sum(p))-1)))
  out.append(dict(total_defect_charge=total,basis=len(states),oriented_mode_hops=hops,time=3,rows=rows))
 return out
def complement():
 rows=[]
 for q in (3,5,7):
  nu=1/q
  # native A and particle-hole complementary B, staggered charge conjugation.
  h=math.sqrt(nu*(1-nu));p=math.sqrt((1-nu)*nu)
  rows.append(dict(q=q,native_hole_amplitude=nu,native_interstitial_amplitude=1-nu,complement_hole_amplitude=1-nu,complement_interstitial_amplitude=nu,
    mixed_bond_hole_amplitude=h,mixed_bond_interstitial_amplitude=p,forward_pair_coefficient=nu,reverse_pair_coefficient=1-nu))
 return rows
def main():
 st,loc,Hs,D,rows=local()
 print(json.dumps(dict(local_parent=rows,good_local_dimension=76,good_local_gap=2/3,projected_particle_hole_algebra=dict(nu=nu,hole_hop=nu,particle_hop=1-nu,pair_coefficient=math.sqrt(2)/3,bright_pair_coupling=2,full_local_charge_tag_dimension=19),full_ED=ed(st,Hs,D),projected_chain=projected_chain(),complement=complement()),indent=2))
if __name__=='__main__':main()
