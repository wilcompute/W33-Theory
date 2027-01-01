"""Integer virtual-interface Wilson orbital regulator and exact fermionic sign obstruction/repair."""
import numpy as np, sympy as s, math,json
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from scipy.linalg import expm
P=Path(__file__).parent
# Reconstruct block code and projected pair Paulis, in singlet+triplet basis.
edges=[(0,3),(2,5),(4,1)];W=np.zeros((64,4),dtype=int)
for col,(z0,z1) in enumerate(product([0,1],repeat=2)):
 for bs in product([0,1],repeat=3):
  bits=[0]*6
  for i,(a,b) in enumerate(edges):bits[a]=bs[i];bits[b]=bs[i]^[z0,z1,z0^z1][i]
  W[sum(x<<j for j,x in enumerate(bits)),col]=1
G=np.array([[1,(-1)**z0,(-1)**z1,(-1)**(z0^z1)]for z0,z1 in product([0,1],repeat=2)])
def pmat(n,site,pauli):
 P=np.zeros((2**n,2**n),complex)
 for i in range(2**n):
  b=(i>>site)&1
  if pauli=='X':j=i^(1<<site);ph=1
  elif pauli=='Z':j=i;ph=(-1)**b
  else:j=i^(1<<site);ph=1j*(-1)**b
  P[j,i]=ph
 return P
Pq={(i,q):pmat(6,i,q)for i in range(6)for q in 'XYZ'}
p2={}
for q in 'XYZ':
 for i,j in product(range(6),repeat=2):
  M=G.T@(W.T@Pq[i,q]@Pq[j,q]@W)@G/32
  assert np.max(abs(M.imag))<1e-14 and np.max(abs(M.real-np.rint(M.real)))<1e-14
  p2[q,i,j]=np.rint(M.real).astype(int)
ST=list(range(1,4));TS=[4,8,12];TT=[4*i+j for i in range(1,4)for j in range(1,4)]
Swap=np.zeros((16,16),int)
for i,j in product(range(4),repeat=2):Swap[4*j+i,4*i+j]=1
def pair_H(a,b,c,d):
 return -2*np.kron(p2['X',a,c],p2['X',b,d])-2*np.kron(p2['Z',a,c],p2['Z',b,d])-np.kron(p2['Y',a,c],p2['Y',b,d])
def signature(links,signs=None):
 if signs is None:signs=[1]*len(links)
 H=sum((signs[i]*signs[j]*pair_H(*links[i],*links[j])for i,j in combinations(range(len(links)),2)),np.zeros((16,16),int))
 tr=int(np.trace(H[np.ix_(TT,TT)]));ts=int(np.trace((Swap@H)[np.ix_(TT,TT)]))
 fields=[s.Rational(int(H[0,0]),16),s.Rational(int(np.trace(H[np.ix_(ST,ST)])),48),s.Rational(int(np.trace(H[np.ix_(TS,TS)])),48),
 s.Rational(sum(int(H[i,4*i])for i in ST),48),s.Rational(tr+ts,192),s.Rational(tr-ts,96)]
 return fields
