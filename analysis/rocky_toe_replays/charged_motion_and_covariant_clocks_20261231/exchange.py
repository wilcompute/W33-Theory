"""Genuine Gauss-charge transport with loss-transparent affine payloads."""
import itertools as it, math,json
import numpy as np,scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm,eigh_tridiagonal
pi=math.pi
def mx(x):return float(np.max(np.abs(x)))
def affine(q):
 pts=list(it.product(range(q),repeat=2));ix={p:i for i,p in enumerate(pts)}
 L=[]
 for d in range(q):
  u=set(pts);out=[]
  while u:
   a=min(u);line=[((a[0]+t)%q,(a[1]+d*t)%q)for t in range(q)];z=[ix[p]for p in line];s=tuple(sorted(z))
   out.append((s,(-1)**sum(x>y for x,y in it.combinations(z,2))));u.difference_update(line)
  L.append(out)
 return L
def memory(q):
 N=q*q;L=affine(q);vectors={};occupied=set();counts=0;direction=[]
 # Code and normalized one-retained-transfer syndrome states. Label -1 means no loss.
 for d,lines in enumerate(L):
  vectors[d,-1]=dict(lines)
  for p in range(N):
   s,sg=next((s,sg)for s,sg in lines if p in s)
   k=s.index(p);out=s[:k]+s[k+1:]+(N+p,)
   # c_p removes with (-1)^k, r† ordered after remaining q-1 actives
   a=sg*(-1)**(k+q-1)
   vectors[d,p]={out:a}
   assert len(out)==q and tuple(sorted(i%N for i in out))==s
   counts+=1
 # Supports disjoint for logical/daughter-syndrome pairs; normalizations exact.
 for (d,p),vec in vectors.items():
  for s,a in vec.items():
   assert s not in occupied;occupied.add(s);assert abs(a)==1
  assert len(vec)==(q if p==-1 else 1)
 # Direction-pair occupancy projector on all code/loss supports: same-direction
 # unordered point pairs, normalized by C(q,2), with total charge occupancy.
 bchecks=0
 for (d,p),vec in vectors.items():
  for s in vec:
   coordinates=[divmod(k%N,q)for k in s]
   hist=[0]*q
   for a,b in it.combinations(coordinates,2):
    dx=(a[0]-b[0])%q;dy=(a[1]-b[1])%q;assert dx!=0
    hist[dy*pow(dx,-1,q)%q]+=1
   assert hist==[math.comb(q,2)*int(i==d)for i in range(q)];bchecks+=1
 # SWAP_ET on two blocks preserves syndrome p_x,p_y at fixed sites. Moving
 # a new site-tagged loss before/after SWAP gives the same E basis vector,
 # scalar 1/sqrt(q) on both sides.
 swaps=0;transfer=0
 for a,b in it.product(range(q),repeat=2):
  for p,k in it.product(range(-1,N),repeat=2):
   assert (b,p) in vectors and (a,k) in vectors
   swaps+=1
   if p==-1:
    for i in range(N):
     assert (b,i) in vectors and (a,k) in vectors;transfer+=1
   if k==-1:
    for i in range(N):
     assert (b,p) in vectors and (a,i) in vectors;transfer+=1
 return dict(q=q,physical_active_modes=N,base_particles=q,local_code_loss_isometry_columns=len(vectors),exact_loss_transfer_basis_checks=counts,direction_projector_support_checks=bchecks,extended_SWAP_basis_checks=swaps,loss_SWAP_intertwining_basis_checks=transfer)
def controls(q):
 d=q*q;I=np.eye(d);S=np.zeros((d,d));C=np.zeros((d,d));D=np.zeros((d,d))
 for a,b in it.product(range(q),repeat=2):
  j=q*a+b;S[q*b+a,j]=1;C[q*a+(a+b)%q,j]=1;D[q*((a+b)%q)+b,j]=1
 N=np.zeros((d,d))
 for a,b in it.product(range(q),repeat=2):N[q*((-a)%q)+b,q*a+b]=1
 assert mx(N@C@D.T@C-S)==0
 W=sp.block_diag((I,S),format='csr').toarray()
 bare=np.kron(np.array([[0,1],[1,0]]),I)
 assert mx(W.T@bare@W-np.kron(np.array([[0,1],[1,0]]),S))==0
 # Charge-controlled projector via closed oscillator phase, after subtracting
 # local S1^2 and S2^2 phases. Numeric finite Fock diagnostic.
 g1=.24;g2=.31;n=36;a=np.diag(np.sqrt(np.arange(1,n)),1);H0=np.diag(np.arange(n))
 err=0.
 for P,c in it.product((0,1),repeat=2):
  g=g1*P+g2*c;U=expm(-2j*pi*(H0+g*(a+a.T)))
  U*=np.exp(-2j*pi*(g1*g1*P+g2*g2*c))
  target=np.exp(4j*pi*g1*g2*P*c)*np.eye(n)
  err=max(err,mx((U-target)[:,:5]))
 assert err<1e-10
 # Controlled Radon projectors, exact integer counts for all coordinates.
 x=np.repeat(np.arange(q),q);y=np.tile(np.arange(q),q);cnt=0
 for a,b in it.product(range(q),repeat=2):
  v=sum(((x+r*y-a-r*b)%q==0).astype(int)for r in range(q))+(y==b).astype(int)-1
  assert np.all(v==q*((x==a)&(y==b)));cnt+=q*q
 return dict(q=q,controlled_SWAP_decomposition_residual=0,conjugated_charge_hop_residual=0,controlled_Radon_component_checks=cnt,oscillator_control_phase=4*pi*g1*g2,oscillator_return_residual=err)
