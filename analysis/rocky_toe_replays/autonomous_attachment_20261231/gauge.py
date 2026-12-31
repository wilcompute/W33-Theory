import json, heapq
from fractions import Fraction as F
from collections import defaultdict, deque
# labels (SU3 Dynkin p,q; SU2 doubled spin j; integer hypercharge y=6Y)
vac=(0,0,0,0)
# particles and antiparticles, unit cost per supplied excitation
species=[('Q',1,1,1),('u',-1,0,-4),('d',-1,0,2),('L',0,1,-3),('e',0,0,6),('H',0,1,3)]
def center(R):
 p,q,j,y=R; return (2*(p-q)+3*j+y)%6

def c3(p,q): return F(p*p+q*q+p*q+3*p+3*q,3)
def c2(j): return F(j*(j+2),4)
def C(R,w):
 p,q,j,y=R; return w[0]*c3(p,q)+w[1]*c2(j)+w[2]*y*y

def color(p,q,s):
 if not s:return [(p,q)]
 if s==1:return [(a,b) for a,b in [(p+1,q),(p-1,q+1),(p,q-1)] if min(a,b)>=0]
 return [(b,a) for a,b in color(q,p,1)]
def neighbors(R,mode):
 p,q,j,y=R
 if mode=='adjoint':
  # 8=3*3bar-1; obtain tensor multiplicities before subtracting identity
  from collections import Counter
  cnt=Counter(t for a,b in color(p,q,1) for t in color(a,b,-1)); cnt[p,q]-=1
  for (a,b),z in cnt.items():
   if z>0:yield(a,b,j,y)
  for k in (j+2,j,j-2):
   if k>=0 and k>=abs(j-2):yield(p,q,k,y)
  return
 for name,s,d,z in species:
  for sign in [-1,1]:
   for a,b in color(p,q,s*sign):
    for k in ([j] if d==0 else [j+1]+([j-1] if j else [])):
     yield(a,b,k,y+sign*z)
def bfs(start,mode,depth):
 d={start:0}; todo=deque([start]); edges=0
 while todo:
  r=todo.popleft()
  if d[r]==depth:continue
  for t in neighbors(r,mode):
   assert center(t)==center(r)
   edges+=1
   if t not in d:d[t]=d[r]+1;todo.append(t)
 return d,edges

def adjdist(p,q):
 # Exact weight-polytope bound for adjoint insertions to neutralize triality zero.
 return max((2*p+q)//3,(p+2*q)//3)

def envelope(d,w):
 # lines endpoint cloud cost 2n + length*electric tension. retain least slope at each n
 slopes={}
 for R,n in d.items():
  v=C(R,w)
  if n not in slopes or (v,R)<slopes[n]:slopes[n]=(v,R)
 # only strict decreasing slope lines matter
 lines=[]; best=None
 for n,(v,R) in sorted(slopes.items()):
  if best is None or v<best:lines.append((n,v,R));best=v
 # exact lower envelope compare rational intersection candidates
 breaks={F(0)}
 for a,u,_ in lines:
  for b,v,_ in lines:
   if u!=v:
    t=F(2*(b-a),1)/(u-v)
    if t>=0:breaks.add(t)
 out=[]
 B=sorted(breaks)
 for i,x in enumerate(B):
  mid=(x+B[i+1])/2 if i+1<len(B) else x+1
  n,v,R=min(lines,key=lambda l:2*l[0]+mid*l[1]);
  if not out or out[-1][1:]!=(n,str(v),R):out.append((str(x),n,str(v),R))
 return out


import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,spsolve
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

def build(R,D,w):
 d,_=bfs(R,'matter',D)
 labels=list(d); ix={r:i for i,r in enumerate(labels)}
 rr=[];cc=[];shell=defaultdict(list)
 for i,r in enumerate(labels):
  for s in neighbors(r,'matter'):
   if s in ix:rr.append(ix[s]);cc.append(i)
   else:shell[s].append(i)
 A=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(labels),)*2).tocsr()
 assert (A-A.T).nnz==0
 assert A.sum(axis=0).max()<=34
 cost=np.array([2*d[r] for r in labels],float)
 tension=np.array([float(C(r,w)) for r in labels])
 return labels,A,cost,tension,shell

def evaluate(model,L,g,curvature=True):
 labels,A,c,t,sh=model
 H=diags(c+L*t)-g*A
 vals,V=eigsh(H,k=3,which='SA',tol=1e-12,v0=np.ones(len(c)))
 order=np.argsort(vals); vals=vals[order]; V=V[:,order];v=V[:,0]
 if v[0]<0:v=-v
 slope=float((v*v)@t); gap=float(vals[1]-vals[0])
 out={'E':float(vals[0]),'gap':gap,'force_magnitude':slope,'flux_variance':float((v*v)@((t-slope)**2)),
 'p_top':[[labels[i],float(v[i]**2)] for i in np.argsort(v*v)[-3:][::-1]],
 'boundary_residual':float(g*np.sqrt(sum(sum(v[i] for i in inds)**2 for inds in sh.values())))}
 if curvature:
  # Solve on orthogonal complement using shifted rank-one operator in dense form only for small samples.
  rhs=(t-slope)*v
  # projected solve via deflation using iterative MINRES + rank-one correction
  from scipy.sparse.linalg import LinearOperator,minres
  op=LinearOperator(H.shape,matvec=lambda x:H@x-vals[0]*x+v*(v@x))
  u,info=minres(op,rhs,rtol=1e-11,maxiter=5000)
  assert info==0
  out['curvature']=-2*float(rhs@u)
  assert out['curvature']<=1e-9
  assert -out['curvature']<=2*out['flux_variance']/gap+1e-8
 return out

