"""Twelve-mode magnetic Higgs local quartic: variational vacuum and Yukawa diagnostics."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_projector_lift.py').read_text().split('# Test exact quasiperiodicity')[0])
from scipy.optimize import minimize
from collections import Counter
from scipy.linalg import eigh
import json
rng=np.random.default_rng(511)
seeds2=rng.random((18,4));N=10
def basis(q,seed,x,d):
 S=sections(x,q,seed);e,V=eigh(S.conj().T@S/len(x))
 assert e[-d-1]<1e-9 and e[-d]>1e-5
 W=V[:,-d:]/np.sqrt(e[-d:]);return S@W,W,e
x=np.array(list(it.product(np.arange(N)/N,repeat=4)))
P,W,e=basis(1,seeds,x,3);H,V,ev=basis(2,seeds2,x,12)
# LLL local quartic tensor on Sym² H2, 78×78.
pairs=list(it.combinations_with_replacement(range(12),2));ii,jj=np.array(pairs).T
factors=np.sqrt(1+(ii!=jj))
products=H[:,ii]*H[:,jj]*factors
G=products.conj().T@products/len(x)
evG=eigh(G,eigvals_only=True)
assert np.sum(evG>1e-8)<=48
# H1 multiplication coordinates and known scalar overlap.
p1=list(it.combinations_with_replacement(range(3),2));i1,j1=np.array(p1).T
fac1=np.sqrt(1+(i1!=j1))
M=H.conj().T@(P[:,i1]*P[:,j1]*fac1)/len(x)
assert np.linalg.norm(M.conj().T@M-1.5526809921384737*np.eye(6))<1e-8
# V=-mu²||h||²+lambda∫|H(x)h|^4; supplied mu²,lambda>0.
# Minimize quartic over unit norm, exact analytic gradient of finite quadrature.
def quartic(h):
 z=h[ii]*h[jj]*factors;a=G@z
 val=float(np.vdot(z,a).real)
 g=np.zeros(12,dtype=complex)
 np.add.at(g,ii,a*h[jj].conj()*factors)
 np.add.at(g,jj,a*h[ii].conj()*factors)
 return val,g
def fun(t):
 h=t[:12]+1j*t[12:];r=np.linalg.norm(h);h/=r
 val,g=quartic(h);g=2*(g-2*val*h)/r
 return val,np.r_[g.real,g.imag]
def ymat(h):
 y=M.conj().T@h;Y=np.zeros((3,3),complex)
 for k,(i,j) in enumerate(p1):Y[i,j]=Y[j,i]=y[k]/fac1[k]
 return Y
def solve(t):
 res=minimize(fun,t,jac=True,method='L-BFGS-B',options=dict(maxiter=700,gtol=2e-10,ftol=1e-14))
 h=res.x[:12]+1j*res.x[12:];h/=np.linalg.norm(h)
 val,g=quartic(h);assert np.linalg.norm(g-2*val*h)<1e-5
 return val,h
# Check analytic gradient independently.
t=rng.normal(size=24);d=rng.normal(size=24);d/=np.linalg.norm(d)
assert abs((fun(t+1e-6*d)[0]-fun(t-1e-6*d)[0])/2e-6-fun(t)[1]@d)<1e-8
solutions=[]
for i in range(64):
 val,h=solve(rng.normal(size=24));solutions.append((val,h))
 if (i+1)%16==0:print('starts',i+1,'best',min(v for v,h in solutions),flush=True)
solutions.sort(key=lambda p:p[0]);best=solutions[0][0];minima=[h for v,h in solutions if abs(v-best)<1e-7]
# Independent grid evaluation, fixing basis from training grid.
x2=np.array(list(it.product(np.arange(12)/12,repeat=4)))
HH=sections(x2,2,seeds2)@V
PP=sections(x2,1,seeds)@W
besth=minima[0];testval=float(np.mean(abs(HH@besth)**4))
assert abs(testval-best)<1e-6
M2=HH.conj().T@(PP[:,i1]*PP[:,j1]*fac1)/len(x2)
assert np.max(abs(M-M2))<1e-7
# All minima have numerical masses and pairwise mixing, no fitted VEVs.
diag=[]
for h in minima:
 Y=ymat(h);u,s,v=np.linalg.svd(Y)
 diag.append((s/s[0],u,float(np.linalg.norm(M.conj().T@h)**2/1.5526809921384737)))
mix=[]
for a,b in it.combinations(diag,2):
 mix.append([abs((a[1].conj().T@b[1])[i,j]) for i,j in [(0,1),(0,2),(1,2)]])
# Hessian tangent spectrum via central difference of normalized real gradient.
t=np.r_[besth.real,besth.imag];D=np.eye(24);HHess=np.column_stack([(fun(t+1e-5*d)[1]-fun(t-1e-5*d)[1])/(2e-5) for d in D])
he=np.linalg.eigvalsh((HHess+HHess.T)/2)
# C3 lift on H2 and trace multiplicities.
R=H.conj().T@(sections(x@C,2,seeds2)@V)/len(x)
assert np.linalg.norm(R@R@R-np.eye(12))<1e-7
omega=np.exp(2j*np.pi/3);phase=Counter(int(np.argmin(abs(z-omega**np.arange(3)))) for z in np.linalg.eigvals(R))
out=dict(training_grid=N,validation_grid=12,charge2_basis_rank=12,charge4_product_rank=int(np.sum(evG>1e-8)),charge2_C3_multiplicities=dict(phase),quartic_eigenvalues=evG.tolist(),
 best_quartic=best,validation_quartic=testval,minimum_count=len(minima),all_stationary_quartic_values=sorted(set(round(v,10) for v,h in solutions)),
 best_hessian_eigenvalues=he.tolist(),relative_singular_values_min=np.min([a[0] for a in diag],axis=0).tolist(),relative_singular_values_max=np.max([a[0] for a in diag],axis=0).tolist(),
 coupled_fraction_range=[min(a[2] for a in diag),max(a[2] for a in diag)],
 pairwise_mixing_magnitude_min=np.min(mix,axis=0).tolist() if mix else None,pairwise_mixing_magnitude_max=np.max(mix,axis=0).tolist() if mix else None,
 scope='Actual 12 charge-two LLL modes with supplied negative mass and positive local |H|^4 term; finite-grid numerical minimization, not proof of global vacuum. Same-family two-sector independent minima comparator, not a Standard Model fit; no electroweak/gauge quartics or radiative corrections, no lepton/seesaw construction.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_higgs_vacuum.json').write_text(json.dumps(out,indent=2))