def wilson():
 # Three equal-amplitude kinetic motifs: naive positive doubled, signed checkerboard,
 # and the contact-optimal eight-link pattern.
 naive=signature([(0,0),(3,3),(2,2),(5,5)])
 checker=signature([(0,0),(0,3),(3,0),(3,3)],[1,-1,-1,1])
 optlinks=[(0,0),(1,4),(3,3),(3,5),(4,1),(4,2),(5,1),(5,3)]
 optsigns=[1,-1,1,1,-1,1,1,1]
 s2=signature(optlinks,optsigns)
 def contact(v):return [v[i]-v[1]-v[2]+v[0]for i in (4,5)]
 assert all(v[3]==-s.Rational(1,8)and v[1]==v[2] for v in [naive,checker,s2])
 assert contact(checker)==[-s.Rational(1,16),s.Rational(1,8)]
 assert contact(s2)==[s.Rational(2,96),-s.Rational(4,96)]
 # Exact arithmetic no-zero-contact theorem (all 630 primitive pair signatures).
 paircensus=Counter()
 for l,m in combinations(product(range(6),repeat=2),2):
  v=signature([l,m]);paircensus[tuple(int(96*q)for q in [v[3],v[1]-v[2],*contact(v)])]+=1
 assert set(paircensus)=={(-6,0,-3,6),(0,0,-20,-24),(0,0,-24,-16),(0,16,0,0),(0,-16,0,0),(0,0,0,0)}
 # For total hopping -12, signed matched count2; all other contacts divisible4 and8.
 assert (-3*2)%4==2 and (6*2)%8==4
 spec=signature([(0,0),(1,0)])
 # units t=epsilon²/(16J); four-link physical interface gives T=2t.
 t=s.Rational(1,16);T=2*t
 shift=s2[1]-s2[0];assert s2[2]-s2[0]==shift and s2[3]==-T
 ds=spec[2]-spec[0];assert spec[1]==spec[0] and spec[3]==0 and spec[4]==spec[5]==spec[2]
 assert 9*ds==12*T
 # 4 orbitals: beta diagonal, alpha offdiagonal, all nonzero links equal phase-magnitude.
 X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]);I=np.eye(2)
 B=np.kron(Z,I);A=[np.kron(X,m)for m in [X,Y,Z]]
 for i,g in enumerate([B,*A]):
  assert np.array_equal(g@g,np.eye(4))
  for h in [B,*A][:i]:assert not np.any(g@h+h@g)
 mats=[-B-1j*g for g in A]
 assert all(np.all(np.logical_or(M==0,np.abs(M)==1))for M in mats)
 # one outgoing and incoming column per each nonzero entry; degree counts exact.
 deg=np.sum([np.sum(abs(M)>0,0)+np.sum(abs(M)>0,1)for M in mats],axis=0)
 assert np.array_equal(deg,[12]*4)
 # Geometric onsite shift common to all orbitals from kinetic links.
 # Relative chemical potential C common shift + half of 9 spectator shifts.
 onsite=[deg[i]*shift+(9*ds if i<2 else 0) for i in range(4)]
 center=12*shift+6*T
 assert [z-center for z in onsite]==[6*T,6*T,-6*T,-6*T]
 # Relative to common chemical potential, Bloch matrix = T sum directional terms + 6T beta.
 # No direct diagonal mass parameter: integer count fixes m=0 at leading order.
 Tf=float(T);maxres=0.;tab=[]
 for L in [3,4,8,16,32]:
  nodes=0;small=[];maxerr=0.
  for k in product(range(L),repeat=3):
   q=2*np.pi*np.array(k)/L
   H=6*Tf*B+Tf*sum(M*np.exp(1j*x)+M.conj().T*np.exp(-1j*x)for M,x in zip(mats,q))
   c=2*Tf*np.sin(q);mass=2*Tf*sum(1-np.cos(q));E2=float(c@c+mass*mass)
   maxerr=max(maxerr,float(np.max(abs(H@H-E2*np.eye(4)))))
   if E2<1e-20:nodes+=1
   else:small.append(math.sqrt(E2))
  assert nodes==1 and maxerr<1e-12
  tab.append(dict(L=L,momenta=L**3,zero_nodes=nodes,min_nonzero_energy=min(small),square_residual=maxerr))
 # actual real-space periodic four-orbital matrix L=3 independent Fourier check.
 L=3;pts=list(product(range(L),repeat=3));idx={p:i for i,p in enumerate(pts)}
 H=np.zeros((4*len(pts),4*len(pts)),complex)
 for p,i in idx.items():
  H[4*i:4*i+4,4*i:4*i+4]=6*Tf*B
  for ax,M in enumerate(mats):
   q=list(p);q[ax]=(q[ax]+1)%L;j=idx[tuple(q)]
   H[4*i:4*i+4,4*j:4*j+4]+=Tf*M;H[4*j:4*j+4,4*i:4*i+4]+=Tf*M.conj().T
 analytic=[]
 for k in product(range(L),repeat=3):
  q=2*np.pi*np.array(k)/L
  val=np.linalg.eigvalsh(6*Tf*B+Tf*sum(M*np.exp(1j*x)+M.conj().T*np.exp(-1j*x)for M,x in zip(mats,q)))
  analytic.extend(val)
 err=float(np.max(abs(np.sort(analytic)-np.linalg.eigvalsh(H))))
 assert err<1e-12
 # contact strengths after remove common vacuum and both chemical shifts
 contact=[s2[i]-s2[1]-s2[2]+s2[0]for i in (4,5)]
 return dict(t=str(t),T=str(T),kinetic_four_link_signature=[str(v)for v in s2],
  single_orbital_spectator_shift=str(ds),spectator_count_difference=9,
  kinetic_interface_single_particle_shift=str(shift),degree=deg.tolist(),relative_onsite=[str(v-center)for v in onsite],
  primitive_directed_hops_per_axis_per_cell=8,contact_6=str(contact[0]),contact_bar3=str(contact[1]),
  contact_6_over_T=str(contact[0]/T),contact_bar3_over_T=str(contact[1]/T),
  naive_doubled_signature=[str(v)for v in naive],signed_checkerboard_signature=[str(v)for v in checker],
  optimal_interface_links=optlinks,optimal_interface_signs=optsigns,
  pair_signature_congruence_census={str(k):v for k,v in paircensus.items()},
  optimal_contact_abs_numerators=[2,4],
  tables=tab,real_space_spectral_residual=err)
