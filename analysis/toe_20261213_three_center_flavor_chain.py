"""Three magnetic coherent centers and dynamical chain hierarchy."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_higgs_vacuum.py').read_text().split('# Check analytic gradient')[0].replace('N=10','N=8'))
# Choose well centers solely for independent matter evaluation, not mass ratios.
rng=np.random.default_rng(846)
ys=rng.random((90,4));Pys=sections(ys,1,seeds)@W
best=(-1,None)
for i,j,k in it.combinations(range(90),3):
 Q=Pys[[i,j,k]];val=abs(np.dot(Q[0],np.cross(Q[1],Q[2])))
 if val>best[0]:best=(val,[i,j,k])
y=ys[best[1]]
K2=(sections(y,2,seeds2)@V).conj().T
K2/=np.linalg.norm(K2,axis=0)
assert np.linalg.matrix_rank(K2)==3
# Chain couplings carry coherent overlap phases (parallel transport).
c01=np.vdot(K2[:,0],K2[:,1]);c12=np.vdot(K2[:,1],K2[:,2])
ph=[c01/abs(c01),c12/abs(c12)]
# Supplied reduced potential V=c†A c+(c†c)^2, A has one negative eigenvalue.
# Extra orthogonal Higgs modes have positive mass. This selects a global
# minimum in coefficient coordinates, not the local torus quartic.
def vacuum(e):
 A=np.diag([-1.,1.,1.]).astype(complex)
 for i,p in enumerate(ph):A[i,i+1]=-e*p;A[i+1,i]=-e*p.conjugate()
 s,U=np.linalg.eigh(A);assert s[0]<0 and s[1]>0
 c=np.sqrt(-s[0]/2)*U[:,0]
 assert np.linalg.norm(A@c+2*np.vdot(c,c).real*c)<1e-12
 return c,float(-s[0]**2/4)
dirs=[np.array([1.,2.,-1.,1.])/np.sqrt(7),np.array([2.,-1.,1.,-1.])/np.sqrt(7)]
def product(delta,v):
 a=sections(x+delta*v,1,seeds)@W;b=sections(x-delta*v,1,seeds)@W
 return H.conj().T@np.einsum('ni,nj->nij',a,b).reshape(len(x),9)/len(x)
def evals(delta,v):return sections(y+delta*v,1,seeds)@W,sections(y-delta*v,1,seeds)@W
delta=.006
maps=[product(delta,v) for v in dirs]
norms=np.linalg.norm(sections(y,2,seeds2)@V,axis=1)
rows=[]
for e in [.005,.01,.02,.04,.08,.16]:
 c,energy=vacuum(e);h=K2@c
 mats=[]
 for A,v in zip(maps,dirs):
  Y=(A.conj().T@h).reshape(3,3);P0,P1=evals(delta,v)
  Yexact=P0.conj().T@np.diag(c/norms)@P1.conj()
  assert np.linalg.norm(Y-Yexact)<1e-8
  assert abs(np.linalg.det(Y)-np.linalg.det(P0.conj().T)*np.prod(c/norms)*np.linalg.det(P1.conj()))<1e-10
  U,s,_=np.linalg.svd(Y);mats.append((U,s/s[0]))
 U,s=mats[0];V0,t=mats[1];Mix=(U.conj().T@V0)[::-1,::-1]
 Jcp=np.imag(Mix[0,0]*Mix[1,1]*Mix[0,1].conj()*Mix[1,0].conj())
 row=dict(epsilon=e,coefficient_ratios=(abs(c)/abs(c[0])).tolist(),energy=energy,up=s.tolist(),down=t.tolist(),up_middle_over_epsilon=float(s[1]/e),up_light_over_epsilon2=float(s[2]/e**2),mixing=[float(abs(Mix[0,1])),float(abs(Mix[1,2])),float(abs(Mix[0,2]))],J=float(Jcp))
 rows.append(row);print(row,flush=True)
assert max(r['up_light_over_epsilon2'] for r in rows[:4])/min(r['up_light_over_epsilon2'] for r in rows[:4])<1.1
# Conditional Wilson potential: actual fixed-vacuum fermionic determinant
# at supplied mass scale, compare signs / alignment, not a derived effective potential.
out=dict(centers=y.tolist(),matter_evaluation_det=float(best[0]),coherent_Gram_abs=np.abs(K2.conj().T@K2).tolist(),relative_Wilson_delta=delta,rows=rows,
 scope='Three actual coherent magnetic Higgs centers chosen by matter evaluation independence; supplied stable reduced three-coefficient chain quadratic plus norm quartic, orthogonal complement positive mass. Analytic global minimizer in supplied coefficient coordinates; hierarchy epsilon and epsilon², exact determinant product. No derivation of three-well potential or Wilson stabilization, no fit or physical family assignment.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_three_center_flavor_chain.json').write_text(json.dumps(out,indent=2))
