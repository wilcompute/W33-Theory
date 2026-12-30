"""Uniform finite-R spectral concentration of dressed Wilson mirror modes.
Actual 10-mode sextic atom + 2 spinful spectator modes is an independently tested local comparator.
"""
import numpy as np
import scipy.sparse as sp
import json,itertools,math
q=np.array([-9,-5,-1,7,8]); assert q.sum()==sum(q**3)==0
def car(n):
 N=1<<n;s=np.arange(N);bits=(s[:,None]>>np.arange(n))&1
 c=[]
 for j in range(n):
  cols=s[bits[:,j]==1]; rows=cols^(1<<j)
  signs=np.array([(-1)**int(x&((1<<j)-1)).bit_count() for x in cols])
  c.append(sp.csr_matrix((signs,(rows,cols)),shape=(N,N),dtype=complex))
 return c,bits
c,bits=car(10);N=len(bits);Q=bits@np.repeat(q,2);parity=bits.sum(1)%2
def singlet(i,j):return c[2*i]@c[2*j+1]-c[2*i+1]@c[2*j]
def pair(i):return c[2*i+1]@c[2*i]
def hop(i,j):return sum(c[2*i+k].conj().T@c[2*j+k] for k in range(2))
O=[singlet(0,1)@pair(3),hop(3,0)@pair(4),pair(2).conj().T@singlet(0,3),pair(1).conj().T@singlet(0,2),pair(2)@singlet(1,3)]
HA=sp.diags(2.*Q.astype(float)**2)+sum(o+o.conj().T for o in O)+1j*sp.diags(bits[:,8]+bits[:,9]-1)@(O[0]-O[0].conj().T)
def blocks(H,Q,par):
 out=[]
 for ch in sorted(set(Q)):
  for p in [0,1]:
   ix=np.flatnonzero((Q==ch)&(par==p))
   if len(ix):
    vals,V=np.linalg.eigh(H[ix][:,ix].toarray());out.append((ix,vals,V))
 return out
ab=blocks(HA,Q,parity);levels=np.sort(np.concatenate([b[1] for b in ab]));E0=levels[0];delta=levels[1]-E0
assert abs(delta-(2*np.sqrt(2)-2))<1e-10
psi=np.zeros(N,complex);inv=sp.lil_matrix((N,N),dtype=complex)
for ix,ev,V in ab:
 if abs(ev[0]-E0)<1e-10:psi[ix]=V[:,0]
 d=ev-E0;z=np.zeros(len(d));z[d>1e-9]=1/d[d>1e-9]
 inv[np.ix_(ix,ix)]=(V*z)@V.conj().T
inv=inv.tocsr();P=sp.csr_matrix(np.outer(psi,psi.conj()));Id=sp.eye(N,format='csr');Pe=Id-P
A=HA-E0*Id
X=[];res=[];norms=[]
for j in range(10):
 b=c[j].conj().T
 x=(inv@b@P-P@b@inv).tocsr()
 r=Pe@b@Pe
 assert np.linalg.norm((A@x-x@A-(b-r)).toarray())<1e-10
 # compression inequality {r,r†}≤Q_e identity with positive explicit difference
 AA=(Pe-r@r.conj().T-r.conj().T@r)
 BB=Pe@(b@P@b.conj().T+b.conj().T@P@b)@Pe
 assert np.linalg.norm((AA-BB).toarray())<1e-11
 nx=max(np.linalg.norm(inv@b@psi),np.linalg.norm(inv@b.conj().T@psi))
 assert nx<=1/delta+1e-10
 X.append(x);norms.append(float(nx));res.append(float(np.linalg.norm((A@x-x@A-b+r).toarray())))
# Wilson mode and uniform bound
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]);pa=[sx,sy,sz]
B1=60.;B2=15.;touch=B1+2*B2;overlap=25;chi=math.sqrt(2*overlap)*2*touch
def pqbound(R):
 den=R*delta-B1-2*B2
 return min(1,2*(B1+math.sqrt(2)*B2)/den) if den>0 else 1.
def tailbound(g,epsilon,R,eta):
 rr=abs(g)*(pqbound(R)+(chi+math.sqrt(2)*abs(epsilon))/(R*delta))
 return min(1,(rr/eta+math.sqrt(2)*abs(g)/(R*delta))**2)
rng=np.random.default_rng(13147);pchecks=0;err=0.;tr=[]
for L in [2,4,8,32]:
 for p in list(itertools.product([0,np.pi],repeat=3))+list(rng.uniform(-np.pi,np.pi,(50,3))):
  M=sum(1-np.cos(p));m=np.sin(p);h=sum(a*b for a,b in zip(pa,m));ev,U=np.linalg.eigh(h)
  f=M**np.arange(L,dtype=float);f/=np.linalg.norm(f)
  block=np.diag(np.full(L,M))+np.diag(np.full(L-1,-1.),-1)
  H=np.block([[np.kron(np.eye(L),h),np.kron(block,np.eye(2))],[np.kron(block.T,np.eye(2)), -np.kron(np.eye(L),h)]])
  g=M*f[-1]
  for e,u in zip(ev,U.T):
   d=np.r_[np.kron(f,u),np.zeros(2*L)]
   b=np.zeros(4*L,complex); b[-2:]=u
   er=np.linalg.norm(H@d-e*d-g*b);assert er<2e-13;err=max(err,er);pchecks+=1
  if all(a in (0,np.pi) for a in p):
   tr.append(dict(L=L,TRIM=[int(a>0) for a in p],M=M,g=g,tail_bounds={str(R):tailbound(g,0,R,.1) for R in [1e4,1e5,1e6]}))