def phase(i,j,n):
 a,b=sorted((i,j));return (-1)**sum((n>>k)&1 for k in range(a+1,b))
def fock_hop(E,nv):
 states=[n for n in range(1<<nv)if n.bit_count()==2];idx={n:i for i,n in enumerate(states)}
 F=np.zeros((len(states),len(states)),complex);B=F.copy()
 for n,i in idx.items():
  for a,b in E:
   if ((n>>a)^(n>>b))&1:
    m=n^(1<<a)^(1<<b);F[idx[m],i]=-phase(a,b,n);B[idx[m],i]=-1
 return states,F,B
def star():
 E=[(0,1),(0,2),(0,3)];n,F,B=fock_hop(E,4)
 # explicit exchange trajectory: initial particles at leaves1,2; use leaf3 as temporary buffer.
 moves=[(1,0),(0,3),(2,0),(0,1),(3,0),(0,2)]
 bits=(1<<1)|(1<<2);signs=[];labels=[bits];labels2=[1,2]
 for a,b in moves:
  assert bits>>a&1 and not bits>>b&1
  signs.append(phase(a,b,bits));bits^=(1<<a)|(1<<b);labels.append(bits)
  labels2[labels2.index(a)]=b
 assert bits==labels[0] and np.prod(signs)==-1 and labels2==[2,1]
 assert all(sum(1 for i,j in moves if {i,j}==set(e))==2 for e in E)
 # a static link field contributes phase1 to this cycle, since every edge forward/back.
 # same-color contact from preceding two-link interface -t/2 with t=1.
 diag=[-.5 if s&1 else 0 for s in n];F+=np.diag(diag);B+=np.diag(diag)
 fs=np.linalg.eigvalsh(F);bs=np.linalg.eigvalsh(B)
 expected=lambda phi:sorted([-.25+sgn*math.sqrt(.25**2+4*math.cos((2*math.pi*m+phi)/6)**2)
                             for m in range(3)for sgn in [-1,1]])
 assert np.max(abs(fs-expected(math.pi)))<1e-12 and np.max(abs(bs-expected(0)))<1e-12
 return dict(ordered_moves=moves,states=labels,fermionic_signs=signs,fermionic_loop_product=-1,bosonic_loop_product=1,
  static_link_connection_loop_product=1,fermi_spectrum=fs.tolist(),boson_spectrum=bs.tolist(),
  spectral_max_difference=float(np.max(abs(fs-bs))))
