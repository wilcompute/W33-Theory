# Native mixed toron polar winding, rough cutoff obstruction

Use the native W33 80-site-deck-cell finite Wilson kernel, unit xy flux, z and temporal compact torons. GUT integer hypercharges q=(1,-4,2,-3,6) with multiplicities (6,3,3,2,1). At either zero of sin(qθ_t), negative frames glue as W_+=W_-(−polar D), with D taking A-negative into A-positive. The Chern orientation here is dz∧dt. Each physical parameter qθ wraps its charge phase q times: both toron maps have degree q², including negative q. Boundary orientation and A=iTr(W†dW) give C_q=q²(ν_π−ν_0). A positive Wilson-Laplacian argument makes ν_π=0 exactly: γ5H is r times the covariant graph Laplacian plus (2−m)I=(.5)I plus skew spatial first derivatives at charge-time phase π. Scaling Laplacian and spatial derivative together to zero preserves singular-value lower bound .5, leaving a constant D.

At N=6 transverse cells per side the zero-mass polar charge-phase windings are (1,−4,2,−3,6) giving physical Chern (−1,64,−8,27,−216), weighted sum ZERO. Zero-time crossing full-kernel spectral lower estimates for q in this order: .0672746540,.0488443544,.0616887135,.0557282547,.0339997727. Full mixed torus estimate >.01699988. At N=4, winding table (1,−4,2,−3,4), giving (−1,64,−8,27,−144), weighted family Chern **+72**. Charge 6 is NOT gapless: 512 singular-value samples of its Schur off-diagonal give min 1.0306464666 and interval lower estimate .4170541515. 30,692 determinant phase steps certified below π from the derivative rank bound. Full kernel at that crossing >.0042447963, all mixed torus >.0021223981. Both certificates use floating evaluations with explicit between-grid margins, not interval-certified floating algebra. The full torus gap follows by using sin away from crossings and ||D(θ)-D(0 or π)||≤δ²/2 nearby. A nonzero Chern obstructs any global determinant section on that family: gauge anomaly cancellation for continuum charges is not by itself enough on this rough gapped cutoff. N=6 zero does not certify the full gauge-field space. The finite-size gapped family index is stable under operator perturbations smaller than its uniform lower gap.

Independent 5×5 check: all sector windings (1,−4,2,−3,6) and total zero; full mixed-torus lower gap estimate 0.01895118. See mixed_toron_refined.py and mixed_n5_family.txt.

Control: with the earlier unthreaded one-cell spatial winding and nonzero fixed flux-free deck angles .31,.37 and local link angle .13, each charge-phase crossing winding at time phase zero is 0 (1024 determinant steps). At that crossing the interpolated full minimum gap across charges >.60222. At time phase π positivity remains exact. So that spatial loop can have nonzero Berry phase at fixed time, as previously observed, without any mixed torus Chern number.

The complete standalone script is mixed_toron.py. Run OPENBLAS_NUM_THREADS=2 python mixed_toron.py 4 6. The Schur determinant contribution from the eliminated interior is toron-independent. D' has rank ≤4N² and norm ≤50 since the dp and dm directions occupy disjoint row and column supports; interpolation below uses the more conservative sum ≤100. Phase-step control follows |Tr(D^-1 D')|≤rank(D') ||D'||/σ_min(D).

```python

def run(q,N1):
 global N,xy,b_lut,Xm,Xp
 N=N1
 xy=list(itertools.product(range(N),repeat=2)); b_lut={p:i for i,p in enumerate(xy)}
 Xm=np.kron(np.eye(N*N*len(boundary)),Um)
 Xp=np.kron(np.eye(N*N*len(boundary)),Up)
 S,Z,cgap,eta=Ssetup(q,0)
 d0,dp,dm=[Xp.conj().T@X@Xm for X in (S,Z,Z.conj().T)]
 z0=np.linalg.norm(dp,2)+np.linalg.norm(dm,2)
 for mesh in [64,128,256,512]:
   sg=min(np.linalg.svd(d0+z*dp+z.conjugate()*dm,compute_uv=False)[-1] for z in np.exp(2j*np.pi*np.arange(mesh)/mesh))
   schur=sg-z0*np.pi/mesh
   if schur>0: break
 print('gap',N,q,sg,schur,z0,flush=True)
 if schur<=0:return
 ix=np.flatnonzero(np.max(abs(dp)+abs(dm),axis=0)>1e-10)
 m1=d0+dp+dm
 back=solve(m1,np.concatenate([dp[:,ix],dm[:,ix]],axis=1))[ix,:]
 bk,bl=np.split(back,2,axis=1)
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

Primary context: https://arxiv.org/abs/hep-lat/9811032 (Abelian admissibility and anomaly); https://doi.org/10.1103/PhysRevLett.86.200 (lattice families index).

