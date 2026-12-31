"""Actual interacting 20-mode Wilson normal cell, intermediate charge crossings."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh,lobpcg
from scipy.optimize import brentq
# Exact CAR basis restricted by total charge and twice S_z.
Hc=H.tocsc();idxa={}
for a in range(n):idxa.setdefault((int(charge[a]),int(round(2*Sz[a]))),[]).append(a)
def sector(qtot,sz2):
 states=[a|(b<<N) for a in range(n) for b in idxa.get((qtot-int(charge[a]),sz2-int(round(2*Sz[a]))),[])]
 ix={x:i for i,x in enumerate(states)};dim=len(states)
 rows=[];cols=[];data=[];VR=[];VC=[];VD=[];ds=[]
 for col,x in enumerate(states):
  a=x&(n-1);b=x>>N # A free first, B atom second
  ds.append(float(2*(Sz[a]-Sz[b])))
  for pidx in range(Hc.indptr[b],Hc.indptr[b+1]):
   bp=Hc.indices[pidx];xp=a|(bp<<N);rows.append(ix[xp]);cols.append(col);data.append(Hc.data[pidx])
  for j in range(N):
   i=j;h=N+j;occ_i=(x>>i)&1;occ_h=(x>>h)&1
   if occ_i==occ_h:continue
   xp=x^(1<<i)^(1<<h);sgn=(-1)**((x&(((1<<h)-1)^((1<<(i+1))-1))).bit_count())
   VR.append(ix[xp]);VC.append(col);VD.append(sgn)
 A=coo_matrix((data,(rows,cols)),shape=(dim,dim)).tocsr()
 V=coo_matrix((VD,(VR,VC)),shape=(dim,dim)).tocsr()
 return A,V,diags(ds),states,ix
qs=[(0,0),(-1,-1),(-1,1)]
sec={k:sector(*k) for k in qs}
warm={}
def solve(g,k,q):
 M=1-np.cos(k);sk=np.sin(k);A,V,D,states,ix=sec[q]
 HH=g*A+M*V+sk*D
 # H-H_atom bounded by 10M+10s. Shift just below absolute ground bound.
 lb=g*E0-10*M-10*abs(sk)-.01
 pre=diags(1/(HH.diagonal()-lb));init=warm.get(q,np.random.default_rng(123).normal(size=(HH.shape[0],1)))
 if g>=.5:
  lev=np.array([sk*(-1)**j+M*M*responses[j]/g for j in range(N)])
  candidates=[x for x in range(n) if charge[x]==q[0] and int(round(2*Sz[x]))==q[1]]
  init=np.column_stack([np.array([psi[x>>N] if (x&(n-1))==aa else 0. for x in states]) for aa in candidates])
  init+=1e-6*np.random.default_rng(123).normal(size=init.shape)
 ev,U=lobpcg(HH,init,M=pre,largest=False,tol=2e-7,maxiter=700);order=np.argsort(ev);ev=ev[order];U=U[:,order];warm[q]=U[:,:1]+1e-5*np.random.default_rng(321).normal(size=(U.shape[0],1))
 rv=float(np.linalg.norm(HH@U[:,0]-ev[0]*U[:,0]));assert rv<.01
 return float(ev[0]),rv,U[:,0]
# Previous atom charge response, exact Lehmann evaluation (ground isolated by rational theorem).
responses=[]
for j in range(N):
 a=d[j]@psi;b=c[j]@psi;ip=np.where(charge==q[j])[0];im=np.where(charge==-q[j])[0]
 rp=float(a[ip]@np.linalg.solve(H[ip,:][:,ip].toarray()-E0*np.eye(len(ip)),a[ip]));rm=float(b[im]@np.linalg.solve(H[im,:][:,im].toarray()-E0*np.eye(len(im)),b[im]))
 responses.append(rm-rp)
G=np.array(responses[::2]);assert abs(G[2])>max(abs(G[j]) for j in range(5) if j!=2)
# For near corner k=π-p/g, leading scaled free-A levels are ±p + 4G_j.
pstar=4*abs(G[2]);pnext=4*max(abs(G[j]) for j in range(5) if j!=2)
pminus=(pstar+pnext)/2;pplus=1.5*pstar
def leading(p):
 lev=np.stack([4*G-p,4*G+p],axis=1);occ=lev<0
 return dict(p=p,levels=lev.tolist(),ground_charge=int(np.sum(np.array(q0)*occ.sum(axis=1))),gap=float(np.min(abs(lev))))
assert leading(pminus)['ground_charge']==-1 and leading(pplus)['ground_charge']==0
# Rigorous finite-g perturbation error on scaled A band, conservatively bound with gA gap.
# |E−gE0|<=10M+10s; ||H'−E||<=20(M+s); ||PVQ||<=10M.
# Scaled remainder <= (10M)^2 * 20(M+s)/(d_A*(g*d_A−20(M+s))).
# Replacing local M by 2 and gs by p costs at most 10 max errors on A energy.
dA=gaplo;gcert=1e9
def cert(p):
 k=np.pi-p/gcert;M=1-np.cos(k);sk=np.sin(k)
 err=(10*M)**2*20*(M+abs(sk))/(dA*(gcert*dA-20*(M+abs(sk))))
 # v_j² coefficient shift from replacing M² by 4; bound operator telescoping by 100/dA.
 err+=10*abs(gcert*np.sin(p/gcert)-p)+100*abs(M*M-4)/dA
 assert 2*err<leading(p)['gap']
 return dict(g=gcert,p=p,scaled_error_ub=err,leading_gap=leading(p)['gap'])
# Actual intermediate and large coupling: choose momenta around predicted crossing scale and generic.
controls=[]
for g in [.005,.1,1.,10.]:
 ds=sorted(set([0.,min(.3,pminus/g),min(.4,pplus/g)]))
 for dx in ds:
  k=np.pi-dx
  vals=[solve(g,k,qq) for qq in qs];en=[v[0] for v in vals]
  # Lehmann matrix-element weight from lowest neutral state to lowest selected charge−1 spin states.
  e0=vals[0][2];src=sec[(0,0)][3];weights=[]
  for spin,qq in enumerate(qs[1:]):
   # spin=0 destination Sz−1; adding down spin or removing up; q=−1 addition on flavor2
   j=5 if spin==0 else 4
   dst=sec[qq][4];a=vals[spin+1][2];wt=[]
   for site in [0,1]:
    jj=j+site*N;vec=np.zeros(len(a))
    for col,x in enumerate(src):
     if (x>>jj)&1:continue
     xp=x|(1<<jj);sg=(-1)**((x&((1<<jj)-1)).bit_count())
     vec[dst[xp]]+=sg*e0[col]
    wt.append(float(abs(a@vec)**2))
   weights.append(wt)
  controls.append(dict(g=g,delta=dx,k=k,neutral_ground=en[0],charged_gaps=[x-en[0] for x in en[1:]],min_charged_gap=min(en[1:])-en[0],A_B_addition_weights=weights,max_eig_residual=max(v[1] for v in vals)))
  print('progress',g,dx,min(en[1:])-en[0],file=__import__('sys').stderr,flush=True)
# Locate selected-sector crossings where observed signs differ (not necessarily global ground crossing at intermediate g).
cross=[]
for g in [.005,.1,1.,10.]:
 cs=sorted([c for c in controls if c['g']==g],key=lambda z:z['delta'])
 for a,b in zip(cs,cs[1:]):
  if a['min_charged_gap']*b['min_charged_gap']<0:
   # bracket only; exact crossing guaranteed by continuity of selected sector energies.
   cross.append(dict(g=g,bracket=[a['delta'],b['delta']],gaps=[a['min_charged_gap'],b['min_charged_gap']]))
# Near-corner strong-limit ground has five spin-down occupied; one extra q=-1 spin-up.
# Thus the relevant sectors are (Q=0,Sz2=-5) and (Q=-1,Sz2=-4), NOT the earlier diagnostic sectors.
actualqs=[(0,-5),(-1,-4)]
sec.update({q:sector(*q) for q in actualqs})
aligned=[]
for g in [1.,10.]:
 for p0 in [pminus,pplus]:
  kk=np.pi-p0/g;vals=[solve(g,kk,q) for q in actualqs]
  aligned.append(dict(g=g,p=p0,delta=p0/g,charge_minus1_minus_neutral=vals[1][0]-vals[0][0],max_residual=max(x[1] for x in vals)))
 assert aligned[-2]['charge_minus1_minus_neutral']<0 and aligned[-1]['charge_minus1_minus_neutral']>0
print(json.dumps(dict(atom_green=G.tolist(),pstar=pstar,pnext=pnext,leading=[leading(pminus),leading(pplus)],analytic_crossing_cert=[cert(pminus),cert(pplus)],full_Fock_dim=1<<(2*N),sector_dimensions={str(k):len(v[3]) for k,v in sec.items()},controls=controls,crossing_brackets=cross,aligned_spin_sector_controls=aligned,scope="actual finite L=1 one-twist Wilson normal cell, selected-sector intermediate spectra, analytic global charge crossing for sufficiently large finite g, not full interacting tangent surface"),indent=2))
