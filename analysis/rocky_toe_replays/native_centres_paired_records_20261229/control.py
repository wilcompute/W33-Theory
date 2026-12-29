"""Signed K7 native triangle compiler and coherent fixed-total-energy flag encoding."""
import numpy as np,itertools as it,json,math
from scipy.linalg import expm
from scipy.sparse import coo_matrix
D=3;pts=list(it.product(range(3),repeat=2));states=list(it.product(range(3),repeat=4));si={x:i for i,x in enumerate(states)}
keep=list(range(2,9));idx={i:j for j,i in enumerate(keep)};dim=7;I=np.eye(81,dtype=complex)
def codeword(z,a):
 x,y=pts[z];return (a,(a+x)%3,(a+y)%3,(a+x+y)%3)
C=np.zeros((81,dim),complex)
for z in keep:
 for a in range(3):C[si[codeword(z,a)],idx[z]]=1/np.sqrt(3)
directions=[((0,1),(1,0)),((0,2),(0,1)),((0,3),(1,1)),((1,2),(2,1))]
P={}
for z in keep:
 vals=[]
 for v in states:
  vals.append((sum((v[j]-v[i])%3==(r[0]*pts[z][0]+r[1]*pts[z][1])%3 for (i,j),r in directions)-1)/3)
 P[z]=np.diag(vals).astype(complex)
 assert np.max(abs(P[z]@C-C@np.diag(np.eye(7)[idx[z]])))<1e-13
# Enumerate two-local pure shifts and Z selectors of the normalizer.
h=np.array([1,2,2,1]);u=np.array([0,1,0,1]);v=np.array([0,0,1,1]);T={}
triangles=[(3,4,5),(6,7,8),(2,5,8)]
for tri in triangles:
 found=False
 for s in states:
  if np.dot(s,h)%3:continue
  d=((s[1]-s[0])%3,(s[2]-s[0])%3)
  if d==(0,0):continue
  for w in states:
   if sum(w)%3 or sum(bool(a or b) for a,b in zip(s,w))>2:continue
   p=(np.dot(w,u)%3,np.dot(w,v)%3)
   if p==(0,0):continue
   active=[j for j,z in enumerate(pts) if (np.dot(p,z)-np.dot(p,pts[tri[0]]))%3==0]
   if set(active)!=set(tri):continue
   if {3*((pts[z][0]+d[0])%3)+(pts[z][1]+d[1])%3 for z in active}!=set(tri):continue
   A=np.zeros((81,81),complex)
   for j,q in enumerate(states):
    if (np.dot(w,q)-np.dot(p,pts[tri[0]]))%3==0:
     A[si[tuple((q[i]+s[i])%3 for i in range(4))],j]=1
   T[tri]=A+A.conj().T
   found=True;break
  if found:break
 assert found
 X=C.conj().T@T[tri]@C
 assert np.max(abs(X-np.array([[int(a in tri and b in tri and a!=b) for b in keep] for a in keep])))<1e-13
adj={a:set() for a in keep}
for tri in triangles:
 for a,b in it.combinations(tri,2):adj[a].add(b);adj[b].add(a)
def path(a,b):
 todo=[(a,)];seen={a}
 while todo:
  p=todo.pop(0)
  if p[-1]==b:return p
  for z in sorted(adj[p[-1]]-seen):todo.append((*p,z));seen.add(z)
def exactX(a,b):
 X=np.zeros((7,7),complex);X[idx[a],idx[b]]=X[idx[b],idx[a]]=1
 return X
def residual(U):return float(np.max(abs(U@C-C@(C.conj().T@U@C))))
edge_checks=[];pulse_count=0;leak=0
def native(a,b,t):
 global pulse_count,leak
 tri=next(tri for tri in triangles if a in tri and b in tri)
 c=next(c for c in tri if c!=a and c!=b)
 H=T[tri]+P[c];D=expm(-1j*np.pi*P[c]);A=expm(-1j*t*H/2);B=expm(1j*t*P[c])
 for Q in [A,D,B]:leak=max(leak,residual(Q))
 pulse_count+=5
 return B@A@D@A@D
def swap(a,b):
 global pulse_count
 pulse_count+=1
 return expm(1j*np.pi/2*(P[a]+P[b]))@native(a,b,np.pi/2)
def route(a,b,t):
 p=path(a,b)
 R=I.copy()
 for i in range(len(p)-2):R=swap(p[i],p[i+1])@R
 return R.conj().T@native(p[-2],p[-1],t)@R
for a,b in it.combinations(keep,2):
 n0=pulse_count;U=route(a,b,.271);leak=max(leak,residual(U))
 err=np.max(abs(C.conj().T@U@C-expm(-1j*.271*exactX(a,b))))
 assert err<1e-12
 p=path(a,b);n=5+12*(len(p)-2)
 edge_checks.append(dict(edge=[a,b],path=p,error=float(err),pulse_count=n))
