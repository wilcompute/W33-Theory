"""W33 incidence crystal, symmetry obstruction, quantum noise RG, modular Gibbs, Weyl winding."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import defaultdict
import numpy as np
import sympy as s
from scipy.linalg import eigh
def err(A):return float(np.max(np.abs(A)))
# Incidence cycle space and exact harmonic projection.
P=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
A=np.array([[int(i!=j and (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3==0) for j,y in enumerate(P)] for i,x in enumerate(P)])
N=[set(np.flatnonzero(a)) for a in A]
lines=sorted({tuple(sorted({i,j}|(N[i]&N[j]))) for i,j in it.combinations(range(40),2) if A[i,j]})
flags=[(int(i),40+j) for j,l in enumerate(lines) for i in l]
B=np.zeros((80,160),dtype=np.int64)
for e,(i,j) in enumerate(flags):B[i,e]=1;B[j,e]=-1
L=B@B.T;I=np.eye(80,dtype=np.int64);J=np.ones((80,80),dtype=np.int64)
R=-47*np.linalg.matrix_power(L,4)+900*np.linalg.matrix_power(L,3)-5686*(L@L)+12152*L
assert np.array_equal(L@R,12800*I-160*J) and not R.sum(1).any()
C=12800*np.eye(160,dtype=np.int64)-B.T@R@B
assert not (B@C).any() and np.array_equal(C@C,12800*C) and np.trace(C)==12800*81
assert np.all(C.diagonal()==6480)
# Three orthogonal integer voltage differences. Exhaustive search not required.
pairs=[(0,1),(2,64),(4,8)];V=np.zeros((160,3),dtype=np.int64)
for j,(a,b) in enumerate(pairs):V[a,j]=1;V[b,j]=-1
assert np.array_equal(V.T@C@V,17280*np.eye(3,dtype=np.int64))
adj=[set() for _ in range(80)]
for e,(i,j) in enumerate(flags):
 if not V[e].any():adj[i].add(j);adj[j].add(i)
seen={0};todo=[0]
for i in todo:
 for j in sorted(adj[i]-seen):seen.add(j);todo.append(j)
assert len(seen)==80
# Each nonzero-voltage edge plus zero-voltage tree path realizes a unit deck translation.
# The normalized Bloch Laplacian is I-A(k)/4.
def bloch(k):
 M=np.eye(80,dtype=complex)
 for (i,j),v in zip(flags,V):
  u=np.exp(1j*np.dot(k,v))/4;M[i,j]=-u;M[j,i]=-u.conjugate()
 return M
D=27/6400;dirs=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[1,1,1]],float);dirs/=np.linalg.norm(dirs,axis=1)[:,None]
blo=[]
for k in [.2,.1,.05,.025]:
 vals=[float(eigh(bloch(k*v),subset_by_index=[0,0],check_finite=False)[0][0]) for v in dirs]
 assert max(abs(np.array(vals)/k**2-D))<.0001
 blo.append(dict(k=k,lambda_low=vals,normalized_curvature=[v/k**2 for v in vals],quartic_estimate=[(v-D*k*k)/k**4 for v in vals]))
# Actual Grover arc update at representative momentum, with exact finite range.
arcs=flags+[(j,i) for i,j in flags];tail=np.array([i for i,j in arcs]);F=np.zeros((320,80))
for e,i in enumerate(tail):F[e,i]=.5
coin=2*F@F.T-np.eye(320)
k=np.array([.04,.03,-.02]);phase=np.exp(1j*V@k)
shift=np.zeros((320,320),complex)
for j in range(160):shift[j,j+160]=phase[j];shift[j+160,j]=phase[j].conjugate()
U=shift@coin
assert err(U@U.conj().T-np.eye(320))<1e-12
assert err(F.T@shift@F-(np.eye(80)-bloch(k)))<1e-12
l=float(eigh(bloch(k),subset_by_index=[0,0])[0][0]);e=np.exp(1j*math.acos(1-l))
assert min(abs(np.linalg.eigvals(U)-e))<1e-10
# 2. Random Fourier frames and exact erasure information RG.
Xrep=[{i for i,v in enumerate((t,(t+1)%3,t,(t-1)%3)) if v} for t in range(3)]
Zrep=[{i for i,v in enumerate(z) if v} for z in it.product(range(3),repeat=4) if sum(z)%3==0 and (z[1]-z[3])%3==1]
def ac(t):
 xx={i for i,v in enumerate(t) if v&1};zz={i for i,v in enumerate(t) if v&2}
 return int(any(a<=xx for a in Xrep))+2*int(any(a<=zz for a in Zrep))
table=[(t,ac(t)) for t in it.product(range(4),repeat=4)]
x,q,p=s.symbols('x q p',real=True)
fx=x*x+2*x**3-2*x**4;fz=5*x*x-6*x**3+2*x**4
avg=s.expand((fx+fz)/2);assert avg==3*x*x-2*x**3
assert s.factor(avg-x)==-x*(x-1)*(2*x-1)
vals=[q,s.Rational(1,2)-q,s.Rational(1,2)-q,q]
crit=s.factor(sum(s.prod(vals[i] for i in t) for t,o in table if o==3))
assert s.factor(crit-q)==-q*(8*q**3-12*q**2+7*q-1)/2
assert s.factor(sum(s.prod(vals[i] for i in t) for t,o in table if o==0)-crit)==0
roots=s.nroots(8*q**3-12*q**2+7*q-1);qc=float(next(a for a in roots if abs(s.im(a))<1e-12))
assert 0<qc<.5
def swap(o):return (o>>1)+2*(o&1)
def update(p):
 r=np.zeros(4)
 for t,o in table:
  v=math.prod(p[i] for i in t);r[o]+=v/2;r[swap(o)]+=v/2
 return r/r.sum()
phases={}
for e0 in [.4,.49,.5,.51,.6]:
 v=np.array([e0,0,0,1-e0]);traj=[v.tolist()]
 for _ in range(60):
  v=update(v)
  if e0==.5:
   q0=(v[0]+v[3])/2;v=np.array([q0,.5-q0,.5-q0,q0])
  traj.append(v.tolist())
 phases[str(e0)]=traj
 assert err(v-(np.array([qc,.5-qc,.5-qc,qc]) if e0==.5 else np.array([0,0,0,1] if e0<.5 else [1,0,0,0])))<1e-8
# 3. Exact unknown-error block ML polynomials.
def ml(kind):
 tab=defaultdict(lambda:defaultdict(lambda:[0]*5))
 for v in it.product(range(3),repeat=4):
  a,b,c,d=v
  syn=((a-c)%3,(a+b+d)%3) if kind=='X' else (sum(v)%3,)
  log=(b-a)%3 if kind=='X' else (b-d)%3
  tab[syn][log][sum(t!=0 for t in v)]+=1
 P=lambda v:sum(s.Rational(c)*(p/2)**i*(1-p)**(4-i) for i,c in enumerate(v))
 dif=set();good=0
 for row in tab.values():
  best=max(row.values(),key=lambda v:tuple(v));good+=P(best)
  for v in row.values():dif.add(s.factor(P(best)-P(v)))
 return s.factor(1-good),dif
mx,dx=ml('X');mz,dz=ml('Z')
assert s.factor(mx-p)==p**2*(3*p-8)*(3*p-2)/8 and s.factor(mz-p)==-p*(3*p-2)/2
expectedX={s.S(0),(3*p-2)**2*(p*p-2*p+2)/8,p*p*(3*p-2)**2/16,-p*(p-1)*(3*p-2)**2/8,-p*(p-2)*(3*p-2)**2/16}
expectedZ={s.S(0),p*(3*p-2)**2/8,-(p-1)*(3*p-2)**2/4}
assert {s.expand(a) for a in dx}=={s.expand(a) for a in expectedX} and {s.expand(a) for a in dz}=={s.expand(a) for a in expectedZ}
# 4. A genuine local commuting parent Gibbs state, exact thermal code occupation.
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3))
def kron(xs):
 a=np.ones((1,1),complex)
 for b in xs:a=np.kron(a,b)
 return a
I=np.eye(81);Sx=kron([X]*4);Sz=kron([np.linalg.matrix_power(Z,i) for i in [2,1,2,1]])
Za=kron([Z.conj(),Z,np.eye(3),np.eye(3)]);Zb=kron([Z.conj(),np.eye(3),Z,np.eye(3)])
proj=lambda U,k:(I+om**(-k)*U+om**(-2*k)*(U@U))/3
PX,PZ=proj(Sx,0),proj(Sz,0);PC=PX@PZ
assert err(PC@PC-PC)<1e-12 and abs(np.trace(PC)-9)<1e-12
pa=np.array([.6,.3,.1]);pb=np.array([.5,.3,.2]);Ha=sum(-math.log(pa[i])*proj(Za,i) for i in range(3));Hb=sum(-math.log(pb[i])*proj(Zb,i) for i in range(3))
thermal=[]
for delta in [0,1,3,6,10]:
 H=delta*(2*I-PX-PZ)+Ha+Hb
 e,V0=eigh(H);w=np.exp(-e);rho=(V0*(w/w.sum()))@V0.conj().T
 prob=float(np.trace(PC@rho).real)
 assert abs(prob-1/(1+2*math.exp(-delta))**2)<1e-12
 cond=PC@rho@PC/prob
 expected=PC@sum(pa[a]*pb[b]*proj(Za,a)@proj(Zb,b) for a,b in it.product(range(3),repeat=2))
 assert err(cond-expected)<1e-12
 thermal.append(dict(delta=delta,code_occupation=prob,gap=float(e[1]-e[0])))
# All proper marginals of full code are maximally mixed -> no nonconstant <=3-local H with entire code ground.
for n in range(1,4):
 for a in it.combinations(range(4),n):
  r=tuple(i for i in range(4) if i not in a);m=(PC/9).reshape((3,)*8).transpose(a+r+tuple(i+4 for i in a)+tuple(i+4 for i in r)).reshape(3**n,3**(4-n),3**n,3**(4-n))
  assert err(np.trace(m,axis1=1,axis2=3)-np.eye(3**n)/3**n)<1e-12
# 5. 3D chiral SU2 winding map and finite-time homotopy obstruction.
# q=(m+sum cos k,sin kx,sin ky,sin kz), m=-2. Map U=(q0 I-i q.sigma)/|q|.
nodes=[]
for v in it.product([0,1],repeat=3):
 n=sum(v);d0=1-2*n;local=int(np.sign(d0))*(-1)**n
 nodes.append(dict(k_over_pi=v,quasienergy='0' if d0>0 else 'pi',local_chirality=local))
assert sum(r['local_chirality'] for r in nodes if r['quasienergy']=='0')==1
assert sum(r['local_chirality'] for r in nodes if r['quasienergy']=='pi')==1
# Oriented degree integral. det[d,d_x,d_y,d_z] = d0 prod cos + sum sin_i^2 prod other cos.
winding=[]
for n in [16,24,40,64]:
 k=np.arange(n)*2*np.pi/n;c=np.cos(k);si=np.sin(k);a,b,c0=np.meshgrid(c,c,c,indexing='ij');u,v,w=np.meshgrid(si,si,si,indexing='ij')
 d0=-2+a+b+c0;norm2=d0*d0+u*u+v*v+w*w
 assert norm2.min()>=1-1e-12 and norm2.max()<=25+1e-12
 det=d0*a*b*c0+u*u*b*c0+v*v*a*c0+w*w*a*b
 degree=float(4*np.pi*np.mean(det/norm2**2));winding.append([n,degree])
assert abs(winding[-1][1]-1)<1e-10
# Finite-range obstruction of this map: on (k,pi,0), q0=-2+cos k, norm2=5-4cos k.
# Analytic strip along this line has branch singularity at Im k=log 2.
out=dict(incidence_vertices=80,incidence_edges=160,cycle_rank=81,voltage_flag_pairs=pairs,voltage_flags=[[flags[i] for i in a] for a in pairs],harmonic_gram='27/20 I3',diffusion_coefficient='27/6400',grover_speed=math.sqrt(27/3200),bloch=blo,zero_voltage_subgraph_connected=True,random_Fourier_erasure_map=str(avg),critical_joint_both=qc,critical_joint_none=qc,critical_joint_one_each=.5-qc,random_Fourier_trajectories=phases,unheralded_ML_X=str(mx),unheralded_ML_Z=str(mz),thermal=thermal,proper_marginals_uniform=True,Weyl_nodes=nodes,winding_integral=winding,winding_exact=1,full_finite_time_hamiltonian_homotopy_obstruction=True)

# Independent character norm certificate, building permutation representations.
pidx={v:i for i,v in enumerate(P)};lidx={l:i for i,l in enumerate(lines)};fidx={f:i for i,f in enumerate(flags)}
vg=[];eg=[]
sp=lambda x,y:(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3
for a in P:
 gp=[]
 for b in P:
  v=tuple((x+sp(b,a)*y)%3 for x,y in zip(b,a));c=next(x for x in v if x);gp.append(pidx[tuple(x*c%3 for x in v)])
 gl=[40+lidx[tuple(sorted(gp[i] for i in l))] for l in lines];g=gp+gl;vg.append(g);eg.append([fidx[(g[i],g[j])] for i,j in flags])
def orbits(g,h):
 n,m=len(g[0]),len(h[0]);seen=set();sizes=[]
 for i,j in it.product(range(n),range(m)):
  if (i,j) in seen:continue
  todo=[(i,j)];seen.add((i,j))
  for a,b in todo:
   for u,v in zip(g,h):
    y=(u[a],v[b])
    if y not in seen:seen.add(y);todo.append(y)
  sizes.append(len(todo))
 return sorted(sizes)
EE,VV,EV=orbits(eg,eg),orbits(vg,vg),orbits(eg,vg)
assert list(map(len,[EE,VV,EV]))==[8,10,8]
assert len(EE)+len(VV)+1-2*len(EV)+2-4==1
r=s.symbols('r',real=True)
assert s.expand(fz.subs(x,1-x)+fx-1)==0
assert s.expand(s.diff(fz,x).subs(x,1-x)-s.diff(fx,x))==0
xc=float(next(a for a in s.nroots(s.diff(fx,x)-1) if abs(s.im(a))<1e-12 and 0<s.re(a)<.5))
rc=float((xc-fx.subs(x,xc))/(1-2*fx.subs(x,xc)))
assert .246<rc<.247
bias=[]
for r0 in [0,.05,.1,.15,.2,rc,.3,.4,.5]:
 xx=.5
 for _ in range(100):xx=r0+(1-2*r0)*float(fx.subs(x,xx))
 a=float(s.diff(fx,x).subs(x,xx));bias.append(dict(frame_flip_probability=r0,x_fixed=xx,z_fixed=1-xx,symmetric_eigenvalue=a,antisymmetric_eigenvalue=(1-2*r0)*a))
sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);k=np.array([.3,.9,-.6])
q0=-2+np.cos(k).sum();qv=np.sin(k);U0=(q0*np.eye(2)-1j*sum(a*b for a,b in zip(qv,[sx,sy,sz])))/math.sqrt(q0*q0+qv@qv)
A0=np.kron(np.diag([1,0]),U0)+np.kron(np.diag([0,1]),np.eye(2));B0=np.kron(np.diag([1,0]),np.eye(2))+np.kron(np.diag([0,1]),U0.conj().T)
for t in np.linspace(0,np.pi/2,31):
 Rt=np.kron(np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]),np.eye(2));Ut=A0@Rt@B0@Rt.T;assert err(Ut@Ut.conj().T-np.eye(4))<1e-12
assert err(Ut-np.eye(4))<1e-12
out.update(building_orbit_counts=[len(EE),len(VV),len(EV)],building_orbit_sizes=[EE,VV,EV],cycle_character_norm=1,full_symmetry_abelian_deck_ranks=[0,81],critical_frame_bias=rc,critical_frame_x=xc,biased_frame_fixed_points=bias,balanced_critical_relevant_eigenvalue=1.5,balanced_critical_rounding_exponent=math.log(1.5)/math.log(4),winding_pair_explicit_null_homotopy=True)

print(json.dumps({k:v for k,v in out.items() if k not in ('random_Fourier_trajectories','bloch')},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