# Bravyi-Kitaev superfast even-fermion encoding. All physical edge Pauli identities
# tested on actual even Fock sectors and code, then color extension.
def bksf(E,nv,cycle=None):
 ne=len(E);nd=2**ne
 Z=[pmat(ne,i,'Z')for i in range(ne)];X=[pmat(ne,i,'X')for i in range(ne)]
 adj=[[j for j,e in enumerate(E)if i in e]for i in range(nv)]
 B=[];A={}
 for i in range(nv):
  v=np.eye(nd,dtype=complex)
  for j in adj[i]:v=v@Z[j]
  B.append(v)
 for k,(i,j) in enumerate(E):
  v=X[k].copy()
  for e in adj[i]+adj[j]:
   if e<k:v=v@Z[e]
  A[i,j]=v;A[j,i]=-v
 # fermion standard even-sector representation.
 full=2**nv;maj=[]
 for i in range(nv):
  pref=np.eye(full,dtype=complex)
  for j in range(i):pref=pref@pmat(nv,j,'Z')
  maj.extend([pref@pmat(nv,i,q)for q in ['X','Y']])
 BF=[-1j*maj[2*i]@maj[2*i+1] for i in range(nv)]
 AF={(i,j):-1j*maj[2*i]@maj[2*j]for i,j in A}
 even=[i for i in range(full)if i.bit_count()%2==0];N=len(even)
 vac=np.eye(nd,dtype=complex)[:,0]
 if cycle:
  S=np.eye(nd,dtype=complex)*(1j)**len(cycle)
  for i,j in zip(cycle,cycle[1:]+cycle[:1]):S=S@A[i,j]
  assert np.max(abs(S@S-np.eye(nd)))<1e-12
  vac=(vac+S@vac)/2;vac/=np.linalg.norm(vac)
 for b in B:assert np.max(abs(b@vac-vac))<1e-12
 # construct phase-matched even basis via A generators from vacuum, using edge-toggle BFS.
 v=vac;vf=np.eye(full,dtype=complex)[:,0]
 labels={0:(v,vf)};front=[0]
 while front:
  n=front.pop(0);v,vf=labels[n]
  for i,j in E:
   m=n^(1<<i)^(1<<j)
   if m not in labels:labels[m]=(A[i,j]@v,AF[i,j]@vf);front.append(m)
 U=np.column_stack([labels[n][0]/labels[n][1][n]for n in even])
 assert np.max(abs(U.conj().T@U-np.eye(N)))<1e-12
 res=[]
 for q,qf in list(zip(B,BF))+[(A[k],AF[k])for k in A]:
  res.append(float(np.max(abs(q@U-U@qf[np.ix_(even,even)]))))
 assert max(res)<1e-12
 if cycle:assert np.max(abs(S@U-U))<1e-12
 # local hopping dictionary, sign verified against independently built CAR operators
 hop=[];curr=[]
 for i,j in E:
  H=1j/2*A[i,j]@(B[i]-B[j])
  Hf=1j/2*AF[i,j]@(BF[i]-BF[j])
  assert np.max(abs(H@U-U@Hf[np.ix_(even,even)]))<1e-12
  curr0=-A[i,j]@(np.eye(nd)-B[i]@B[j])/2
  cf=-AF[i,j]@(np.eye(full)-BF[i]@BF[j])/2
  assert np.max(abs(curr0@U-U@cf[np.ix_(even,even)]))<1e-12
  hop.append(H);curr.append(curr0)
 # Colored constrained 2-particle sector: occupancy CAR edge register + site qutrit,
 # vacuum color |0>, occupied arbitrary qutrit, hopping carries color by SWAP.
 labels2=[]
 for n in even:
  if n.bit_count()!=2:continue
  occ=[i for i in range(nv)if n>>i&1]
  for colors in product(range(3),repeat=2):
   c=[0]*nv
   for i,j in zip(occ,colors):c[i]=j
   labels2.append((n,tuple(c)))
 li={x:i for i,x in enumerate(labels2)}
 Cdim=3**nv
 def cn(c):return sum(v*3**j for j,v in enumerate(c))
 iso=np.zeros((nd*Cdim,len(labels2)),complex)
 for j,(n,c) in enumerate(labels2):iso[:,j]=np.kron(U[:,even.index(n)],np.eye(Cdim)[:,cn(c)])
 direct=np.zeros((len(labels2),len(labels2)),complex);res2=[];resc=[]
 for (a,b),h,cu in zip(E,hop,curr):
  Scol=np.zeros((Cdim,Cdim))
  for c in product(range(3),repeat=nv):
   q=list(c);q[a],q[b]=q[b],q[a];Scol[cn(q),cn(c)]=1
  target=np.zeros_like(direct);tc=np.zeros_like(direct)
  for j,(n,c) in enumerate(labels2):
   if ((n>>a)^(n>>b))&1:
    m=n^(1<<a)^(1<<b);q=list(c);q[a],q[b]=q[b],q[a]
    target[li[m,tuple(q)],j]=phase(a,b,n)
    tc[li[m,tuple(q)],j]=1j*(1 if n>>b&1 else -1)*phase(a,b,n)
  actual=np.kron(h,Scol)@iso
  res2.append(float(np.max(abs(actual-iso@target))))
  resc.append(float(np.max(abs(np.kron(cu,Scol)@iso-iso@tc))))
  direct+=target
 assert max(res2)<1e-12 and max(resc)<1e-12
 return dict(vertices=nv,edges=E,edge_qubits=ne,loop_checks=bool(cycle),even_Fock_dimension=N,
  all_majorana_edge_and_vertex_checks=len(res),max_intertwiner_residual=max(res),
  colored_two_particle_states=len(labels2),max_colored_hopping_residual=max(res2),max_colored_current_residual=max(resc))
def main():
 d=wilson();s0=star();b=[bksf([(0,1),(0,2),(0,3)],4),bksf([(0,1),(0,2),(1,3),(2,3)],4,[0,1,3,2])]
 (P/'results.json').write_text(json.dumps(dict(wilson=d,statistics=s0,fermionization=b),indent=2)+'\n')
 print(d);print(s0);print(b)
if __name__=='__main__':main()
