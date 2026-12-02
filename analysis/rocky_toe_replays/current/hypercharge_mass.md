# W33 spatial–temporal flux: fixed N=4 Wilson mass map

Native graph: 80 sites per deck cell; 4×4 xy cells; magnetic flux 1; winding compact z and temporal torons, as in the mixed-toron replay. Probe m∈(0,2), spatial Wilson coefficient r=10. Orient Chern with dz∧dt and the D map from A-negative to A-positive. The temporal π crossing is always topologically trivial in this mass interval: the real Wilson part is rΔ+2−m>0. Therefore for each q the two-torus Chern is −q²ν_0. The full SM family adds these integers with multiplicities (6,3,3,2,1).

## Center tests plus open windows
For q ordered (1,−4,2,−3,6), the first four winding values were (1,−4,2,−3) at all listed verified centers. Table gives q6 winding, family first Chern, and g the minimum lower bound for the zero-time crossing full kernel across all five irreps.

m=.75: 0, +216, g=.01397757773
m=1.10: 2, +144, g=.01039352805
m=1.45: 4, +72, g=.00546271526
m=1.50: 4, +72, g=.00735347847
m=1.85: 2, +144, g=.00611080373

The whole toron gap at each center exceeds g/2 (use s=sin θ and quadratic difference of D near time crossing). The same Chern holds across its open radius g/4 Wilson-mass window with gap >g/4, since the full Wilson operator changes in norm by at most |δm|.

## q6 transition brackets and root diagnostics
Adaptive angular subdivision establishes different endpoint windings (and positive interpolated gap) on each bracket. This proves at least one crossing per bracket, without assuming the nonlinear locator is right:
- [.87437967018775,.87442967018775]: 0→2; endpoint crossing gap >4.5917e−6.
- [1.29464472805417,1.29469472805417]: 2→4; endpoint crossing gap >1.8077e−6.
- [1.64139578176729,1.64144578176729]: 4→2; endpoint crossing gap >1.5899e−6.
Numerical roots (m,θ_z) are (.87440467018775,6.28189655487028), (1.29466972805417,6.27547401830346), (1.64142078176729,.00164204627660). In a magnetic half-sector the next singular values at these roots are 3.10029,.606148,1.53445, with candidate zero <8e−14. The compressed two-parameter complex scalar has Jacobian determinant +124.593653,+68.022590,−83.221208 respectively; halving the derivative increment was stable. The full adjacent windings agree with the doubled vortex signs. No full exclusion of additional narrow windows is claimed.

Exact symmetry explains the double zeros. In Landau gauge U_x(y)=exp(−iBy), U_y(x,3)=exp(i4Bx), B=3π/4, the magnetic translation M_x shifts x by two, and M_y shifts y by two with multiplier exp(ix(−2B+4B·1_{y≥2})). Both respect periodicity and commute with D, because these deck translations preserve all spatial internal bonds and the z toron. Their commutator is exp(−4iB)=−1. Thus M_y unitarily identifies the ± sectors of M_x, so the determinant is a square up to fixed basis convention. A raw 512-step full winding of 3 at m=1.30 was phase alias; adaptive certified result is 4, with zero-time gap >.0003793.

## Certification details and replay
The Schur high block contributes no spatial toron determinant winding. Between theta sample points, off-diagonal Schur D changes at rate ≤50 (the D_+ and D_- chord blocks have disjoint row/column supports). Weyl's inequality gives the positive lower bound s_min(D(mid))−50·(angular interval length)/2. The phase derivative bound is rank(D_θ)*50/s_min(D); its arc integral must be <π before taking the principal phase jump. This is 64 channels in full N4, 32 in the identified half. Bounds use floating singular-value evaluations with analytic between-grid margins, not rigorously interval-rounded linear algebra.

Standalone verified code: hypercharge_mass.py. Run OPENBLAS_NUM_THREADS=2 python hypercharge_mass.py. Optional N5 fixed m=1.50 check (same mixed-toron replay, argument 5) gives charge-six winding 6, not 4, and positive full mixed-torus gap; thus crossover for that irrep is already at the first tested larger side. This paper tests finite families, not the full chiral measure.

Primary setting: Lüscher https://arxiv.org/abs/hep-lat/9811032; Adams lattice families index https://doi.org/10.1103/PhysRevLett.86.200.

Full N=5 m=1.50 refinement verified every multiplet, not just q6: winding (1,−4,2,−3,6), Chern (−1,64,−8,27,−216), family Chern zero. Zero-time gap >.0379023674, whole mixed torus >.0189511837. To replay, use the odd-flux native prefix from the prior mixed replay and append the following suffix (arguments e.g. 5):

```python

def run(q,N1):
 global N,xy,b_lut,Xm,Xp
 N=N1
 xy=list(itertools.product(range(N),repeat=2)); b_lut={p:i for i,p in enumerate(xy)}
 Xm=np.kron(np.eye(N*N*len(boundary)),Um)
 Xp=np.kron(np.eye(N*N*len(boundary)),Up)
 S,Z,cgap,eta=Ssetup(q,0)
 d0,dp,dm=[Xp.conj().T@X@Xm for X in (S,Z,Z.conj().T)]
 z0=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2))
 for mesh in [128,256,512]:
   sg=min(np.linalg.svd(d0+z*dp+z.conjugate()*dm,compute_uv=False)[-1] for z in np.exp(2j*np.pi*np.arange(mesh)/mesh))
   schur=sg-z0*np.pi/mesh
   if schur>0: break
 print('gap',N,q,sg,schur,z0,flush=True)
 if schur<=0:return
 ix=np.flatnonzero(np.max(abs(dp)+abs(dm),axis=0)>1e-10)
 m1=d0+dp+dm
 back=solve(m1,np.concatenate([dp[:,ix],dm[:,ix]],axis=1))[ix,:]
 bk,bl=np.split(back,2,axis=1)
 rank_bound=2*N*N
 # Combined derivative rank ≤2 × (two spin channels) × N².
 rank_bound=4*N*N
 # Stronger factor use direction-wise singular norm, avoiding dense mesh where possible.
 phase_rate=rank_bound*max(np.linalg.norm(dp,2),np.linalg.norm(dm,2))/schur
 meshw=max(256,4*int(phase_rate)+4)
 P=[np.linalg.slogdet(np.eye(len(ix))+(z-1)*bk+(z.conjugate()-1)*bl)[0] for z in np.exp(2j*np.pi*np.arange(meshw)/meshw)]
 wind=sum(np.angle(b/a) for a,b in zip(P,P[1:]+P[:1]))/(2*np.pi)
 gap=1/(1/cgap+(1+eta**2)/schur)
 rho=min(1.,np.sqrt(gap))
 print('winding',N,q,wind,len(ix),meshw,gap,min(gap/2,np.sin(rho)),flush=True)
 return wind
for N1 in map(int,sys.argv[1:]):
 vals=[]
 for q in [1,-4,2,-3,6]:
  vals.append(run(q,N1))
 if all(v is not None for v in vals):
  C=[-q*q*round(v) for q,v in zip([1,-4,2,-3,6],vals)]
  print('RESULT',N1,vals,C,sum(c*m for c,m in zip(C,[6,3,3,2,1])),flush=True)

```

