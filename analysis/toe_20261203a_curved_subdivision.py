import numpy as np,json,itertools
from numpy.polynomial.legendre import leggauss
nodes,w=leggauss(20);nodes=(nodes+1)/2;w=w/2
u,v,t=np.meshgrid(nodes,nodes,nodes,indexing='ij');weights=(w[:,None,None]*w[None,:,None]*w[None,None,:]*(1-u)**2*(1-v)).ravel()
L=np.array([u,(1-u)*v,(1-u)*(1-v)*t,(1-u)*(1-v)*(1-t)]).reshape(4,-1)
E=list(itertools.combinations(range(4),2))
def measure(V):
 X=V.T;gram=V@V.T;inv=np.linalg.inv(gram);vol=abs(np.linalg.det(X))*np.dot(weights,np.sum((X@L)**2,axis=0)**-2);angles={};lengths={}
 for i,j in E:
  k,l=[a for a in range(4) if a not in (i,j)];angles[i,j]=np.arccos(np.clip(-inv[k,l]/np.sqrt(inv[k,k]*inv[l,l]),-1,1));lengths[i,j]=np.arccos(np.clip(gram[i,j],-1,1))
 return vol,angles,lengths
def calc(V,b):
 v=b@V;v/=np.linalg.norm(v);W=np.vstack([V,v]);vol0,ang0,len0=measure(V);vol=0;sumang={e:0. for e in itertools.combinations(range(5),2)};lengths={}
 for omit in range(4):
  inds=[j for j in range(4) if j!=omit]+[4];vol1,a,l=measure(W[inds]);vol+=vol1
  for e in E:
   key=tuple(sorted(inds[j] for j in e));sumang[key]+=a[e];lengths[key]=l[e]
 S0=sum(len0[e]*(np.pi-ang0[e]) for e in E)+2*vol0
 S=sum(lengths[e]*((2*np.pi if 4 in e else np.pi)-a) for e,a in sumang.items())+2*vol
 return dict(volume_error=float(vol-vol0),interior_deficit=max(abs(2*np.pi-a) for e,a in sumang.items() if 4 in e),boundary_angle_error=max(abs(sumang[e]-ang0[e]) for e in E),action_error=float(S-S0),volume=float(vol0))
rng=np.random.default_rng(20261203);rows=[]
for scale in [.3,.7,1.2]:
 V=np.vstack([np.array([1.,0,0,0]),np.column_stack([np.ones(3),scale*np.eye(3)])]);V/=np.linalg.norm(V,axis=1)[:,None]
 for b in [np.ones(4)/4]+[rng.dirichlet(np.ones(4)*2) for _ in range(5)]:rows.append(calc(V,b))
subdivision=dict(cases=len(rows),max_volume_error=max(abs(r['volume_error']) for r in rows),max_deficit=max(r['interior_deficit'] for r in rows),max_boundary_error=max(r['boundary_angle_error'] for r in rows),max_action_error=max(abs(r['action_error']) for r in rows),rows=rows)
def deficits(V,r):
 gram=np.eye(5);gram[:4,:4]=V@V.T;gram[:4,4]=gram[4,:4]=np.cos(r);d=np.full(4,2*np.pi)
 for omit in range(4):
  inds=[j for j in range(4) if j!=omit]+[4];inv=np.linalg.inv(gram[np.ix_(inds,inds)])
  for j in range(3):
   k,l=[a for a in range(3) if a!=j];d[inds[j]]-=np.arccos(np.clip(-inv[k,l]/np.sqrt(inv[k,k]*inv[l,l]),-1,1))
 return d
rng=np.random.default_rng(20261203);hrows=[]
for scale in [.3,.7,1.2]:
 V=np.vstack([np.array([1.,0,0,0]),np.column_stack([np.ones(3),scale*np.eye(3)])]);V/=np.linalg.norm(V,axis=1)[:,None]
 for b in [np.ones(4)/4]+[rng.dirichlet(np.ones(4)*3) for _ in range(3)]:
  v=b@V;v/=np.linalg.norm(v);r=np.arccos(V@v);_,_,vt=np.linalg.svd(v[None,:]);J=-(V@vt[1:].T)/np.sin(r[:,None]);H=[]
  for eps in [1e-5,2e-6]:
   h=np.column_stack([(deficits(V,r+eps*e)-deficits(V,r-eps*e))/(2*eps) for e in np.eye(4)]);ev=np.linalg.eigvalsh((h+h.T)/2);H.append(dict(eps=eps,eigenvalues=ev.tolist(),relative_tangent_residual=float(np.linalg.norm(h@J)/(np.linalg.norm(h)*np.linalg.norm(J))),relative_symmetry_residual=float(np.linalg.norm(h-h.T)/np.linalg.norm(h))))
  hrows.append(dict(scale=scale,stationary_defect=float(max(abs(deficits(V,r)))),hessians=H))
print(json.dumps(dict(subdivision=subdivision,hessian=dict(hessian_cases=len(hrows),max_stationary=max(r['stationary_defect'] for r in hrows),max_tangent_residual=max(r['hessians'][1]['relative_tangent_residual'] for r in hrows),max_null_ratio=max(sorted(abs(np.array(r['hessians'][1]['eigenvalues'])))[2]/max(abs(np.array(r['hessians'][1]['eigenvalues']))) for r in hrows),rows=hrows)),indent=2))