# actual signed graph H: centre label 2; offdiag satellites -1, spokes +1
L=np.zeros((7,7))
edges=[]
for a,b in it.combinations(keep,2):
 w=-1 if a==2 else 1
 L[idx[a],idx[a]]+=w;L[idx[b],idx[b]]+=w;L[idx[a],idx[b]]=L[idx[b],idx[a]]=-w
 edges.append((a,b,w))
diag=sum(L[idx[a],idx[a]]*P[a] for a in keep)
assert np.max(abs(np.linalg.eigvalsh(L)-np.array([-7,0,5,5,5,5,5])))<1e-10
t=.2;target=expm(-1j*t*L)
trotter=[];total_pulses=sum(e["pulse_count"] for e in edge_checks)
for r in [1,2,4,8,16,32]:
 d=expm(-1j*t*diag/(2*r));V=I.copy();factors=[route(a,b,-w*t/(2*r)) for a,b,w in edges]
 for U in factors:V=U@V
 W=I.copy()
 for U in reversed(factors):W=U@W
 step=d@W@V@d;M=np.linalg.matrix_power(step,r)
 U=C.conj().T@M@C
 err=float(np.linalg.norm(U-target,2));fid=float(abs(np.trace(target.conj().T@U))**2/49)
 trotter.append(dict(steps=r,error=err,ent_fidelity=fid,pulses=r*(2*total_pulses+2)))
 leak=max(leak,residual(M))
assert leak<1e-11
assert all(trotter[i]["error"]<.27*trotter[i-1]["error"] for i in range(1,len(trotter)))
# Exact spectral compiler: use the signed complete graph's two exceptional eigenvectors.
# Each native real planar Givens uses an exact 5-group X pulse plus two diagonal groups.
def givens(a,b,theta):
 D=expm(-1j*np.pi/2*P[a]);return D@native(a,b,theta)@D.conj().T
uniform=np.ones(7)/np.sqrt(7);volume=np.r_[6.,-np.ones(6)]/np.sqrt(42)
assert np.linalg.norm(L@uniform)<1e-13 and np.linalg.norm(L@volume+7*volume)<1e-13
R=I.copy();rotations=[]
def eliminate(v,edges):
 global R
 for a,b in edges: # a parent, b leaf; real rotation zeroes b
  x=(C.conj().T@R@C@v).real
  th=-np.arctan2(x[idx[b]],x[idx[a]])
  if abs(x[idx[b]])>1e-13:
   U=givens(a,b,th);R=U@R;rotations.append([a,b,float(th)])
  assert abs((C.conj().T@R@C@v)[idx[b]])<1e-12
eliminate(uniform,[(5,3),(5,4),(8,6),(8,7),(2,5),(2,8)])
u1=C.conj().T@R@C@uniform
assert np.max(abs(u1-np.eye(7)[idx[2]]))<1e-12
eliminate(volume,[(5,3),(5,4),(8,6),(8,7),(5,8)])
RL=C.conj().T@R@C
assert np.max(abs(RL@uniform-np.eye(7)[idx[2]]))<1e-12
assert min(np.max(abs(RL@volume-np.eye(7)[idx[5]])),np.max(abs(RL@volume+np.eye(7)[idx[5]])))<1e-12
diag_spec=sum((0 if j==2 else -7 if j==5 else 5)*P[j] for j in keep)
exact_errors=[]
for t1 in [.02,.2,1.,3.,10.]:
 U=R.conj().T@expm(-1j*t1*diag_spec)@R
 err=float(np.linalg.norm(C.conj().T@U@C-expm(-1j*t1*L),2));exact_errors.append(err)
 assert err<1e-11
 leak=max(leak,residual(U))
