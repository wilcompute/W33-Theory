#!/usr/bin/env python3
"""Pure compact Wilson weak/refinement certificate controls. NumPy/SciPy only."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from itertools import product
import json, math

# Oriented edge incidence of two perpendicular square plaquettes sharing one edge.
cycles=[[(0,0,0),(1,0,0),(1,1,0),(0,1,0)],[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]]
vertices=sorted(set(sum(cycles,[]))); edges=sorted(set(tuple(sorted((u,v))) for cy in cycles for u,v in zip(cy,cy[1:]+cy[:1])))
B=np.zeros((2,len(edges))); D=np.zeros((len(vertices),len(edges)))
for j,(u,v) in enumerate(edges):D[vertices.index(u),j]=-1;D[vertices.index(v),j]=1
for i,cy in enumerate(cycles):
 for u,v in zip(cy,cy[1:]+cy[:1]):
  j=edges.index(tuple(sorted((u,v))));B[i,j]=1 if u<v else -1
assert np.max(abs(D@B.T))==0
G=B@B.T
assert np.max(abs(G-np.array([[4,1],[1,4]])))==0
lam,v=np.linalg.eigh(G); freq=np.sqrt(lam); f=B.T@v/freq
assert np.max(abs(f.T@f-np.eye(2)))<1e-12
# Integer charge pair on the common edge, real Coulomb projection.
e0=np.zeros(len(edges)); e0[edges.index(((0,0,0),(1,0,0)))]=1
q=D@e0; coul=D.T@np.linalg.pinv(D@D.T)@q
a=e0-coul
assert np.max(abs(D@a))<1e-12
assert np.max(abs(a-B.T@np.linalg.solve(G,B@e0)))<1e-12
coul2=float(coul@coul)
assert abs(coul2-.6)<1e-12
def ed(h,M):
 n=2*M+1; t=np.arange(-M,M+1)
 m=np.stack(np.meshgrid(t,t,indexing='ij'),axis=-1).reshape(-1,2)
 F=m@B
 K=h/2*np.sum(F*F,axis=1)+2/h
 hop=sp.diags([np.ones(n-1),np.ones(n-1)],[-1,1],format='csr')
 I=sp.eye(n,format='csr')
 T=-(sp.kron(hop,I)+sp.kron(I,hop))/(2*h)
 A=sp.diags(K)+T
 vals,vec=sla.eigsh(A,k=15,which='SA',tol=1e-11,v0=np.ones(n*n))
 idx=np.argsort(vals);vals=vals[idx];vec=vec[:,idx]
 gs=vec[:,0]
 # Charged exact kinetic includes longitudinal floor plus twisted transverse spectrum.
 Ac=sp.diags(h/2*np.sum((F+e0)**2,axis=1)+2/h)+T
 ec=float(sla.eigsh(Ac,k=1,which='SA',tol=1e-12,v0=np.ones(n*n),return_eigenvectors=False)[0])
 # positive Fourier coefficients, odd electric states; total pole norm + explicit low spectral weights.
 modes=[]
 for j in range(2):
  s=np.sqrt(h)*(F@f[:,j])*gs
  norm=float(s@s); z=(vec.T@s)**2/norm
  residual=A@s-(vals[0]+freq[j])*s
  relres=float(np.linalg.norm(residual)/np.sqrt(norm)/freq[j])
  nearest=int(np.argmax(z))
  modes.append(dict(frequency_exact_harmonic=float(freq[j]),actual_pole=float(vals[nearest]-vals[0]),residue=float(z[nearest]),sum_low_weights=float(z.sum()),intensity=norm,intensity_ratio=2*norm/float(freq[j]),relative_residual=relres))
 tail=float(np.sum(gs[(abs(m)==M).any(axis=1)]**2))
 assert ec-vals[0]>=h*coul2/2-1e-8
 return dict(h=h,cutoff=M,E0=float(vals[0]),charged=ec,static_over_h=float((ec-vals[0])/h),longitudinal_floor=coul2/2,tail=tail,modes=modes)
edrows=[ed(h,M) for h,M in [(1,8),(.5,10),(.25,13),(.125,18),(.0625,24),(.03125,32)]]
assert edrows[-1]['modes'][0]['residue']>.999
assert edrows[-1]['modes'][1]['residue']>.999
assert abs(edrows[-1]['static_over_h']-coul2/2)<1e-8
# Verify periodic 3D Hodge coexact plane symbols on actual oriented cube lattice at all momenta.
symbols=[]
for L in [3,4,5,8,12,16,32]:
 maxerr=0.; invcheck=0; mine=100; maxe=0; count=0
 for k in product(range(L),repeat=3):
  d=np.exp(2j*np.pi*np.array(k)/L)-1
  C=np.array([[-d[1],d[0],0],[-d[2],0,d[0]],[0,-d[2],d[1]]])
  w=float(np.linalg.norm(d))
  ev=np.linalg.eigvalsh(C.conj().T@C)
  target=np.array([0,w*w,w*w])
  maxerr=max(maxerr,float(np.max(abs(ev-target))))
  if w>1e-8:
   mine=min(mine,w);maxe=max(maxe,w)
   P=C.conj().T@C/(w*w)
   invcheck=max(invcheck,float(np.linalg.norm(P@P-P)),float(np.linalg.norm(P@d)))
   count+=1
 assert maxerr<3e-14 and invcheck<1e-14
 assert abs(mine-2*np.sin(np.pi/L))<1e-12
 # Scaling terms of conservative IMS estimates, without claiming these are numeric interval bound constants.
 h=L**(-20); r=L**(-4); Ebound=np.sqrt(12)*(L**3-1)
 symbols.append(dict(L=L,momenta=L**3,positive_modes=2*count,minimum_frequency=mine,speed=mine*L/(2*np.pi),maxerr=maxerr,projector_error=invcheck,h=h,r=r,barrier_over_E=(2/np.pi**2)*(r/2)**2*mine**2/(h*Ebound),harmonic_error_scale=r*r*Ebound+h/r**2,exterior_kinetic_scale=h*Ebound**2/((2/np.pi**2)*(r/2)**2*mine**2)+h/r**2))
# Static Hodge-Coulomb coefficient with periodic harmonic/twist correction.
# V/h = G_L(0)-G_L(r)+min winding norm²/2; interaction relative to separated self-energy.
crows=[]
for L in [16,32,64,128]:
 k=np.arange(L); d=4*np.sin(np.pi*k/L)**2
 den=d[:,None,None]+d[None,:,None]+d[None,None,:];den[0,0,0]=np.inf
 Gp=np.fft.ifftn(1/den).real
 for R in [1,2,4]+([8] if L>=32 else [])+([16] if L>=64 else []):
  grad=float(Gp[0,0,0]-Gp[R,0,0]); harmonic=R*R/(2*L**3)
  gc=float(Gp[R,0,0]); corrected=float(gc-harmonic)
  # Compare against infinite-volume coefficient at fixed R using independent large-volume extrapolation below.
  crows.append(dict(L=L,R=R,grad_over_h=grad,toron_over_h=harmonic,interaction_green_R=gc,ratio_to_1_over_4pi=4*np.pi*R*corrected))
# long-distance Green estimates subtract torus constant via G_L(R) - G_L(L/2).
L=128
for R in [4,8,16]:
 val=float(Gp[R,0,0]-Gp[L//2,0,0])
 # local Coulomb difference minus periodic reference including harmonic
 expected=1/(4*np.pi*R)-1/(4*np.pi*(L//2))
 crows.append(dict(L=L,R=R,relative_to_antipode=val,continuum_reference=expected,ratio=val/expected))
# Native Freudenthal: actual period matrix columns (-2,1,0),(-4,0,1),(15,0,0).
dirs=np.array([[((i>>j)&1) for j in range(3)] for i in range(1,8)])
pairs=[(a,b,a|b) for a in range(1,8) for b in range(1,8) if (a&b)==0]
S=dirs.T@dirs
cross=np.array([np.cross(dirs[a-1],dirs[b-1]) for a,b,_ in pairs])
Mag=cross.T@cross/4
assert np.max(abs(S@Mag-4*np.eye(3)))<1e-12
assert round(np.linalg.det(S))==32
def native_symbol(k):
 C=np.zeros((len(pairs),7),complex)
 for q,(a,b,c) in enumerate(pairs):C[q,a-1]=1;C[q,b-1]=np.exp(1j*k@dirs[a-1]);C[q,c-1]=-1
 ev=np.linalg.eigvalsh(C.conj().T@C)
 d=np.exp(1j*dirs@k)-1
 assert np.linalg.norm(C@d)<1e-12
 return ev,C
native_rows=[]
for m in [1,2,4,8,16]:
 ratio=1e5; min_s=1e5; null_max=0.
 # Exhaustive period momenta m<=8; selected principal directions at m=16.
 indices=product(range(15*m),range(m),range(m)) if m<=8 else [(a,b,c) for a in [0,1,2,3,4,15*m-1] for b in [0,1,m-1] for c in [0,1,m-1]]
 count=0
 for a,b,c in indices:
  k=2*np.pi*np.array([a/(15*m),2*a/(15*m)+b/m,4*a/(15*m)+c/m])
  if not(a or b or c):
   ev,_=native_symbol(k)
   assert max(abs(ev-np.array([0,0,0,8,8,8,12])))<1e-12
   continue
  ev,_=native_symbol(k);w=float(np.linalg.norm(np.exp(1j*k)-1))
  assert ev[1]>0
  null_max=max(null_max,abs(float(ev[0]))); min_s=min(min_s,float(np.sqrt(ev[1])))
  ratio=min(ratio,float(np.sqrt(ev[1])/w));count+=1
 k=2*np.pi*np.array([1,2,4])/(15*m)
 ev,C=native_symbol(k); target=float(k@S@k/8)
 native_rows.append(dict(m=m,momenta=count+1,null_max=null_max,min_s=min_s,min_s_over_axis=ratio,acoustic_eigs=ev[1:3].tolist(),target=target,ratios=(ev[1:3]/target).tolist()))
# Midpoint curl leading term is orthogonal to optical range by ordered-pair antisymmetry.
rng=np.random.default_rng(1038); max_mid=0.
for _ in range(200):
 k,vv=rng.normal(size=(2,3))
 _,C0=native_symbol(np.zeros(3))
 z=np.array([.5*((k@dirs[a-1])*(vv@dirs[b-1])-(k@dirs[b-1])*(vv@dirs[a-1])) for a,b,_ in pairs])
 max_mid=max(max_mid,float(np.linalg.norm(C0.conj().T@z)),abs(float(z@z-np.cross(k,vv)@Mag@np.cross(k,vv))))
 assert np.linalg.norm(C0.conj().T@z)<1e-12
print(json.dumps(dict(static_shared_edge_coulomb2=coul2,ed=edrows,periodic_symbols=symbols,coulomb=crows,native_symbols=native_rows,S=S.tolist(),M=Mag.tolist(),midpoint_checks=200,midpoint_max_residual=max_mid),indent=2))