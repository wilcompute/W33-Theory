"""Gauge-capacitor memory penalty and geometry-dependent acoustic bounds."""
import numpy as np, sympy as sy
from scipy.special import ive
from scipy.optimize import minimize_scalar
from scipy.linalg import eigvalsh
from itertools import product,combinations
import json,math
def graph(n,edges,s=0,t=1):
 E=len(edges);G=np.zeros((n,E),int);adj=[[] for _ in range(n)]
 for i,(a,b) in enumerate(edges):
  G[a,i]=1;G[b,i]=-1;adj[a].append((b,i,1));adj[b].append((a,i,-1))
 paths={s:np.zeros(E,int)};tree=[]
 while len(paths)<n:
  old=len(paths)
  for a,p in list(paths.items()):
   for b,i,sg in adj[a]:
    if b not in paths:
     z=p.copy();z[i]+=sg;paths[b]=z;tree.append(i)
  assert len(paths)>old
 chords=[i for i in range(E) if i not in tree]
 F=[paths[t]]
 for i in chords:
  a,b=edges[i];z=paths[a]-paths[b];z[i]+=1;F.append(z)
 F=np.array(F).T;d=np.eye(n,dtype=int)[s]-np.eye(n,dtype=int)[t]
 assert np.array_equal(G@F[:,0],d) and not np.any(G@F[:,1:])
 Q=F.T@F;Qi=sy.Matrix(Q).inv();R=1/Qi[0,0]
 LL=sy.Matrix((G@G.T)[1:,1:]);dr=sy.Matrix(d[1:]);R2=(dr.T*LL.inv()*dr)[0]
 assert R==R2
 return G,F,Q,R
def paths(L,m):
 # m simple edge-disjoint paths length L, terminals 0,1. L>=2 for simple graphs.
 es=[];n=2
 for j in range(m):
  path=[0,*range(n,n+L-1),1];n+=L-1;es+=list(zip(path[:-1],path[1:]))
 return n,es
def catalogue():
 cases=[('edge',2,[(0,1)],0,1), ('path2',3,[(0,2),(2,1)],0,1),('path3',4,[(0,2),(2,3),(3,1)],0,1),('triangle',3,[(0,1),(0,2),(2,1)],0,1),('diamond',*paths(2,2),0,1),('3parallel_L2',*paths(2,3),0,1),('K4',4,list(combinations(range(4),2)),0,1),('Csaszar_K7',7,list(combinations(range(7),2)),0,1)]
 heaw=[(i,7+(i+j)%7)for i in range(7)for j in (0,1,3)]
 cases += [('Szilassi_Heawood_adjacent',14,heaw,0,7),('Szilassi_Heawood_same_side',14,heaw,0,1),('Szilassi_Heawood_cross_nonadjacent',14,heaw,0,9)]
 out=[]
 for name,n,es,s,t in cases:
  G,F,Q,R=graph(n,es,s,t);rank=F.shape[1]-1;mins=[]
  if rank<=3:
   arr=np.array(list(product(range(-8,9),repeat=rank))).reshape(-1,rank) if rank else np.zeros((1,0),int)
   for r in range(-6,7):
    z=np.column_stack([np.full(len(arr),r),arr]);val=np.einsum('ni,ij,nj->n',z,Q,z);m=int(min(val));count=int(sum(val==m))
    assert m>=float(R)*r*r-1e-12
    if name in ('diamond','3parallel_L2'):
     k=2 if name=='diamond' else 3;a,b=divmod(r,k);assert m==2*(k*a*a+2*a*b+b) and count==math.comb(k,b)
    mins.append(dict(r=r,norm_squared=m,degeneracy=count))
  ke=lambda K:K*float(R)/(float(R)+4*np.pi*np.pi*K)
  out.append(dict(name=name,nodes=n,edges=len(es),cycle_rank=rank,R=str(R),R_float=float(R),K_eff_for_U1_K1=ke(1),K_eff_for_U1_K001=ke(.01),integer_min=mins))
 return out
