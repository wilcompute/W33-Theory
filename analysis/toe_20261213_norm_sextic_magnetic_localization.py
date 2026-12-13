"""Bounded integrated-norm sextic and magnetic coherent-state rank obstruction."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_higgs_vacuum.py').read_text().split('# Check analytic gradient')[0].replace('N=10','N=8'))
# V=a r-beta r²+g r³ with global norm sextic r³, not local moment.
# For every r>0 maximization of beta minimizes shape energy exactly.
# a=0,g=1 => r*=2beta/3 and Vmin=-4beta³/27.
def f(t):
 v,g=fun(t);return -v,-g
sol=[]
for j in range(36):
 res=minimize(f,rng.normal(size=24),jac=True,method='L-BFGS-B',options=dict(maxiter=600,gtol=1e-9,ftol=1e-13))
 h=res.x[:12]+1j*res.x[12:];h/=np.linalg.norm(h)
 sol.append((-res.fun,h))
sol.sort(key=lambda t:-t[0]);best=sol[0][0];hs=[h for v,h in sol if best-v<1e-7]
print('localized',best,len(hs),flush=True)
dirs=[np.array([1.,2.,-1.,1.])/np.sqrt(7),np.array([2.,-1.,1.,-1.])/np.sqrt(7)]
def overlap(delta,v):
 a=sections(x+delta*v,1,seeds)@W;b=sections(x-delta*v,1,seeds)@W
 prod=np.einsum('ni,nj->nij',a,b).reshape(len(x),9)
 M0=H.conj().T@prod/len(x)
 assert np.linalg.norm(prod.conj().T@prod/len(x)-M0.conj().T@M0)<1e-7
 return M0
def Y(M,h):return (M.conj().T@h).reshape(3,3)
# Coherent Higgs is reproducing-kernel coefficient vector conj(H(y)).
y=np.array([[.173,.291,.381,.112]])
hc=(sections(y,2,seeds2)@V).ravel().conj();hc/=np.linalg.norm(hc)
rows=[]
for delta in [0,.002,.005,.01,.025,.05]:
 A=overlap(delta,dirs[0]);B=overlap(delta,dirs[1])
 coherent=np.linalg.svd(Y(A,hc),compute_uv=False)
 assert coherent[1]/coherent[0]<1e-7
 vals=[]
 for h in hs:
  u,s,_=np.linalg.svd(Y(A,h));v,t,_=np.linalg.svd(Y(B,h));K=(u.conj().T@v)[::-1,::-1]
  J=np.imag(K[0,0]*K[1,1]*K[0,1].conj()*K[1,0].conj())
  vals.append([s[1]/s[0],s[2]/s[0],t[1]/t[0],t[2]/t[0],abs(K[0,1]),abs(K[1,2]),abs(K[0,2]),J])
 a=np.array(vals)
 row=dict(delta=delta,min=a.min(0).tolist(),median=np.median(a,0).tolist(),max=a.max(0).tolist(),coherent_ratios=(coherent/coherent[0]).tolist(),broad_hierarchy_hits=int(np.sum(np.all(a[:,:4]<[.08,.005,.08,.005],axis=1))))
 rows.append(row);print(row,flush=True)
# Check actual shape moment on independent grid.
x2=np.array(list(it.product(np.arange(10)/10,repeat=4)));H2=sections(x2,2,seeds2)@V
err=max(abs(np.mean(abs(H2@h)**4)-best) for h in hs)
assert err<1e-5
out=dict(best_beta=best,number_of_best_shapes=len(hs),radial_norm_squared=2*best/3,radial_energy=-4*best**3/27,validation_error=float(err),columns=['up_middle','up_light','down_middle','down_light','Vus','Vcb','Vub','J'],rows=rows,
 scope='Supplied positive integrated norm sextic, nonlocal on internal torus but local in reduced fields, gives bounded potential and exactly favors quartic maximizers at fixed radius. Numeric multistart, no global beta certificate, no derivation of norm sextic, no Wilson stabilization. Exact coherent reproducing-kernel state yields rank-one products for all relative displacements, tested numerically. No physical sector assignment or realistic fit.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_norm_sextic_magnetic_localization.json').write_text(json.dumps(out,indent=2))