def character_checks():
 rng=np.random.default_rng(78031); err=0.
 for _ in range(120):
  p,q,j,y=map(int,[rng.integers(0,6),rng.integers(0,6),rng.integers(0,6),rng.integers(-12,13)])
  angles=rng.uniform(.2,2.7,2); z=np.exp(1j*np.array([*angles,-sum(angles)])); u=rng.uniform(.2,2.8);v=rng.uniform(-3,3)
  denom=np.linalg.det(z[:,None]**np.array([2,1,0])[None,:])
  if abs(denom)<1e-5:continue
  def chi(R):
   a,b,k,l=R
   return np.linalg.det(z[:,None]**np.array([a+b+2,b+1,0])[None,:])/denom*np.sin((k+1)*u)/np.sin(u)*np.exp(1j*l*v)
  R=(p,q,j,y)
  W=sum(chi((max(s,0),max(-s,0),d,l))+chi((max(-s,0),max(s,0),d,-l)) for _,s,d,l in species)
  lhs=chi(R)*W;rhs=sum(chi(S) for S in neighbors(R,'matter'))
  err=max(err,abs(lhs-rhs)/(1+abs(lhs)))
 assert err<1e-9
 return err

def main():
 charerr=character_checks()
 w=(F(1),F(1),F(1,24))
 specs=[((1,0,1,1),16/17),((3,0,2,0),16/31),((1,0,0,0),12/7),((0,0,0,1),1.)]
 data=[]; res=0.; fdmax=0
 for R,L0 in specs:
  m=build(R,5,w); m6=build(R,6,w)
  for g in (.01,.05,.15):
   rows=[]
   for L in [0.2,L0*.8,L0,L0*1.2,3.,8.]:
    a=evaluate(m,L,g)
    b=evaluate(m6,L,g,False)
    res=max(res,abs(a['E']-b['E']))
    h=1e-4
    bp=evaluate(m,L+h,g,False);bm=evaluate(m,L-h,g,False)
    fd=(bp['force_magnitude']-bm['force_magnitude'])/(2*h)
    fdmax=max(fdmax,abs(fd-a['curvature'])/(1+abs(fd)))
    assert abs(fd-a['curvature'])/(1+abs(fd))<.0004
    rows.append({'length':L,**a,'depth6_energy_error':abs(a['E']-b['E'])})
   data.append({'R':R,'sector':center(R),'g':g,'dimension_depth5':len(m[0]),'dimension_depth6':len(m6[0]),'rows':rows})
 # Small-depth full dynamical model: mechanics exchanges energy with quantum rotor.
 R=(1,0,1,1); labels,A,c,t,sh=build(R,3,w)
 g=.08; mass=2.; Lstart=1.25; Pstart=-.3
 H0=diags(c)-g*A
 h=H0+diags(Lstart*t)
 vals,vec=eigsh(h,k=1,which='SA',v0=np.ones(len(c)))
 psi=vec[:,0].astype(complex)
 n=len(c)
 def rhs(time,y):
  L=y[0].real;P=y[1].real;v=y[2:]
  return np.hstack([P/mass,-np.sum(abs(v)**2*t),-1j*(H0@v+L*t*v)])
 sol=solve_ivp(rhs,(0.,.7),np.hstack([Lstart,Pstart,psi]),rtol=1e-10,atol=1e-11,dense_output=True)
 assert sol.success
 energies=[]; norms=[]; force=[]
 for y in sol.sol(np.linspace(0,.7,100)).T:
  L=y[0].real; P=y[1].real;v=y[2:]; energies.append(P*P/(2*mass)+(np.vdot(v,H0@v+L*t*v)).real)
  norms.append(np.vdot(v,v).real);force.append(float(abs(v)**2@t))
 drift=max(abs(np.array(energies)-energies[0])); norm=max(abs(np.array(norms)-1))
 assert max(drift,norm)<1e-7
 print(json.dumps({'character_identity_trials':120,'character_identity_max_relative_error':charerr,'samples':data,'max_depth5_to6_energy_error':res,'max_relative_curvature_FD_error':fdmax,'dynamics':{'dimension':n,'energy_drift':drift,'norm_error':norm,'start_length':Lstart,'final_length':sol.y[0,-1].real,'start_momentum':Pstart,'final_momentum':sol.y[1,-1].real,'start_force':force[0],'end_force':force[-1]}},indent=2))
if __name__=='__main__':main()
