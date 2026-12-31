"""One color-blind boson exchange on a quantum gauge triangle.
Number, spin metric, directed loop transport and chirality in the same algebra."""
import numpy as np,json,itertools as it
from scipy.sparse import csr_matrix,diags
from scipy.linalg import eigh
def compositions(N,k):
 if k==1: yield (N,);return
 for n in range(N+1):
  for rest in compositions(N-n,k-1): yield (n,)+rest
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);pauli=[sx,sy,sz]
def matter(n):
 states=list(compositions(3*n,6));ix={o:i for i,o in enumerate(states)}
 def E(i,j,a=None,b=None):
  rr=[];cc=[];vv=[]
  for k,o in enumerate(states):
   for x,y in ([(a,b)] if a is not None else [(0,0),(1,1)]):
    f=2*i+x;g=2*j+y
    if o[g]==0:continue
    o2=list(o);o2[g]-=1; amp=np.sqrt(o[g]*(o2[f]+1));o2[f]+=1
    rr.append(ix[tuple(o2)]);cc.append(k);vv.append(amp)
  return csr_matrix((vv,(rr,cc)),shape=(len(states),)*2)
 P=np.array([i for i,o in enumerate(states) if all(sum(o[2*j:2*j+2])==n for j in range(3))])
 J=[]
 for i in range(3):J.append([sum((p[a,b]*E(i,i,a,b) for a in range(2) for b in range(2)),csr_matrix((len(states),len(states))))/2 for p in pauli])
 J=[[x[P,:][:,P].toarray() for x in m] for m in J];I=np.eye(len(P))
 pairs=[sum(J[i][a]@J[j][a] for a in range(3)) for i,j in [(0,1),(1,2),(2,0)]]
 # chirality J0 dot (J1 cross J2)
 chi=sum(((1 if (a,b,c) in [(0,1,2),(1,2,0),(2,0,1)] else -1)*J[0][a]@J[1][b]@J[2][c] for a,b,c in it.permutations(range(3))))
 Hops=[E((i+1)%3,i) for i in range(3)]
 S=sum(((Hops[p[2]]@Hops[p[1]]@Hops[p[0]])[P,:][:,P].toarray() for p in it.permutations(range(3))),np.zeros_like(I))
 # 6 normal-ordered triple + 3 pair contractions per vertex + one occupation per double contraction.
 # E forward orientation determines sign of chirality; determine by exact comparison below.
 even=(6*n**3/4+9*n*n/2+3*n)*I+(6*n+6)*sum(pairs)
 errs=[np.linalg.norm(S-even-sign*12j*chi) for sign in [-1,1]]
 sign=[-1,1][np.argmin(errs)]
 assert min(errs)<1e-10
 pairerr=max(np.linalg.norm((E(i,j)@E(j,i))[P,:][:,P].toarray()-(n+n*n/2)*I-2*pairs[k]) for k,(i,j) in enumerate([(0,1),(1,2),(2,0)]))
 assert pairerr<1e-10
 # test commutator algebra, actual occupation current generator
 uerr=0
 for i,j,k,l in it.product(range(3),repeat=4):
  c=E(i,j)@E(k,l)-E(k,l)@E(i,j);goal=(E(i,l) if j==k else 0*E(i,j))-(E(k,j) if i==l else 0*E(i,j))
  v=c-goal;uerr=max(uerr,float(np.linalg.norm(v.data)))
 assert uerr<1e-9
 return dict(n=n,matter_dim=len(states),fixed_geometry_dim=len(P),pair_identity_residual=float(pairerr),u3_commutator_residual=uerr,loop_identity_residual=float(min(errs)),loop_chirality_sign=sign,chirality_norm=float(np.linalg.norm(chi,2)),ring_norm=float(np.linalg.norm(S,2))),S,pairs,chi,P,states
def gauge(n,Emax=2):
 info,S,pairs,chi,P,mstate=matter(n);q=3*n
 # Gauss: n_i+E_i−E_(i−1)=n. Determine all fluxes from E2 and site occupations.
 gs=[]
 for o in mstate:
  occ=[sum(o[2*i:2*i+2]) for i in range(3)]
  for z in range(-Emax,Emax+1):
   e0=z+n-occ[0];e1=e0+n-occ[1];e=(e0,e1,z)
   if max(map(abs,e))<=Emax:gs.append((o,e))
 gi={s:i for i,s in enumerate(gs)}
 rr=[];cc=[];vv=[]
 for j,(o,e) in enumerate(gs):
  for i in range(3):
   for a in range(2):
    src=2*i+a;dst=2*((i+1)%3)+a
    if o[src]==0 or e[i]==Emax:continue
    oo=list(o);oo[src]-=1;oo[dst]+=1;ee=list(e);ee[i]+=1
    k=gi[(tuple(oo),tuple(ee))]
    rr.extend([k,j]);cc.extend([j,k]);v=-np.sqrt(o[src]*(o[dst]+1));vv.extend([v,v])
 V=csr_matrix((vv,(rr,cc)),shape=(len(gs),)*2)
 h=np.array([sum((sum(o[2*i:2*i+2])-n)**2 for i in range(3))/2 for o,e in gs])
 ele=np.array([sum(x*x for x in e)/2 for o,e in gs])
 L={ell:np.array([gi[(mstate[p],(ell,)*3)] for p in P]) for ell in range(-Emax,Emax+1)}
 p=np.concatenate(list(L.values()));mask=np.ones(len(gs),bool);mask[p]=False
 R=diags(np.where(mask,1/np.maximum(h,1),0))
 H2=-(V@R@V);H3=V@R@V@R@V
 r2=np.linalg.norm(H2[L[0],:][:,L[0]].toarray()+3*(2*n+n*n)*np.eye(len(P))+4*sum(pairs))
 r3=np.linalg.norm(H3[L[1],:][:,L[0]].toarray()+S)
 assert r2<1e-9 and r3<1e-9
 # actual dynamical gauge model: compare low-band H with perturbative H2+H3 at nonzero electric K.
 # exact lowest sorted energies, for tiny t choose K ~ t^3 to span flux response.
 rows=[]
 if n==1:
  for t in [.01,.02,.04,.08]:
   K=t**3
   H=diags(h+K*ele)+t*V
   E=eigh(H.toarray(),eigvals_only=True,subset_by_index=(0,len(p)-1))
   He=np.diag(K*ele[p])+t*t*H2[p,:][:,p].toarray()+t**3*H3[p,:][:,p].toarray()
   EE=eigh(He,eigvals_only=True)
   rows.append(dict(t=t,K=K,max_low_energy_error=float(max(abs(E-EE))),scaled_error=float(max(abs(E-EE))/t**4),low_energy=float(E[0]),loop_split=float(E[1]-E[0])))
 info.update(gauge_dim=len(gs),gauge_low_dim=len(p),h2_residual=float(r2),h3_residual=float(r3),low_band=rows)
 return info
