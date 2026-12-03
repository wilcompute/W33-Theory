import sys
import numpy as np
from scipy.linalg import solve
from scipy.sparse import csc_matrix,eye,kron
from scipy.sparse.linalg import splu
import wilson_wall_reference as w
def native(q):
 w.R=2.; w.MASS=1.5; w.AMP=0.
 d,p,m,*_=w.flatdata(q)
 aff=[]
 for mu in range(2):
  bp,bm=w.flatdata(q)[5][mu]; a=np.zeros_like(d); b=a.copy()
  e0,e1=w.ed[w.vol[mu]]
  for x,y in w.xy:
   if (x,y)[mu]!=w.N-1: continue
   xx,yy=((x+1)%w.N,y) if mu==0 else (x,(y+1)%w.N)
   i=2*(w.b_lut[x,y]*len(w.boundary)+w.bi[e0])
   j=2*(w.b_lut[xx,yy]*len(w.boundary)+w.bi[e1])
   a[i:i+2,j:j+2]=bp[i:i+2,j:j+2]; b[j:j+2,i:i+2]=bm[j:j+2,i:i+2]
  aff.append((a,b)); d=d-a-b
 return d,aff+[(p,m)]
def rect(q,N=16):
 U,V,_,_=w.refined_links(N,weight=0)
 d=w.Krefined(U,V,q,0.)
 aff=[]
 for mu,UV in enumerate((U,V)):
  x,y=np.indices(UV.shape)
  S=np.zeros_like(UV); filt=(x,y)[mu]==N-1;S[filt]=UV[filt]**q
  P=w.mat_shift(S,1,mu).copy()
  a=kron(P,(-w.kspin[0]+w.kspin[mu+1])/2).tocsc()
  b=kron(P.T.conj(),(-w.kspin[0]-w.kspin[mu+1])/2).tocsc()
  d=d-a-b;aff.append((a,b))
 I=eye(d.shape[0],dtype=complex)
 G=kron(eye(N*N,dtype=complex),w.kspin[0]).tocsc()
 return d,aff+[((I-G)/2,(-I-G)/2)]
def calc(mode,q,n,shift):
 d,ab=(native(q) if mode=='native' else rect(q))
 sparse=mode!='native'
 specs=[]
 for a,b in ab:
  c=(abs(a)+abs(b)).toarray() if sparse else abs(a)+abs(b)
  rows=np.flatnonzero(np.any(c>1e-12,axis=1))
  cols=np.flatnonzero(np.any(c>1e-12,axis=0))
  swap=lambda h:h[rows,:][:,cols].toarray() if sparse else h[np.ix_(rows,cols)]
  specs.append((rows,cols,swap(a),swap(b)))
 rr=np.unique(np.concatenate([a[0] for a in specs[:2]]))
 E=np.eye(d.shape[0],dtype=complex)[:,rr]
 ss=[]
 for rad in np.ndindex(n,n,n):
  ph=np.exp(2j*np.pi*(np.array(rad)+shift)/n)
  D=d.copy()
  for p,(a,b) in zip(ph,ab):D=D+p*a+p.conjugate()*b
  if sparse: factor=splu(csc_matrix(D)); lin=factor.solve
  else:
   from scipy.linalg import lu_factor,lu_solve
   factor=lu_factor(D,check_finite=False); lin=lambda rhs:lu_solve(factor,rhs,check_finite=False)
  inv=lin(E)
  az,bz=ab[-1]
  inv2=lin((1j*(ph[2]*az-ph[2].conjugate()*bz))@inv)
  (rx,cx,a,b),(ry,cy,c,f)=specs[:2]
  xx,yy=np.searchsorted(rr,rx),np.searchsorted(rr,ry)
  dx=1j*(ph[0]*a-ph[0].conjugate()*b)
  dy=1j*(ph[1]*c-ph[1].conjugate()*f)
  curl=np.einsum('ij,ji->',dx@inv[np.ix_(cx,yy)]@dy,inv2[np.ix_(cy,xx)])-np.einsum('ij,ji->',dy@inv[np.ix_(cy,xx)]@dx,inv2[np.ix_(cx,yy)])
  ss.append(curl)
 val=np.mean(ss)*np.pi
 print(mode,q,n,shift,val,'maxdensity',max(abs(np.asarray(ss)*np.pi)),flush=True)
def w1(name,q,N=256):
  d,terms=native(q) if name=='native' else rect(q)
  H=d.copy()
  for a,b in terms:H=H+a+b
  out=[]
  for a,b in terms:
    vv=[]
    for z in np.exp(2j*np.pi*np.arange(N)/N):
      D=H+(z-1)*a+(z.conjugate()-1)*b
      if name=='rect':
        fac=splu(csc_matrix(D)); ds=fac.U.diagonal()
        phase=np.prod(ds/abs(ds))
        # General LU sign: cycle decomposition parity.
        for perm in (fac.perm_r,fac.perm_c):
          visited=set(); parity=len(perm)
          for j in range(len(perm)):
            if j in visited:continue
            parity-=1
            while j not in visited:
              visited.add(j);j=perm[j]
          phase*=(-1)**(parity%2)
      else:phase=np.linalg.slogdet(D)[0]
      vv.append(phase)
    dx=np.angle(np.roll(vv,-1)/vv)
    out.append((sum(dx)/(2*np.pi),max(abs(dx))))
  print('weak',name,q,out,flush=True)


if __name__=='__main__':
 mode=sys.argv[1]; qs=[int(i) for i in sys.argv[2].split(',')]
 if sys.argv[3]=='weak':
  for q in qs:w1(mode,q)
  sys.exit(0)
 for q in qs:
  for n in map(int,sys.argv[3].split(',')):
   for a in map(float,sys.argv[4].split(',')):calc(mode,q,n,a)