def gauss_checks():
 # actual one-link capacitor local charge rotor product, signed + transfer
 M=4;rows=list(product(range(-M,M+1),repeat=3));phys=[(Ns,E,Nt)for Ns,E,Nt in rows if Ns==E and Nt==-E]
 checked=0
 for Ns,E,Nt in phys:
  for s in (-1,1):
   tar=(Ns+s,E+s,Nt-s)
   if tar in rows:
    assert tar in phys and tar[1]**2==(E+s)**2
    checked+=1
 # two-link nearest-edge hops preserve full Gauss with internal charges but exit neutral interior sector
 G,F,Q,R=graph(3,[(0,2),(2,1)])
 p=F[:,0];census=[]
 for j in range(2):
  d=np.eye(2,dtype=int)[j];q=G@d
  assert q[2]!=0
  census.append(q.tolist())
 assert np.array_equal(G@p,[1,-1,0])
 return dict(full_states=len(rows),physical_states=len(phys),one_link_shift_checks=checked,two_link_intermediate_source=census,two_link_complete_shift=p.tolist())
def trotter(name,n,es,h,lam=.2,N=2,M=4):
 G,F,Qr,R=graph(n,es);d=F.shape[1];assert d<=3
 U=K=1.;beta=1.5;dt=beta/N
 I=np.eye(N);T=np.roll(I,1,axis=1);Lt=2*I-T-T.T
 A=Lt/(U*dt)+dt*K*lam*I;P=np.zeros((N,N*d))
 for j in range(N):P[j,j*d]=1
 B=dt*2*np.pi*K*np.sqrt(lam)*P
 D=dt*(U*np.kron(I,Qr)+4*np.pi*np.pi*K*P.T@P)
 G0=np.linalg.inv(A);S=D-B.T@G0@B;Si=np.linalg.inv(S)
 G_eff=G0+G0@B@Si@B.T@G0;ke=K*U*float(R)/(U*float(R)+4*np.pi*np.pi*K)
 assert max(abs(G_eff-np.linalg.inv(Lt/(U*dt)+dt*ke*lam*I)).ravel())<1e-9
 # independent fundamental coordinate shifts: path and each cycle
 rows=np.array(list(product(range(-M,M+1),repeat=N*d)),float);delta=(rows.reshape(-1,N,d)-np.roll(rows.reshape(-1,N,d),1,axis=1)).astype(int)
 w=np.exp(-np.einsum('ni,ij,nj->n',rows,S,rows)/2)*np.prod(ive(abs(delta),2*dt*h),axis=(1,2));w/=w.sum()
 cov=(rows.T*w)@rows;actual=G0+G0@B@cov@B.T@G0
 assert np.linalg.eigvalsh(Si-cov)[0]>=-1e-9 and np.linalg.eigvalsh(G_eff-actual)[0]>=-1e-9
 rng=np.random.default_rng(51);vals=[]
 for i in range(8):
  j=rng.normal(size=N)*.4;s=-B.T@G0@j;a=float(w@np.cos(rows@s));bare=np.exp(-j@G0@j/2);low=np.exp(-j@G_eff@j/2)
  assert low<=bare*a+1e-9 and bare*a<=bare+1e-9
  vals.append(dict(W_actual=float(bare*a),W_lower=float(low),W_upper=float(bare)))
 return dict(name=name,R=str(R),h=h,dimension=d,paths=len(rows),effective_K=ke,record_variance=float(P[0]@cov@P[0]),checks=vals)
def induced():
 # E_6(phi)=-sum k=0..2 sqrt(Delta²+2 t²+2t² cos[(2πk+phi)/3]); direct analytic stiffness
 out=[]
 for t in (.05,.1,.2,.5,1.):
  D=U=1.;a=2*np.pi*np.arange(3)/3;A=D*D+2*t*t+2*t*t*np.cos(a)
  K=np.sum(t*t*np.cos(a)/(9*np.sqrt(A))+ t**4*np.sin(a)**2/(9*A**1.5))
  assert K>0
  asym=3*t**6/(8*D**5)
  out.append(dict(t=t,induced_K=float(K),weak_K=asym,ratio=K/asym,K_eff=float(K*U/(U+4*np.pi*np.pi*K)),speed_lower_relative=float(1/np.sqrt(1+4*np.pi*np.pi*K/U))))
 return out

def soft_chain(l):
 D=np.zeros((l-1,l),int)
 for i in range(l-1):D[i,i]=1;D[i,i+1]=-1
 Q=np.eye(l,dtype=int)+D.T@D
 return Q