exact_spectral=dict(givens=rotations,pulse_groups=14*len(rotations)+1,max_error=max(exact_errors),times=[.02,.2,1.,3.,10.],errors=exact_errors)
# Protected work qubit with permuted local nondegenerate energies.
pe=((0,1,2),(0,2,1),(0,2,1),(0,1,2));E=np.array([sum(pe[k][q] for k,q in enumerate(x)) for x in states]);Ttotal=6;workE=(0,3);Dwork=2
words={z:[(*codeword(z,a),(Ttotal-E[si[codeword(z,a)]])//3) for a in range(3)] for z in keep}
for z in keep:
 assert sorted(E[si[codeword(z,a)]] for a in range(3))==[3,3,6]
 assert sorted(x[-1] for x in words[z])==[0,1,1]
good=np.array([i for i in range(81) if Ttotal-E[i] in workE]);J=np.zeros((81*Dwork,len(good)),complex)
for j,i in enumerate(good):J[i*Dwork+workE.index(Ttotal-E[i]),j]=1
Cd=J@C[good]
assert np.max(abs(C[np.setdiff1d(np.arange(81),good)]))==0
Etotal=np.repeat(E,Dwork)+np.tile(workE,81)
lift_checks=0;lift_nnz=0;lift_res=0
for h1 in list(T.values())+list(P.values()):
 rr=[];cc=[];vv=[]
 for i,j in zip(*np.nonzero(h1)):
  for w,en in enumerate(workE):
   ep=en+E[j]-E[i]
   if ep in workE:rr.append(i*Dwork+workE.index(ep));cc.append(j*Dwork+w);vv.append(h1[i,j])
 H=coo_matrix((vv,(rr,cc)),shape=(81*Dwork,81*Dwork)).tocsr()
 assert np.max(abs((Etotal[rr]-Etotal[cc])*np.array(vv)))<1e-13
 assert np.max(abs((H-H.getH()).data),initial=0)<1e-13
 d=np.max(abs(H@Cd-J@(h1@C)[good]));lift_res=max(lift_res,float(d));assert d<1e-13
 lift_checks+=1;lift_nnz+=int(H.nnz)
erasure_checks=0
for lost in range(5):
 d=3 if lost<4 else 2;target=np.eye(3,dtype=int) if lost<4 else np.diag([1,2])
 for z,zp in it.product(keep,repeat=2):
  e=np.zeros((d,d),int)
  for x,y in it.product(words[z],words[zp]):
   if all(x[k]==y[k] for k in range(5) if k!=lost):e[x[lost],y[lost]]+=1
  assert np.array_equal(e,target if z==zp else np.zeros((d,d),int));erasure_checks+=d*d
recovery_checks=0
for lost in range(5):
 seen={}
 for z in keep:
  ws=sorted(words[z],key=lambda x:(x[-1],x))
  for r,s in enumerate(ws):
   surv=tuple(s[k] for k in range(5) if k!=lost)
   assert surv not in seen
   seen[surv]=(z,s[lost] if lost<4 else r);recovery_checks+=1
 assert len(set(seen.values()))==21
from collections import Counter
perms=list(it.permutations(range(3)));energy_tests=0;safe=0;types=Counter();current=0
for p in it.product(perms,repeat=4):
 sig=[]
 for z in range(9):
  sig.append(tuple(sorted(sum(p[k][q] for k,q in enumerate(codeword(z,a))) for a in range(3))))
 for a,b in it.combinations(range(9),2):
  if pts[a][0]!=pts[b][0] and pts[a][1]!=pts[b][1]:continue
  ss=[sig[z] for z in range(9) if z not in (a,b)]
  if len(set(ss))==1:safe+=1;types[",".join(map(str,ss[0]))]+=1;current+=int((a,b)==(0,1))
  energy_tests+=1
assert safe==432 and current==24 and types=={"3,3,6":216,"2,5,5":216}
# Verify full exact one-component erasure matrix-unit criterion above; sample fault classes via Pauli compression.
om=np.exp(2j*np.pi/3)
def compression(shifts,phases):
 M=np.zeros((7,7),complex)
 for z in keep:
  for x in words[z]:
   y=tuple((x[i]+shifts[i])%(3 if i<4 else 2) for i in range(5))
   for zp in keep:
    if y in words[zp]:M[idx[zp],idx[z]]+=om**(sum(phases[i]*x[i] for i in range(4)))*(-1)**(phases[4]*x[4])/3
 return M
def classify(M):
 if np.linalg.norm(M)<1e-10:return "reject"
 if np.linalg.norm(M-np.trace(M)*np.eye(7)/7)<1e-10:return "scalar"
 return "logical"
p1=Counter();p2=Counter();p2b=Counter();scalarvals=[]
for k in range(5):
 d=3 if k<4 else 2
 for a,b in it.product(range(d),repeat=2):
  if a==b==0:continue
  s=[0]*5;ph=[0]*5;s[k]=a;ph[k]=b
  M=compression(s,ph);p1[classify(M)]+=1
  if classify(M)=="scalar":scalarvals.append([k,a,b,float(M[0,0].real),float(M[0,0].imag)])
for k,j in it.combinations(range(5),2):
 dd=3 if j<4 else 2
 for a,b in it.product(range(3),repeat=2):
  if a==b==0:continue
  for c,d in it.product(range(dd),repeat=2):
   if c==d==0:continue
   s=[0]*5;ph=[0]*5;s[k]=a;ph[k]=b;s[j]=c;ph[j]=d
   (p2 if j<4 else p2b)[classify(compression(s,ph))]+=1
out=dict(exact_spectral=exact_spectral,native_triangles=triangles,max_edge_error=max(e["error"] for e in edge_checks),edge_checks=edge_checks,max_code_leak=leak,primitive_pulses_per_first_order_slice=total_pulses+1,trotter=trotter,dressed_ledger_levels=2,ledger_energies=workE,total_energy=Ttotal,local_energy_permutations=pe,lift_checks=lift_checks,lift_nonzeros=lift_nnz,lift_residual=lift_res,erasure_checks=erasure_checks,recovery_checks=recovery_checks,energy_assignment_tests=energy_tests,safe_assignments=safe,safe_fixed_axial_deletion=current,safe_histogram_types=dict(types),single_component_faults=dict(p1),single_scalar_faults=scalarvals,two_flag_faults=dict(p2),flag_plus_battery_faults=dict(p2b))
print(json.dumps(out,indent=2))

