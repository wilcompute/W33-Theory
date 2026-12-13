"""Large-flavor stable gauge-Yukawa-quartic fixed point: exact contraction proof + numerical continuation."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_triality_gauge_yukawa.py').read_text(encoding='utf-8').split('rng=np.random.default_rng(183)')[0])
def couplings(n):
 A=sp.Matrix([[105*n-sp.Rational(13,4),-sp.Rational(48,5)],[-sp.Rational(9,2),16*n+sp.Rational(72,5)]])
 a=sp.Rational(3,120*n-77);u,v=A.inv()*sp.ones(2,1)*(sp.Rational(1,2)+45*a)
 return a,u,v,A
def certificate(n):
 a,u,v,A=couplings(n);gamma=[105*n*u-sp.Rational(21,2)*a,16*n*v-sp.Rational(81,2)*a]
 lm=4*min(gamma)-1;lM=4*max(gamma)-1
 assert lm>0 and u>0 and v>0
 # Frobenius source norm bound from trace product inequalities.
 S=24*n*(840*u+1792*v)**2+36*a*a*1540**2
 r=2*S/lm
 # B bilinear operator <=3 ||lambda|| ||mu||, contraction ball.
 assert 3*r*r<S and 6*r<lm
 # Positive pointwise bound for -S via Weyl 112x112 mass matrix and Casimir bound.
 positive=sp.Rational(24,112)*n*min(105*u,16*v)**2-36*a*a*sp.Rational(27,2)**2
 delta=max(abs(1/lm-1),abs(1/lM-1))
 error=delta*S+3*r*r/lm
 assert positive>error
 return dict(flavors=n,quartic_ball_radius=float(r),source_norm_upper=float(S),
             positive_source_lower=float(positive),quartic_error_upper=float(error),
             potential_lower_bound=float(positive-error),quartic_jacobian_realpart_lower=float(lm-6*r),
             exact_positive_margin=str(positive-error),exact_contraction_margin=str(lm-6*r))
proof=certificate(10**13)
print('RIGOROUS CERTIFICATE', {k:v for k,v in proof.items() if not k.startswith('exact')},flush=True)
# Numerical continuation in physically orthonormal quartic tensor coordinates.
rng=np.random.default_rng(181);samples=[];der8=[];derH=[];sources=[]
for k in range(72):
 T=rng.normal(size=(8,8,8));T=sum(T.transpose(p) for p in it.permutations(range(3)))/6
 L=trpart(T);T=T-L+L*10**rng.uniform(-.8,.8);T/=np.sqrt(norm_inner(T,T))
 L=trpart(T);hh=T-L;dv=np.einsum('iik->k',T)*3/10
 samples.append(val(T))
 for D,arr in [(L,der8),(hh,derH)]:
  arr.append([sum(np.einsum(e,*[D if i==h else T for i in range(4)],optimize=True) for h in range(4)) for e in subs])
 A0=sum(z*B for z,B in zip(dv,V))/(64*np.sqrt(8));B0=mat(hh)/(64*np.sqrt(160))
 X=A0.T@A0;Y=B0.T@B0;C=A0.T@B0+B0.T@A0
 R=[np.einsum('ia,ajk->ijk',D,T)+np.einsum('ja,iak->ijk',D,T)+np.einsum('ka,ija->ijk',D,T) for D in gens]
 W=np.array([[norm_inner(A,B) for B in R] for A in R])
 sources.append([36*np.sum(W*W),-48*np.sum(X*X),-48*np.sum(Y*Y),-48*(2*np.sum(X*Y)+np.sum(C*C)),-96*np.sum(X*C),-96*np.sum(Y*C)])
Z=np.array(samples);D8=np.linalg.lstsq(Z,np.array(der8),rcond=None)[0];DH=np.linalg.lstsq(Z,np.array(derH),rcond=None)[0]
Cs0=np.linalg.lstsq(Z,np.array(sources),rcond=None)[0]
assert np.linalg.norm(D8+DH-4*np.eye(8))<1e-7
assert np.linalg.norm(Z@Cs0-np.array(sources))/np.linalg.norm(sources)<1e-8
Gmetric=json.loads((data/'toe_20261212_rg_gradient_certificate.json').read_text())['metric']
GG=np.array([[float(F(x)) for x in r] for r in Gmetric]);W=np.linalg.cholesky(GG).T;Wi=np.linalg.inv(W)
Cw=np.einsum('ia,jb,ijk,ck->abc',Wi,Wi,beta,W,optimize=True)
# For bilinear B in orthonormal coordinates, output c: Cw[a,b,c].
assert np.max(abs(Cw-Cw.transpose(1,0,2)))<1e-6
rows=[];last=None
for n in [10000,1000,300,100,50,30,20,15,10,8,6,5,4,3,2,1]:
 a,u,v,_=couplings(n);a,u,v=map(float,(a,u,v))
 gamma8=105*n*u-10.5*a;gammaH=16*n*v-40.5*a
 L0=gamma8*D8+gammaH*DH-np.eye(8)
 source0=Cs0@np.array([a*a,n*u*u,n*v*v,n*u*v,n*u**1.5*v**.5,n*u**.5*v**1.5])
 Lw=W@L0@Wi;Sw=W@source0
 if n==10000: print('DEBUG',np.linalg.cond(GG),np.linalg.norm(Cw),np.linalg.norm(Sw),np.linalg.norm(Lw),np.linalg.norm(Lw-Lw.T),np.linalg.norm(source0),np.max(abs(Z@source0)),flush=True)
 fn=lambda y:Lw@y+np.einsum('a,b,abc->c',y,y,Cw)+Sw
 jac=lambda y:Lw+2*np.einsum('b,abc->ca',y,Cw)
 seed=-np.linalg.solve(Lw,Sw) if last is None else last[1]*last[0]/n
 sol=root(fn,seed,jac=jac,tol=1e-11)
 if np.linalg.norm(fn(sol.x))>1e-7:
  for _ in range(40):
   sol=root(fn,seed+rng.normal(size=8)*max(np.linalg.norm(seed),1)/3,jac=jac,tol=1e-10)
   if np.linalg.norm(fn(sol.x))<1e-7:break
 row=dict(n=n,residual=float(np.linalg.norm(fn(sol.x))),root_found=bool(np.linalg.norm(fn(sol.x))<1e-7))
 if row['root_found']:
  last=(n,sol.x);x=Wi@sol.x
  lower=24*n*min(105*u,16*v)**2/112-36*a*a*(13.5)**2
  row.update(coefficients=x.tolist(),minimum_real_stability=float(min(np.linalg.eigvals(jac(sol.x)).real)),sample_potential_min=float(min(Z@x)),
             global_potential_lower_from_norm=float(lower-np.linalg.norm(sol.x+Sw)))
 rows.append(row);print('flavor',n,row,flush=True)
(data/'toe_20261212_large_flavor_fixed_point.json').write_text(json.dumps(dict(rigorous=proof,numerical_continuation=rows,
 scope='flavor-symmetric two-Yukawa and eight real invariant quartic ansatz, one-loop 4-epsilon; no higher-loop or physical particle census claim'),indent=2),encoding='utf-8')
