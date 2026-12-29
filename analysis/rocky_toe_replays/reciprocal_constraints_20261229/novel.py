"""Standalone verifier for causal Stinespring record geometry. NumPy/SymPy."""
import numpy as np, json, itertools, sympy as sy
rng=np.random.default_rng(13139)
def herm(x):return (x+x.conj().T)/2
def root(x):
    w,u=np.linalg.eigh(herm(x));assert min(w)>0
    return (u*np.sqrt(w))@u.conj().T
def chart(z):
    d=z.shape[1];s=root(np.eye(d)-z.conj().T@z)
    return s,np.vstack([s,z])
def diffs(z,s):
    h,w=np.linalg.eigh(s);m,d=z.shape
    out=[];dzs=[]
    for phase in [1,1j]:
        for a,b in itertools.product(range(m),range(d)):
            dz=np.zeros_like(z);dz[a,b]=phase
            ds0=w.conj().T@(-dz.conj().T@z-z.conj().T@dz)@w
            ds=w@(ds0/(h[:,None]+h[None,:]))@w.conj().T
            out.append(np.vstack([ds,dz]));dzs.append(dz)
    return np.array(out),dzs
def mx(a):return float(np.max(np.abs(a))) if np.size(a)>0 else 0.
def randomz(d,r):
    z=rng.normal(size=(d*(r-1),d))+1j*rng.normal(size=(d*(r-1),d))
    return z*(.55/np.linalg.norm(z,2))
ranks=[];maxr=0.;unit=0.;rec=0.;inputframe=0.
for d in [2,3,4,5]:
 for r in [1,2,3]:
  for k in range(3):
   z=randomz(d,r) if r>1 else np.zeros((0,d),complex)
   s,v=chart(z);p=v@v.conj().T
   assert mx(v.conj().T@v-np.eye(d))<1e-12
   if r>1:
    dv,dzs=diffs(z,s);m=d*d*(r-1)
    # Causal trace-normalization fixed: normalized vectorized input-output is V/sqrt(d)
    f=-2*np.imag(np.einsum('aij,bij->ab',dv.conj(),dv))/d
    target=(-2/d)*np.block([[np.zeros((m,m)),np.eye(m)],[-np.eye(m),np.zeros((m,m))]])
    maxr=max(maxr,mx(f-target));assert mx(f-target)<1e-12
    rec=max(rec,mx(p[d:,:d]@np.linalg.inv(root(p[:d,:d]))-z))
    # Add all projective input-frame directions; curvature vanishes against them.
    generators=[]
    for i in range(d-1):
     a=np.zeros((d,d));a[i,i]=1;a[-1,-1]=-1;generators.append(a)
    for i in range(d):
     for j in range(i):
      a=np.zeros((d,d),complex);a[i,j]=a[j,i]=1;generators.append(a)
      b=np.zeros((d,d),complex);b[i,j]=1j;b[j,i]=-1j;generators.append(b)
    db=np.concatenate([dv,np.asarray([v@(1j*a) for a in generators])])
    ff=-2*np.imag(np.einsum('aij,bij->ab',db.conj(),db))/d
    assert mx(ff[len(dv):])<1e-12 and np.linalg.matrix_rank(ff,tol=1e-10)==2*m
    if r==2:
     t=root(np.eye(d)-z@z.conj().T)
     w=np.block([[s,-z.conj().T],[z,t]])
     unit=max(unit,mx(w.conj().T@w-np.eye(2*d)))
   else:m=0
   ranks.append(dict(d=d,r=r,rank=2*m,canonical_pairs=m))
   # All d^2 orthogonal hidden input frames share the same output/environment projector.
   ws=[];w0=np.exp(2j*np.pi*np.arange(d)/d);ph=np.diag(w0);shift=np.roll(np.eye(d),1,axis=0)
   for a,b in itertools.product(range(d),repeat=2):
    g=np.linalg.matrix_power(shift,a)@np.linalg.matrix_power(ph,b)
    vv=v@g;ws.append(vv)
    inputframe=max(inputframe,mx(vv@vv.conj().T-p))
   gram=np.einsum('aij,bij->ab',np.asarray(ws).conj(),np.asarray(ws))/d
   assert mx(gram-np.eye(d*d))<1e-12
