"""Magnetic Higgs vacuum under C3 restriction and actual relative Wilson overlaps."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_magnetic_higgs_vacuum.py').read_text().split('# Check analytic gradient')[0]
exec(src.replace('N=10','N=8'))
# Actual C3 representation in charge-two space; orthogonal invariant projector.
R=H.conj().T@(sections(x@C,2,seeds2)@V)/len(x)
Pr=(np.eye(12)+R+R@R)/3
e,U=eigh((Pr+Pr.conj().T)/2);assert sum(e>.5)==6
W0=U[:,-6:];assert np.linalg.norm(R@W0-W0)<1e-7
def optimize(B):
 n=B.shape[1]
 def f(t):
  y=t[:n]+1j*t[n:];r=np.linalg.norm(y);h=B@(y/r)
  val,g=quartic(h);g=2*B.conj().T@(g-2*val*h)/r
  return val,np.r_[g.real,g.imag]
 sols=[]
 for j in range(32):
  res=minimize(f,rng.normal(size=2*n),jac=True,method='L-BFGS-B',options=dict(maxiter=700,gtol=1e-9,ftol=1e-13))
  y=res.x[:n]+1j*res.x[n:];h=B@(y/np.linalg.norm(y))
  sols.append((res.fun,h))
 sols.sort(key=lambda t:t[0]);return sols[0][0],[h for v,h in sols if v-sols[0][0]<1e-7]
# Full and geometric C3-invariant vacua, no mass fit.
b1,h1=optimize(np.eye(12));b0,h0=optimize(W0)
print('quartic minima',b1,len(h1),b0,len(h0),flush=True)
dirs=[np.array([1.,2.,-1.,1.])/np.sqrt(7),np.array([2.,-1.,1.,-1.])/np.sqrt(7)]
def overlap(delta,v):
 a=sections(x+delta*v,1,seeds)@W;b=sections(x-delta*v,1,seeds)@W
 prod=np.einsum('ni,nj->nij',a,b).reshape(len(x),9)
 M0=H.conj().T@prod/len(x)
 assert np.linalg.norm(prod.conj().T@prod/len(x)-M0.conj().T@M0)<1e-7
 return M0
def mass(M,h):
 Y=(M.conj().T@h).reshape(3,3);u,s,v=np.linalg.svd(Y)
 return u,s/s[0]
rows=[]
for delta in [0,.005,.025,.1,.2]:
 A=overlap(delta,dirs[0]);B=overlap(delta,dirs[1])
 for label,hs in [('full',h1),('C3',h0)]:
  vals=[]
  for h in hs:
   u,s=mass(A,h);v,t=mass(B,h);K=(u.conj().T@v)[::-1,::-1]
   J=float(np.imag(K[0,0]*K[1,1]*K[0,1].conj()*K[1,0].conj()))
   vals.append([s[1],s[2],t[1],t[2],abs(K[0,1]),abs(K[1,2]),abs(K[0,2]),J])
  vals=np.array(vals)
  row=dict(delta=delta,vacuum=label,number=len(hs),min=vals.min(0).tolist(),median=np.median(vals,axis=0).tolist(),max=vals.max(0).tolist(),hierarchy_hits=int(np.sum(np.all(vals[:,:4]<[.05,.005,.05,.005],axis=1))))
  rows.append(row);print(row,flush=True)
# Verify best vacua against independent quadrature.
x2=np.array(list(it.product(np.arange(10)/10,repeat=4)))
H2=sections(x2,2,seeds2)@V
err=max(abs(np.mean(abs(H2@h)**4)-v) for v,h in [(b1,h1[0]),(b0,h0[0])])
print('independent quadrature error',err,flush=True)
assert err<5e-6
out=dict(full_quartic=b1,C3_quartic=b0,C3_invariant_Higgs_dimension=6,validation_error=float(err),columns=['mc/mt','mu/mt','ms/mb','md/mb','Vus','Vcb','Vub','J'],rows=rows,scope='Actual charge-two local quartic with full or C3-invariant supplied vacuum constraint, same Higgs direction for two distinct relative Wilson-line orientations. No physical joint scalar/Wilson stabilization, no independent lepton assignments or seesaw, numerical best minima not global. CKM-like mixing is comparator; degeneracy makes basis choice nonunique.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_C3_Wilson_vacuum.json').write_text(json.dumps(out,indent=2))