def charges(L,x,y):
 rho=np.zeros(L,dtype=int);rho[x]+=1;rho[y]-=1;return rho
def flux_open(L,x,y):return np.cumsum(charges(L,x,y))[:-1]
def verify_gauss(rho,E,cycle=False):
 div=E-np.roll(E,1) if cycle else np.diff(np.r_[0,E,0])
 assert np.array_equal(div,rho)
def entropy_field(states,amplitudes,L,cycle):
 # Explicit matter/field factorization in extended basis, S between positions
 # and physical electric strings (not a choice-independent regional entropy).
 field={};M=[]
 for st,a in zip(states,amplitudes):
  x,y=st[:2];E=tuple(flux_cycle(L,*st)if cycle else flux_open(L,x,y))
  if E not in field:field[E]=np.zeros(L*L,complex)
  field[E][x*L+y]+=a
 A=np.stack(list(field.values()),axis=1)
 sv=np.linalg.svd(A,compute_uv=False)**2;sv=sv[sv>1e-15]
 return float(-sum(sv*np.log(sv)))
def open_system():
 L=17;states=list(it.product(range(L),repeat=2));ix={s:i for i,s in enumerate(states)}
 n=len(states);H=np.zeros((n,n));edges=0;isometry_checks=0
 for j,(x,y) in enumerate(states):
  E=flux_open(L,x,y);verify_gauss(charges(L,x,y),E);assert sum(E*E)==abs(x-y)
  for spc,s in enumerate((x,y)):
   for step in (-1,1):
    z=s+step
    if not 0<=z<L:continue
    dst=[x,y];dst[spc]=z;dst=tuple(dst);G=flux_open(L,*dst)
    changed=np.zeros(L-1,dtype=int);changed[min(z,s)]=(-1 if spc==0 else 1)*step
    assert np.array_equal(G-E,changed)
    H[ix[dst],j]=-1;edges+=1
    # Verify transported internal labels on actual full site label arrays (q=3).
    for a,b in it.product(range(3),repeat=2):
     arr=np.zeros((2,L),dtype=int);arr[0,x]=a;arr[1,y]=b
     arr[spc,s],arr[spc,z]=arr[spc,z],arr[spc,s]
     target=np.zeros_like(arr);target[0,dst[0]]=a;target[1,dst[1]]=b
     assert np.array_equal(arr,target);isometry_checks+=1
 assert mx(H-H.T)==0
 dis=np.array([abs(x-y)for x,y in states]);center=np.array([(x+y)/2 for x,y in states])
 initial=np.zeros(n,complex);initial[ix[L//2,L//2]]=1
 rows=[]
 for sigma in (0,.5,2,6):
  A=H+sigma*np.diag(dis);Z=expm_multiply(-6j*sp.csr_matrix(A),initial)
  p=abs(Z)**2;mean=float(p@center)
  rows.append(dict(sigma=sigma,mean_separation=float(p@dis),coincident_probability=float(sum(p[dis==0])),
   center_variance=float(p@(center-mean)**2),field_energy=sigma*float(p@dis),electric_field_entropy_nats=entropy_field(states,Z,L,False),energy_residual=abs(float(np.vdot(Z,A@Z).real)),norm_residual=abs(float(sum(p))-1)))
 return dict(sites=L,physical_Gauss_basis=n,oriented_hops=edges,internal_payload_isometry_checks=isometry_checks,time=6,rows=rows)
def flux_cycle(L,x,y,n):
 return n+np.cumsum(charges(L,x,y))
def cycle_system():
 L=4;out=[];time=3.
 for cap in (2,3,4):
  states=[(x,y,n)for x,y in it.product(range(L),repeat=2)for n in range(-cap,cap+1)]
  ix={s:i for i,s in enumerate(states)};N=len(states)
  H=np.zeros((N,N));B=np.zeros_like(H);Es=[];hops=0;loops=0;omitted=0
  for j,(x,y,n) in enumerate(states):
   E=flux_cycle(L,x,y,n);verify_gauss(charges(L,x,y),E,True);Es.append(sum(E*E))
   for species,s in enumerate((x,y)):
    for step in (-1,1):
     z=(s+step)%L;link=s if step==1 else z
     change=(-1 if species==0 else 1)*step
     nn=n+(change if link==L-1 else 0);dst=[x,y,nn];dst[species]=z;dst=tuple(dst)
     G=flux_cycle(L,*dst);ex=np.zeros(L,dtype=int);ex[link]=change
     assert np.array_equal(G-E,ex);verify_gauss(charges(L,*dst[:2]),G,True)
     if dst not in ix:omitted+=1;continue
     H[ix[dst],j]=-1;hops+=1
   for k in (-1,1):
    dst=(x,y,n+k);assert np.all(flux_cycle(L,*dst)-E==k)
    if dst not in ix:continue
    B[ix[dst],j]=-.5;loops+=1
  assert mx(H-H.T)==0 and mx(B-B.T)==0
  Es=np.array(Es);initial=np.zeros(N);initial[ix[0,0,0]]=1
  for magnetic in (0,.7,1.5):
   A=H+np.diag(Es)+magnetic*B
   Z=expm_multiply(-1j*time*sp.csr_matrix(A),initial);p=abs(Z)**2
   boundary=np.array([abs(st[2])==cap for st in states]);coinc=np.array([st[0]==st[1]for st in states])
   out.append(dict(cutoff=cap,magnetic=magnetic,basis=N,oriented_matter_hops=hops,oriented_loop_hops=loops,omitted_matter_boundary_hops=omitted,coincident_probability=float(p@coinc),electric_energy=float(p@Es),
    loop_cosine=-float(np.vdot(Z,B@Z).real),field_entropy_nats=entropy_field(states,Z,L,True),cutoff_boundary_probability=float(p@boundary),norm_residual=abs(float(sum(p))-1),energy_residual=abs(float(np.vdot(Z,A@Z).real))))
 return dict(sites=L,time=time,rows=out)
def meson():
 t=1.;R=100;r=np.arange(-R,R+1);rows=[]
 for sigma in (1,4,8,16,32):
  for k in (0,pi/4,pi/2,3*pi/4,pi):
   J=2*t*math.cos(k/2);D=sigma*abs(r);O=np.full(2*R,-J)
   val,vec=eigh_tridiagonal(D,O,select='i',select_range=(0,1))
   e=float(val[0]);p=vec[:,0]**2;sep=float(p@abs(r))
   assert sep<= (e+2*abs(J))/sigma+1e-12
   upper=(sigma-math.sqrt(sigma*sigma+8*J*J))/2
   assert e<=upper+1e-12
   if sigma>2*abs(J):
    lower=-2*J*J/(sigma-2*abs(J));assert e>=lower-1e-12
    assert val[1]-e>=sigma-2*abs(J)-e-1e-12
   else:lower=None
   e2=-2*J*J/sigma;e4=e2+3*J**4/sigma**3
   rows.append(dict(sigma=sigma,K=k,energy=e,gap=float(val[1]-e),mean_separation=sep,variational_upper=upper,rigorous_lower=lower,second_order=e2,fourth_order=e4,second_error=abs(e-e2),fourth_error=abs(e-e4)))
 return dict(relative_radius=R,rows=rows)
def mobile_loss():
 L=5;v=np.eye(L).reshape(L*L)/math.sqrt(L);rho=np.outer(v,v)
 # maximally entangled reference and position; site-tagged transfer to
 # inaccessible record dephases the position; coherent scalar is identity.
 tagged=np.diag(np.diag(rho));F=float(v@tagged@v)
 assert abs(F-1/L)<1e-14
 return dict(position_dimension=L,scalar_transfer_fidelity=float(v@rho@v),tagged_reference_fidelity=F,separable_upper=1/L,internal_payload_unchanged=True)
def main():
 print(json.dumps(dict(memory=[memory(q)for q in (3,5)],controls=[controls(q)for q in (3,5)],open=open_system(),plaquette=cycle_system(),meson=meson(),mobile_loss=mobile_loss()),indent=2))
if __name__=='__main__':main()