def ternary():
 # Single boson in 3 colors: all S3 irreps actually occur.
 d=3; states=list(compositions(3,9));ix={o:i for i,o in enumerate(states)}
 def E(i,j):
  rr=[];cc=[];vv=[]
  for k,o in enumerate(states):
   for a in range(d):
    f=d*i+a;g=d*j+a
    if o[g]==0:continue
    oo=list(o);oo[g]-=1;amp=np.sqrt(o[g]*(oo[f]+1));oo[f]+=1
    rr.append(ix[tuple(oo)]);cc.append(k);vv.append(amp)
  return csr_matrix((vv,(rr,cc)),shape=(len(states),)*2)
 labels=list(it.product(range(d),repeat=3))
 def occ(c):return tuple(int(c[i]==a) for i in range(3) for a in range(d))
 P=np.array([ix[occ(c)] for c in labels]);dim=len(P);I=np.eye(dim)
 def perm(p):
  m=np.zeros((dim,dim))
  for i,c in enumerate(labels):m[labels.index(tuple(c[j] for j in p)),i]=1
  return m
 pair=[perm(p) for p in [(1,0,2),(0,2,1),(2,1,0)]]
 C=perm((2,0,1));hops=[E((i+1)%3,i) for i in range(3)]
 S=sum(((hops[p[2]]@hops[p[1]]@hops[p[0]])[P,:][:,P].toarray() for p in it.permutations(range(3))),np.zeros((dim,dim)))
 residual=np.linalg.norm(S-(6*C+3*sum(pair)+3*I));assert residual<1e-11
 # Integer dynamical flux basis as before.
 gs=[]
 for o in states:
  n=[sum(o[3*i:3*i+3]) for i in range(3)]
  for z in range(-2,3):
   e0=z+1-n[0];e1=e0+1-n[1];e=(e0,e1,z)
   if max(map(abs,e))<=2:gs.append((o,e))
 gi={s:i for i,s in enumerate(gs)};rr=[];cc=[];vv=[]
 for j,(o,e) in enumerate(gs):
  for i in range(3):
   for a in range(3):
    src=3*i+a;dst=3*((i+1)%3)+a
    if o[src]==0 or e[i]==2:continue
    oo=list(o);oo[src]-=1;oo[dst]+=1;ee=list(e);ee[i]+=1
    k=gi[(tuple(oo),tuple(ee))];vv.extend([-np.sqrt(o[src]*(o[dst]+1))]*2);rr.extend([k,j]);cc.extend([j,k])
 V=csr_matrix((vv,(rr,cc)),shape=(len(gs),)*2)
 h=np.array([sum((sum(o[3*i:3*i+3])-1)**2 for i in range(3))/2 for o,e in gs])
 R=diags(np.where(h>0,1/np.maximum(h,1),0));H3=V@R@V@R@V
 A=np.array([gi[(states[p],(0,0,0))] for p in P]);B=np.array([gi[(states[p],(1,1,1))] for p in P]);gerr=np.linalg.norm(H3[B,:][:,A].toarray()+S);assert gerr<1e-11
 val=np.linalg.eigvals(S);target=np.array([18]*10+[0]+[3j*np.sqrt(3)]*8+[-3j*np.sqrt(3)]*8)
 counts=[int(sum(abs(val-z)<1e-9)) for z in [18,0,3j*np.sqrt(3),-3j*np.sqrt(3)]]
 assert counts==[10,1,8,8]
 return dict(matter_dim=len(states),fixed_color_dim=dim,gauge_dim=len(gs),loop_identity_residual=float(residual),actual_gauge_loop_residual=float(gerr),ring_eigenvalues=['18','0','+3i sqrt(3)','-3i sqrt(3)'],multiplicities=counts)
out=dict(binary_colors=[gauge(n) for n in (1,2)],ternary_colors=ternary())
print(json.dumps(out,indent=2))
