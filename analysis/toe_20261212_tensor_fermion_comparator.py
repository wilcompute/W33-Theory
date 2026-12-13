"""Alternative 8v+35v tensor fermions; exact Yukawa contractions, 4D obstruction and quartic continuation."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_triality_gauge_yukawa.py').read_text(encoding='utf-8').split('rng=np.random.default_rng(183)')[0])
eye=np.eye(8,dtype=int);vv=[];hh=[];ww=[]
for v0 in eye:
 M=8*(np.einsum('ij,k->ijk',eye,v0)+np.einsum('ik,j->ijk',eye,v0))-2*np.einsum('jk,i->ijk',eye,v0)
 vv.append(M.reshape(8,64))
for p in it.combinations_with_replacement(range(8),3):
 T=np.zeros((8,8,8),int);perm=set(it.permutations(p))
 for a0 in perm:T[a0]=1
 t=np.einsum('iik->k',T);U=10*T-np.einsum('ij,k->ijk',eye,t)-np.einsum('ik,j->ijk',eye,t)-np.einsum('jk,i->ijk',eye,t)
 hh.append(U.reshape(8,64));ww.append(F(1,100*len(perm)))
sets2=[(vv,[F(1,256)]*8),(hh,ww)];den=38400
P=8*(np.einsum('ik,jl->ijkl',eye,eye)+np.einsum('il,jk->ijkl',eye,eye)).reshape(64,64)-2*np.outer(eye.ravel(),eye.ravel())
assert np.array_equal(P@P,16*P) and np.trace(P)==16*35
coef=[];traces=[];details=[]
for i,rep in enumerate([vv[0],hh[0]]):
 row=[];trrow=[]
 for j0,(mats,w) in enumerate(sets2):
  nums=[int(v*den) for v in w];assert all(F(v,den)==q for v,q in zip(nums,w))
  a0=sum(v*(M@M.T) for v,M in zip(nums,mats));b0=sum(v*(M.T@M) for v,M in zip(nums,mats));ca=F(int(np.trace(a0)),den*8);cb=F(int(np.trace(b0)),den*35)
  assert np.array_equal(a0*ca.denominator,eye*(ca.numerator*den));assert np.array_equal(b0*cb.denominator*16,P*(cb.numerator*den))
  c=sum(2*v*(M@rep.T@M) for v,M in zip(nums,mats));t=sum(2*v*int(np.sum(rep*M))*M for v,M in zip(nums,mats));norm=int(np.sum(rep*rep));x0=F(int(np.sum(rep*c)),den*norm);y0=F(int(np.sum(rep*t)),den*norm)
  assert np.array_equal(c*x0.denominator,rep*(x0.numerator*den));assert np.array_equal(t*y0.denominator,rep*(y0.numerator*den))
  row.append((ca+cb)/2+x0);trrow.append(y0);details.append([i,j0,*map(str,[ca,cb,x0,y0])])
 coef.append(row);traces.append(trrow)
assert coef==[[F(55,16),F(15)],[F(75,16),F(9)]] and traces==[[F(35,4),0],[0,2]]
N,m=sp.symbols('N m',nonnegative=True);AA=sp.Matrix(coef)+N*sp.Matrix(traces);b0=(77-44*N)/6;b1=-1167-387*N
null=[]
for active in [(),(0,),(1,),(0,1)]:
 q=sp.zeros(2,1)
 if active:
  for i,x0 in zip(active,AA.extract(active,active).inv()*sp.ones(len(active),1)*sp.Rational(69,2)):q[i]=x0
 D0=sp.factor(N*sp.Rational(23,56)*(35*q[0]+112*q[1]));eff=sp.factor(b1+D0)
 num,dd=sp.fraction(sp.factor(-eff.subs(N,m+2)))
 assert all(v>0 for v in sp.Poly(num,m).all_coeffs()) and all(v>0 for v in sp.Poly(dd,m).all_coeffs())
 null.append(dict(active=active,Yukawa_over_g2=list(map(lambda x:str(sp.factor(x)),q)),effective_b1=str(eff)))
print('ALTERNATIVE YUKAWA',coef,traces,null,flush=True)
# Reconstruct only new fermion source, using same scalar tensor normalization.
rng=np.random.default_rng(1122);Z=[];S=[]
for k in range(80):
 T=rng.normal(size=(8,8,8));T=sum(T.transpose(p) for p in it.permutations(range(3)))/6
 L=trpart(T);T=T-L+L*10**rng.uniform(-.9,.9);T/=np.sqrt(norm_inner(T,T))
 L=trpart(T);H0=T-L;dv=np.einsum('iik->k',T)*3/np.sqrt(800)
 M0=sum(z*B0 for z,B0 in zip(dv,vv))/16;M1=H0.reshape(8,64)/np.sqrt(160)
 X=M0@M0.T;Y=M1@M1.T;C=M0@M1.T+M1@M0.T
 Z.append(val(T));S.append([-48*np.sum(X*X),-48*np.sum(Y*Y),-48*(2*np.sum(X*Y)+np.sum(C*C)),-96*np.sum(X*C),-96*np.sum(Y*C)])
Z=np.array(Z);S=np.array(S);Csrc=np.linalg.lstsq(Z,S,rcond=None)[0]
err=np.linalg.norm(Z@Csrc-S)/np.linalg.norm(S);assert err<1e-8
cert=json.loads((data/'toe_20261212_exact_gauge_quartic_certificate.json').read_text())
D8=np.array([[float(F(x)) for x in r] for r in cert['D8']]);DH=4*np.eye(8)-D8
gsrc=np.array([float(F(r[0])) for r in cert['source_coefficients']])
Gmetric=json.loads((data/'toe_20261212_rg_gradient_certificate.json').read_text())['metric']
GG=np.array([[float(F(x)) for x in r] for r in Gmetric]);W=np.linalg.cholesky(GG).T;Wi=np.linalg.inv(W)
Cw=np.einsum('ia,jb,ijk,ck->abc',Wi,Wi,beta,W,optimize=True)
rows=[];last=None
for n in [10000,1000,300,100,60,40,30,25,20,18,16,14,12,10,8,6,5,4,3,2]:
 a=3/(44*n-77);A0=np.array(AA.subs(N,n),float)
 u,v=np.linalg.solve(A0,np.ones(2)*(.5+34.5*a))
 if min(u,v)<=0:rows.append(dict(n=n,root_found=False,positive_Yukawas=False));continue
 gamma8=8.75*n*u-10.5*a;gammaH=2*n*v-40.5*a
 L0=gamma8*D8+gammaH*DH-np.eye(8);source0=gsrc*a*a+Csrc@np.array([n*u*u,n*v*v,n*u*v,n*u**1.5*v**.5,n*u**.5*v**1.5])
 Lw=W@L0@Wi;Sw=W@source0
 fn=lambda y:Lw@y+np.einsum('a,b,abc->c',y,y,Cw)+Sw
 jac=lambda y:Lw+2*np.einsum('b,abc->ca',y,Cw)
 seed=-np.linalg.solve(Lw,Sw) if last is None else last[1]*last[0]/n
 sol=root(fn,seed,jac=jac,tol=1e-10)
 if np.linalg.norm(fn(sol.x))>1e-7:
  for _ in range(30):
   sol=root(fn,seed+rng.normal(size=8)*max(np.linalg.norm(seed),.01)/3,jac=jac,tol=1e-10)
   if np.linalg.norm(fn(sol.x))<1e-7:break
 row=dict(n=n,positive_Yukawas=True,root_found=bool(np.linalg.norm(fn(sol.x))<1e-7),residual=float(np.linalg.norm(fn(sol.x))))
 if row['root_found']:
  last=(n,sol.x);x=Wi@sol.x;ev=np.linalg.eigvals(jac(sol.x)).real
  row.update(coefficients=x.tolist(),min_quartic_stability=float(min(ev)),sample_min=float(min(Z@x)),total_Weyl_components=43*n)
 rows.append(row);print('N',n,{k:v for k,v in row.items() if k!='coefficients'},flush=True)
(data/'toe_20261212_tensor_fermion_comparator.json').write_text(json.dumps(dict(fermion_dims=[8,35],b0=str(b0),b1=str(b1),contractions=details,
 Yukawa_matrix=str(AA),nullclines=null,source_reconstruction_relative_residual=float(err),quartic_continuation=rows,
 scope='exact tensor Yukawa contractions and 4D two-loop/one-loop sign obstruction; numerical quartic continuation only, no exact global positivity certificate'),indent=2),encoding='utf-8')
