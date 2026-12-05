"""Exact matched longitudinal, winding and independent magnetic spectral controls."""
import numpy as np,itertools as it,json,math
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components

def graph(dim,periodic):
 sites=list(it.product(range(2),repeat=dim));idx={v:i for i,v in enumerate(sites)}
 sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
 E=[(v,a) for v in sites for a in range(dim) if periodic or v[a]==0];ei={x:i for i,x in enumerate(E)};B=np.zeros((len(sites),len(E)),int)
 for j,(v,a) in enumerate(E):B[idx[v],j]=1;B[idx[sh(v,a)],j]=-1
 P=[]
 for v in sites:
  for a,b in it.combinations(range(dim),2):
   if not periodic and (v[a] or v[b]):continue
   p=np.zeros(len(E),int)
   for e,c in [((v,a),1),((sh(v,a),b),1),((sh(v,b),a),-1),((v,b),-1)]:p[ei[e]]+=c
   P.append(p)
 P=np.array(P);assert not np.any(B@P.T)
 F=np.array([[int(a==b) for v,a in E] for b in range(dim)])
 return sites,idx,E,ei,B,P,F

def sector(g,S,x0,U,J,periodic,spectra=False):
 sites,idx,E,ei,B,P,F=g;n=len(E);K=S*(S+1);q=B@x0;total=F@x0
 tree=[];parent=list(range(len(sites)))
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 for j in range(n):
  a,b=np.flatnonzero(B[:,j]);a,b=root(a),root(b)
  if a!=b:parent[a]=b;tree.append(j)
 chords=[j for j in range(n) if j not in tree];A=np.rint(np.linalg.inv(B[:-1,tree])).astype(int);assert np.array_equal(B[:-1,tree]@A,np.eye(len(tree)))
 xs=np.zeros(((2*S+1)**len(chords),n),int);xs[:,chords]=list(it.product(range(-S,S+1),repeat=len(chords)));xs[:,tree]=(q[:-1]-xs[:,chords]@B[:-1,chords].T)@A.T
 xs=xs[np.max(abs(xs),axis=1)<=S];assert np.all(xs@B.T==q)
 if periodic:xs=xs[np.all(xs@F.T==total,axis=1)]
 nst=len(xs);index={tuple(x):i for i,x in enumerate(xs)};row=[];col=[];amp=[];mdata=[];md2=[]
 ev,vec=np.linalg.eigh(P.T@P);f=vec[:,np.flatnonzero(ev>1e-8)[0]];k=math.sqrt(ev[ev>1e-8][0]);pf=P@f
 for i,x in enumerate(xs):
  for p,cp in zip(P,pf):
   y=x+p;j=index.get(tuple(y))
   if j is None:continue
   mask=p!=0;w=np.prod(np.sqrt(1-x[mask]*y[mask]/K));row.extend([j,i]);col.extend([i,j]);amp.extend([w,w]);mdata.extend([1j*cp*w,-1j*cp*w]);z=1+sum(x[mask]**2+y[mask]**2)/(8*K);md2.extend([1j*cp*w*z,-1j*cp*w*z])
 A=coo_matrix((amp,(row,col)),shape=(nst,nst)).tocsr();H=diags(U/2*np.sum(xs*xs,axis=1))-J*A
 assert connected_components(A,directed=False)[0]==1
 z,V=eigh(H.toarray());E0=z[0];ground=V[:,0]
 out=dict(states=nst,charge=q.tolist(),total_flux=total.tolist(),energy=float(E0),gap=float(z[1]-z[0]))
 if spectra:
  B1=coo_matrix((mdata,(row,col)),shape=(nst,nst)).tocsr();B2=coo_matrix((md2,(row,col)),shape=(nst,nst)).tocsr();O=xs@f;u=O*ground;v=B1@ground;w=B2@ground;w-=v*(np.vdot(v,w)/np.vdot(v,v));assert np.linalg.norm((H@u-E0*u)*1j-J*v)<1e-8
  def spec(a):
   a=a-ground*np.vdot(ground,a);ww=abs(V.T@a)**2;W=ww.sum()
   if W<1e-20:return dict(weight=float(W),centroid=None,variance=None,lowest=None,lowest_fraction=None)
   p=ww/W;m1=p@(z-E0);m2=p@(z-E0)**2;lo=min((z-E0)[p>1e-9]);return dict(weight=float(W),centroid=float(m1),variance=float(m2-m1*m1),lowest=float(lo),lowest_fraction=float(p[abs(z-E0-lo)<1e-8].sum()))
  out.update(k=k,electric=spec(u),current=spec(v),independent_magnetic=spec(w));out['U_dynamic']=out['electric']['lowest']/(2*out['electric']['weight'])
 return out

def run():
 out=[]
 for dim,per in [(2,True),(3,False)]:
  g=graph(dim,per);sites,idx,E,ei,B,P,F=g
  for S in (1,2):
   U=1/3;J=1.;zero=np.zeros(len(E),int);a=sector(g,S,zero,U,J,per,True);rows=[]
   for n in range(1,dim+1) if not per else (1,):
    x=zero.copy();v=(0,)*dim
    for d in range(n):x[ei[(v,d)]]=1;v=tuple(t+int(i==d) for i,t in enumerate(v))
    rows.append(('point'+str(n),x))
   x=zero.copy();x[ei[((0,)*dim,0)]]=1;x[ei[(tuple(int(i==1) for i in range(dim)),0)]]=1;rows.append(('distributed',x))
   if per:
    for n in (1,2):
     x=zero.copy();x[ei[((0,0),0)]]=n;x[ei[((1,0),0)]]=n
     if n<=S:rows.append(('winding'+str(n),x))
   for name,x in rows:
    b=sector(g,S,x,U,J,per);q=B@x;G=float(q@np.linalg.pinv(B@B.T)@q/2);harm=float(np.sum((F@x)**2)/(2*len(sites))) if per else 0.;b.update(name=name,cost=b['energy']-a['energy'],G=G,harmonic=harm,U_inferred=(b['energy']-a['energy'])/(G+harm))
    if name=='winding1':a['U_winding']=b['U_inferred']
    b.pop('charge');b.pop('total_flux');out.append(dict(dim=dim,periodic=per,S=S,source=b))
   out.append(dict(dim=dim,periodic=per,S=S,neutral=a));print(dim,per,S,a,flush=True)
 return out
if __name__=='__main__':
 x=run();(Path(__file__).resolve().parents[1]/'data/toe_20261204_exact_maxwell.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x))
