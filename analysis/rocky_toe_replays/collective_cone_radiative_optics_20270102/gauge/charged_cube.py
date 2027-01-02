"""Actual capped-charge quantum exchange on one and two open native cubes at fixed strength."""
from itertools import product
from pathlib import Path
import json,numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from cube_phase import V,E,B,F,measure,blocks,counts

def build(L):
 v=list(product(range(L+1),(0,1),(0,1)))
 e=[(u,w)for u in v if sum(u)%2==0 for w in v if sum(abs(a-b)for a,b in zip(u,w))==1]
 ids={pair:i for i,pair in enumerate(e)};N=len(e)
 ss=np.arange(2**N,dtype=np.int64);valid=np.ones(len(ss),bool);charges=np.zeros(len(ss),np.int16)
 # One occupied link per vertex is the local open-graph neutral condition;
 # exterior occupations supplying the count-three native bulk Gauss condition are fixed.
 for u in v:
  count=sum((ss>>j)&1 for j,(a,b)in enumerate(e)if a==u or b==u)
  valid&=count<=2;charges+=(count-1)**2
 st=ss[valid];cost=charges[valid].astype(float)
 rr=[];cc=[]
 lut=np.full(len(ss),-1,np.int32);lut[st]=np.arange(len(st),dtype=np.int32)
 for j in range(N):
  good=np.where(((st>>j)&1)==0)[0];dst=lut[st[good]^(1<<j)];ok=dst>=0
  rr.extend(good[ok]);cc.extend(dst[ok]);rr.extend(dst[ok]);cc.extend(good[ok])
 T=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(len(st),len(st))).tocsr()
 # Local cube subregisters, map canonical orientation correctly even when offset parity odd:
 # global A/B flips, so local occupations can be inverted to restore oriented electric signs.
 cubes=[]
 for x in range(L):
  def off(u):return (u[0]+x,u[1],u[2])
  pairs=[(off(a),off(b)) if x%2==0 else (off(b),off(a)) for a,b in E];js=[ids[z] for z in pairs]
  local=sum(((st>>j)&1)<<i for i,j in enumerate(js));ec=sum(((st>>j)&1)<<j for j in js);outside=st^ec
  if x%2:local^=(1<<12)-1
  order=np.argsort(outside,kind='stable');spl=np.r_[0,np.where(np.diff(outside[order]))[0]+1,len(st)]
  cubes.append((js,local,order,spl))
 return v,e,st,cost,T,cubes

def local_effect():
 M=np.zeros((4096,4096),dtype=np.float32)
 for ns in blocks(1).values():
  ids=[sum(z<<j for j,z in enumerate(n))for n in ns];M[np.ix_(ids,ids)]=measure(ns)
 surface=np.zeros(4096)
 for n,v in counts.items():surface[sum(z<<j for j,z in enumerate(n))]=v/720
 return M,surface

def run(L,Me,Se):
 v,e,st,cost,T,cubes=build(L);ans=[];guess=np.ones(len(st));N=len(e)
 for t in (.05,.1,.3,.6,1.):
  H=diags(cost)+t*T;val,g=eigsh(H,k=1,which='SA',v0=guess,tol=2e-11);g=abs(g[:,0]);guess=g
  E0=float(val[0]);cp=[]
  for js,local,order,spl in cubes:
   q=float(np.dot(g*g,Se[local]));p=0.
   for a,b in zip(spl,spl[1:]):
    ix=order[a:b];uu=local[ix];p+=g[ix]@(Me[np.ix_(uu,uu)]@g[ix])
   cp.append(dict(monopole_label_probability=float(p),ordered_surface_average=q))
  # independent probe: electric quadrupole (midpoints alternating along z and longitudinal axis), real.
  f=np.zeros(len(st));coeff=[]
  for j,(u,w)in enumerate(e):
   # y-directed electric flux sign with opposite x slices
   c=(w[1]-u[1])*np.cos(np.pi*(u[0]+w[0])/(2*L));coeff.append(c);f+=c*((st>>j)&1)
  f/=np.linalg.norm(coeff);f-=np.dot(g*g,f);s=f*g;m0=float(s@s);m1=float(s@(H@s-E0*s))
  A=LinearOperator(H.shape,matvec=lambda v:H@v-E0*v+g*(g@v));u,info=cg(A,s,rtol=1e-10,maxiter=3000);assert info==0
  chi=2*float(s@u)
  row=dict(t_over_Delta=t,E=E0,ground_residual=float(np.linalg.norm(H@g-E0*g)),mean_charge_density=float(g@ (cost*g)/len(v)),neutral_probability=float(np.dot(g[cost==0],g[cost==0])),cube_observables=cp,transverse_variance=m0,m1=m1,chi=chi,harmonic_mean_energy=2*m0/chi)
  ans.append(row);print(L,t,'states',len(st),row,flush=True)
 return dict(cubes=L,vertices=len(v),links=N,states=len(st),neutral_states=int(sum(cost==0)),data=ans)
if __name__=='__main__':
 M,S=local_effect();out=[]
 for L in (1,2):
  out.append(run(L,M,S));Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