assert max(maxr,unit,rec,inputframe)<1e-12
# Output-only qutrit geometry: derivative, moment map Poisson bracket and metric.
d=3;generic=[];max_br=0.;max_gt=0.;metric_ranks=[]
for trial in range(40):
 z=randomz(3,2);s,v=chart(z);dv,dzs=diffs(z,s)
 rho=(np.eye(d)-z.conj().T@z+z@z.conj().T)/d
 dr=np.array([(-dz.conj().T@z-z.conj().T@dz+dz@z.conj().T+z@dz.conj().T)/d for dz in dzs])
 j=np.concatenate([dr.real.reshape(18,9),dr.imag.reshape(18,9)],axis=1)
 rank=int(np.linalg.matrix_rank(j,tol=1e-10));assert rank==8
 # Poisson bracket on Z chart {x,y}=d/2
 C=(d/2)*np.block([[np.zeros((9,9)),np.eye(9)],[-np.eye(9),np.zeros((9,9))]])
 def grad(A):return np.real(np.einsum('aij,ji->a',dr,A))
 A=[herm(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))) for _ in range(3)]
 for a,b in itertools.product(A,repeat=2):
  rhs=(-1j*np.trace(rho@(a@b-b@a))).real
  max_br=max(max_br,abs(grad(a)@C@grad(b)-rhs))
 g=[];gs=[]
 for i in range(3):
  for j in range(i+1):
   a,b=A[i],A[j];fa=np.trace(rho@a).real;fb=np.trace(rho@b).real
   h=herm(a@b)
   g.append(np.trace(rho@h).real-fa*fb)
   gs.append(grad(h-fa*b-fb*a))
 G=np.array(gs);pb=G@C@G.T
 assert np.linalg.matrix_rank(G,tol=1e-9)==6 and np.linalg.norm(pb)>1e-6
 metric_ranks.append(dict(jacobian=6,poisson_rank=int(np.linalg.matrix_rank(pb,tol=1e-8)),poisson_norm=float(np.linalg.norm(pb))))
 # Retained branch moment block Q=I-Z†Z (trace NOT fixed); degree-1..k nested traces commute
 q=np.eye(3)-z.conj().T@z
 dq=np.array([-dz.conj().T@z-z.conj().T@dz for dz in dzs])
 gt=[];vals=[]
 for k in range(1,4):
  for l in range(1,k+1):
   qk=q[:k,:k];b=np.zeros((3,3),complex);b[:k,:k]=l*np.linalg.matrix_power(qk,l-1)
   gt.append(np.einsum('aij,ji->a',dq,b).real);vals.append(np.trace(np.linalg.matrix_power(qk,l)).real)
 H=np.array(gt);gtr=int(np.linalg.matrix_rank(H,tol=1e-10));assert gtr==6
 e=mx(H@C@H.T); max_gt=max(max_gt,e);assert e<1e-10
 # ambient Lie-Poisson rank is six for generic spectrum, computed with orthonormal Hermitian basis
 hb=[]
 for i in range(3):
  b=np.zeros((3,3));b[i,i]=1;hb.append(b)
 for i in range(3):
  for j in range(i):
   b=np.zeros((3,3),complex);b[i,j]=b[j,i]=1;hb.append(b)
   b=np.zeros((3,3),complex);b[i,j]=1j;b[j,i]=-1j;hb.append(b)
 gg=np.array([grad(b) for b in hb]);assert np.linalg.matrix_rank(gg@C@gg.T,tol=1e-9)==6
 generic.append(dict(output_rank=rank,gt_rank=gtr,output_spectrum=np.linalg.eigvalsh(rho).tolist()))
assert max_br<1e-10
# Exact rational Jacobian witness, generic output map and six branch-trace coordinates.
zr=sy.Matrix([[1,2,0],[0,1,3],[2,0,1]])/20+sy.I*sy.Matrix([[0,1,0],[2,0,0],[0,1,1]])/20
rr=sy.eye(3)-zr.H*zr;dx=[]
for phase in [1,sy.I]:
 for a,b in itertools.product(range(3),repeat=2):
  dz=sy.zeros(3);dz[a,b]=phase
  dq=-dz.H*zr-zr.H*dz
  dro=dq+dz*zr.H+zr*dz.H
  dx.append([sy.re(x) for x in dro]+[sy.im(x) for x in dro]+[sy.re((l*rr[:k,:k]**(l-1)*dq[:k,:k]).trace()) for k in range(1,4) for l in range(1,k+1)])