# Exact local full many-body comparator, atom first (10 bits), free pair last (2 bits).
# Coupling selected flavor -1, both spin components, not the full spatial slab.
cc,b12=car(12);Q12=b12@np.r_[np.repeat(q,2),[-1,-1]];par12=b12.sum(1)%2
A12=sp.kron(sp.eye(4),A,format='csr');PT=sp.kron(sp.eye(4),Pe,format='csr')
T=sum(cc[j].conj().T@cc[10+j-4]+cc[10+j-4].conj().T@cc[j] for j in [4,5])
Xd=sp.kron(sp.eye(4),X[4],format='csr')
dd=cc[10].conj().T;bb=cc[4].conj().T
assert np.linalg.norm((dd@Xd+Xd@dd).data)<1e-11
assert np.linalg.norm((dd.conj().T@Xd+Xd@dd.conj().T).data)<1e-11
def signed(op,psi,E,bs):
 vals=[];ws=[]
 for side,O2 in [(1,op),(-1,op.conj().T)]:
  v=O2@psi
  for ix,ev,V in bs:
   if np.linalg.norm(v[ix])<1e-15:continue
   vals.extend(side*(ev-E));ws.extend(abs(V.conj().T@v[ix])**2)
 return np.asarray(vals),np.asarray(ws)
out=[]
for g in [np.sqrt(3),np.sqrt(15),np.sqrt(35)]:
 for R in [1.,3.,10.,30.,100.,300.,1000.,3000.]:
  H=R*A12+g*T; bs=blocks(H,Q12,par12)
  ix,ev,V=min(bs,key=lambda a:a[1][0]);E=ev[0];psi12=np.zeros(4096,complex);psi12[ix]=V[:,0]
  p=float(np.vdot(psi12,PT@psi12).real)
  D=dd-g/R*Xd
  zz,w=signed(dd,psi12,E,bs);zD,wD=signed(D,psi12,E,bs);zb,wb=signed(bb,psi12,E,bs)
  # sum rules and exact residual for dressed probe
  assert abs(w.sum()-1)<1e-11
  assert abs(np.dot(zz**2,w)-g*g)<1e-7
  assert abs(wb.sum()-1)<1e-11
  md=float(np.dot(zD**2,wD))
  def normrho(O2):return np.sqrt(np.linalg.norm(O2@psi12)**2+np.linalg.norm(O2.conj().T@psi12)**2)
  r=H@D-D@H
  assert abs(md-normrho(r)**2)<1e-6
  # tighter local bounds: only two spin hopping terms; ||V||≤2g, no neighbor overlap.
  Bg=2*g;den=R*delta-Bg;pb=min(1,2*Bg/den)**2 if den>0 else 1.
  assert p<=pb+1e-10
  momBound=g*(np.sqrt(pb)+2*Bg*norms[4]*np.sqrt(2)/R)
  assert np.sqrt(md)<=momBound+1e-7
  eta=.1
  tail=float(w[abs(zz)>=eta].sum());bound=min(1,(momBound/eta+np.sqrt(2)*g*norms[4]/R)**2)
  assert tail<=bound+1e-10
  # exact spectral-transfer identity at second/fourth moments; matrix EOM also checks all transitions together.
  assert abs(np.dot(zz**4,w)-g*g*np.dot(zb**2,wb))<1e-3*max(1,g*g*np.dot(zb**2,wb))
  # Robust sum-rule relation on bins with a common finite tolerance.
  transfer=0.
  for cutoff in [.01,.1,1.,10.,100.]:
   t1=float(np.dot(zz[abs(zz)>=cutoff]**2,w[abs(zz)>=cutoff]))
   t2=float(g*g*wb[abs(zb)>=cutoff].sum())
   transfer=max(transfer,abs(t1-t2))
  assert transfer<1e-5
  out.append(dict(transfer_residual=transfer,R=R,g=float(g),p_exc=p,p_bound=pb,bare_variance=float(np.dot(zz**2,w)),
   dressed_variance=md,dressed_norm=float(wD.sum()),dressed_variance_bound=momBound**2,tail_eta=eta,
   bare_tail=tail,bare_tail_bound=bound,ground_energy=float(E),
   smallest_visible_abs=float(np.min(abs(zz[w>1e-9])))))
print(json.dumps(dict(atomic_gap=float(delta),atomic_inverse_norms=norms,atomic_identity_max_residual=max(res),
 wilson_checks=pchecks,wilson_residual=err,TRIM=tr,constants=dict(B1=B1,B2=B2,touch=touch,overlap=overlap,chi=chi),
 many_body_comparator=out),indent=2))
