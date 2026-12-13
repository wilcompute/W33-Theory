"""Bounded magnetic Higgs radial potential: test concentrated fixed-norm branch."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_higgs_vacuum.py').read_text().split('# Check analytic gradient')[0].replace('N=10','N=8'))
# V=a||h||² - int|Hh|⁴ + int|Hh|⁶. Coefficients chosen as units,
# positive sextic ensures boundedness. At a>=1/4 origin is global.
def bg(h):
 f=H@h;r=abs(f)**2
 b=float(np.mean(r*r));g=float(np.mean(r*r*r))
 db=H.conj().T@(2*r*f)/len(x);dg=H.conj().T@(3*r*r*f)/len(x)
 return b,g,db,dg
def norm_obj(t,k):
 h=t[:12]+1j*t[12:];r=np.linalg.norm(h);h/=r
 b,g,db,dg=bg(h)
 if k=='concentrated':val=-b;d=-db
 elif k=='threshold':val=-b*b/g;d=-2*b/g*db+b*b/g**2*dg
 else:val=-b**3/g**2;d=-3*b*b/g**2*db+2*b**3/g**3*dg
 d=2*(d-np.vdot(h,d).real*h)/r
 return val,np.r_[d.real,d.imag]
def ratio(h):
 s=np.linalg.svd(ymat(h),compute_uv=False);return (s/s[0]).tolist()
rng=np.random.default_rng(117)
shapes={}
for k in ['concentrated','threshold','a0']:
 sol=[]
 for j in range(20):
  res=minimize(lambda t:norm_obj(t,k),rng.normal(size=24),jac=True,method='L-BFGS-B',options=dict(maxiter=500,gtol=1e-9,ftol=1e-12))
  h=res.x[:12]+1j*res.x[12:];h/=np.linalg.norm(h);sol.append((res.fun,h))
 sol.sort(key=lambda p:p[0]);h=sol[0][1];b,g,_,_=bg(h)
 shapes[k]=dict(beta=b,gamma=g,critical_a=b*b/(4*g),a0_energy=-4*b**3/(27*g*g),Yukawa_ratios=ratio(h),h=h)
 print(k,{k:v for k,v in shapes[k].items() if k!='h'},flush=True)
def energy(t,a):
 h=t[:12]+1j*t[12:];b,g,db,dg=bg(h)
 val=a*np.vdot(h,h).real-b+g;d=2*(a*h-db+dg)
 return val,np.r_[d.real,d.imag]
def init(h,a):
 b,g,_,_=bg(h);r=(b+np.sqrt(max(0,b*b-3*a*g)))/(3*g)
 return np.r_[h.real,h.imag]*np.sqrt(r)
rows=[]
for a in [-.1,0,.1,.15,.2,.23]:
 sol=[(0.,np.zeros(12,complex))]
 starts=[init(y['h'],a) for y in shapes.values()]+[rng.normal(size=24)*.15 for _ in range(16)]
 for t in starts:
  res=minimize(lambda t:energy(t,a),t,jac=True,method='L-BFGS-B',options=dict(maxiter=500,gtol=1e-9,ftol=1e-13))
  h=res.x[:12]+1j*res.x[12:];sol.append((res.fun,h))
 sol.sort(key=lambda p:p[0]);v,h=sol[0];r=float(np.vdot(h,h).real)
 row=dict(a=a,min_energy=float(v),norm_squared=r,Yukawa_ratios=ratio(h) if r>1e-8 else None)
 if r>1e-8:
  b,g,_,_=bg(h/np.sqrt(r));row.update(beta=b,gamma=g,radial_stationary_residual=abs(a-2*b*r+3*g*r*r))
 rows.append(row);print(row,flush=True)
# Independent integration validation of the three optimized shape directions.
x2=np.array(list(it.product(np.arange(10)/10,repeat=4)));H2=sections(x2,2,seeds2)@V
err=0.
for q in shapes.values():
 h=q.pop('h');r=abs(H2@h)**2
 err=max(err,abs(np.mean(r*r)-q['beta']),abs(np.mean(r**3)-q['gamma']))
assert err<.001
out=dict(shape_optimizations=shapes,radial_potential_rows=rows,validation_max_moment_error=float(err),global_origin_for_a_ge_quarter=True,
 scope='Actual 12 magnetic charge-two modes, supplied local bounded potential a||H||²-int|H|⁴+int|H|⁶, radial norm varied rather than imposed. Numerical multistart minima, not globally certified. No independent physical Wilson stabilization, sextic coefficient derivation, hierarchy fit or SM potential.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_bounded_magnetic_radial_vacuum.json').write_text(json.dumps(out,indent=2))