def chain():
 out=[]
 for l in range(1,17):
  Q=soft_chain(l);qi=sy.Matrix(Q).inv();mass=1/qi[0,0]
  assert mass==sy.fibonacci(2*l)/sy.fibonacci(2*l-1)
  profile=qi[:,0]/qi[0,0]
  vals=[]
  for r in (1,2,3,5,8,13):
   # optimal integer flow path via DP confined to [0,r]; clamping cannot raise energy.
   n=np.arange(r+1);cost=np.full(r+1,10**9,dtype=int);cost[r]=r*r;ledger=[]
   for j in range(1,l):
    arr=cost[:,None]+(n[:,None]-n[None,:])**2+n[None,:]**2
    pick=np.argmin(arr,axis=0);cost=arr[pick,np.arange(r+1)];ledger.append(pick)
   z=[int(np.argmin(cost))]
   for pick in ledger[::-1]:z.append(int(pick[z[-1]]))
   z=z[::-1];energy=int(np.array(z)@Q@np.array(z));assert energy==int(min(cost))
   assert energy>=float(mass)*r*r-1e-10
   vals.append(dict(r=r,integer_norm=energy,continuous_norm=float(mass)*r*r,optimal_profile=z))
  out.append(dict(length=l,mu_over_U=str(mass),mu_float=float(mass),continuous_profile=[str(z) for z in profile],integer=vals,K_eff_U1_K1=float(mass)/(float(mass)+4*np.pi*np.pi)))
 return out
def soft_trotter(l,h,N=2,M=3,lam=.2):
 Q=soft_chain(l);R=1/sy.Matrix(Q).inv()[0,0]
 U=K=1.;dt=1.5/N
 I=np.eye(N);T=np.roll(I,1,axis=1);Lt=2*I-T-T.T
 A=Lt/(U*dt)+dt*K*lam*I;P=np.zeros((N,N*l))
 for j in range(N):P[j,j*l]=1
 B=dt*2*np.pi*K*np.sqrt(lam)*P;D=dt*(U*np.kron(I,Q)+4*np.pi*np.pi*K*P.T@P)
 G0=np.linalg.inv(A);S=D-B.T@G0@B;Si=np.linalg.inv(S);G_eff=G0+G0@B@Si@B.T@G0
 ke=K*U*float(R)/(U*float(R)+4*np.pi*np.pi*K)
 assert max(abs(G_eff-np.linalg.inv(Lt/(U*dt)+dt*ke*lam*I)).ravel())<1e-9
 rows=np.array(list(product(range(-M,M+1),repeat=N*l)),float);delta=(rows.reshape(-1,N,l)-np.roll(rows.reshape(-1,N,l),1,axis=1)).astype(int)
 w=np.exp(-np.einsum('ni,ij,nj->n',rows,S,rows)/2)*np.prod(ive(abs(delta),2*dt*h),axis=(1,2));w/=w.sum()
 cov=(rows.T*w)@rows;actual=G0+G0@B@cov@B.T@G0
 assert np.linalg.eigvalsh(Si-cov)[0]>=-1e-9 and np.linalg.eigvalsh(G_eff-actual)[0]>=-1e-9
 rng=np.random.default_rng(51);vals=[]
 for i in range(8):
  j=rng.normal(size=N)*.4;s=-B.T@G0@j;a=float(w@np.cos(rows@s));bare=np.exp(-j@G0@j/2);low=np.exp(-j@G_eff@j/2)
  assert low<=bare*a+1e-9 and bare*a<=bare+1e-9
  vals.append(dict(W_actual=float(bare*a),W_lower=float(low),W_upper=float(bare)))
 return dict(chain_length=l,R=str(R),h=h,paths=len(rows),K_eff=ke,checks=vals)

if __name__=='__main__':
 out=dict(chain=chain(),soft_chain_controls=[soft_trotter(l,h,M=2)for l in (1,2,3)for h in (.25,1.)],catalogue=catalogue(),gauss=gauss_checks(),trotter=[trotter(name,n,es,h,M=3)for name,n,es in [('link',2,[(0,1)]),('triangle',3,[(0,1),(0,2),(2,1)]),('diamond',*paths(2,2))]for h in (.25,1.)],induced=induced())
 print(json.dumps(out,indent=2))