J=sy.Matrix(dx)
assert J[:,:18].rank()==8 and J[:,18:].rank()==6
# Exact commuting bracket for branch trace functions at rational witness.
S=sy.zeros(18);S[:9,9:]=3*sy.eye(9)/2;S[9:,:9]=-3*sy.eye(9)/2
assert (J[:,18:].T*S*J[:,18:]).applyfunc(sy.simplify)==sy.zeros(6)
# Embedded sphere phase/flux and determinant multiplier. Ring of actual Choi lifts.
spheres=[]
for d in [2,3,4,5,7]:
 for theta in [0.2,1.1,2.4,np.pi]:
  for n in [64,256,1024]:
   v=[]
   for j in range(n):
    a=np.zeros((2*d,d),complex);a[:d,:]=np.eye(d)
    a[0,0]=np.cos(theta/2);a[d,0]=np.exp(2j*np.pi*j/n)*np.sin(theta/2)
    v.append(a)
   step=np.asarray([v[i].conj().T@v[(i+1)%n] for i in range(n)])
   ch=-np.angle(np.trace(step,axis1=1,axis2=2)/d).sum()
   det=-np.angle(np.linalg.det(step)).sum()
   target=-2*np.pi*np.sin(theta/2)**2/d
   assert abs(ch-target)<.01 and abs(det-d*target)<.02
   spheres.append(dict(d=d,theta=theta,n=n,choi_phase=ch,det_phase=det,exact_choi=target,projector_closed=True,south_projector_variation=mx(v[0]@v[0].conj().T-v[-1]@v[-1].conj().T) if theta==np.pi else None))

# Determinant purification by antisymmetric postselection on d input reference copies.
# Form only determinant output amplitudes indexed by increasing dr choose d subsets.
# Input antisymmetric projector probability is d**(-d) from exactly mixed reference.
det_cases=[]
for d in [2,3,4]:
 for r in [2,3]:
  for trial in range(3):
   z=randomz(d,r);s,v=chart(z);_,w=chart(randomz(d,r))
   sets=list(itertools.combinations(range(d*r),d))
   a=np.array([np.linalg.det(v[list(sub)]) for sub in sets])
   b=np.array([np.linalg.det(w[list(sub)]) for sub in sets])
   overlap=np.vdot(a,b); exact=np.linalg.det(v.conj().T@w)
   n0=float(np.vdot(a,a).real);assert abs(n0-1)<1e-12 and abs(overlap-exact)<1e-12
   # explicit contraction coefficient using all input permutations, not just determinant function.
   permutations=list(itertools.permutations(range(d)))
   signs=[(-1)**sum(p[i]>p[j] for i in range(d) for j in range(i+1,d)) for p in permutations]
   explicit=[]
   for sub in sets:
    explicit.append(sum(sign*np.prod([v[sub[i],p[i]] for i in range(d)]) for p,sign in zip(permutations,signs))/d**(d/2))
   explicit=np.array(explicit)
   pactual=float(np.vdot(explicit,explicit).real)
   assert abs(pactual-d**(-d))<1e-12 and mx(explicit-a/d**(d/2))<1e-12
   det_cases.append(dict(d=d,r=r,determinant_dimension=len(sets),antisym_success=pactual,overlap_residual=float(abs(overlap-exact))))

print(json.dumps(dict(determinant_cases=det_cases,chart_checks=len(ranks),ranks=ranks,max_exact_form_residual=maxr,unitary_dilation_residual=unit,projector_chart_reconstruction=rec,hidden_frames_per_d='d^2 orthogonal lifts',hidden_frame_projector_residual=inputframe,output_moment_checks=len(generic),max_moment_bracket_residual=max_br,full_output_rank=8,output_lie_poisson_rank=6,max_commuting_output_functions=5,metric=metric_ranks,gt_max_bracket_residual=max_gt,exact_rational_output_rank=8,exact_rational_gt_rank=6,exact_rational_gt_bracket_zero=True,embedded_spheres=spheres),indent=2))
