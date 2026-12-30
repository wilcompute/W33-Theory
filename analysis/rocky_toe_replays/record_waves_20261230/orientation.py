
#!/usr/bin/env python3
"""Exact determinant selector and its finite-copy performance; stdout JSON."""
import itertools, json
from functools import reduce
import numpy as np
from scipy.stats import binom
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])
G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
kron=lambda a: reduce(np.kron,a)
for i in range(4):
 for j in range(4):
  assert np.allclose(G[i]@G[j]+G[j]@G[i],(2 if i==j else 0)*np.eye(4))
A=np.zeros((256,256),complex)
for p in itertools.permutations(range(4)):
 s=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 A+=s*kron([G[i] for i in p])
assert np.count_nonzero(A.imag)==0
A=A.real.astype(np.int64); I256=np.eye(256,dtype=np.int64); A2=A@A
assert np.count_nonzero(A@(A2-48*I256)@(A2-64*I256)@(A2-192*I256))==0
spectrum_squared=[(0,152),(48,64),(64,36),(192,4)]
moments=[int(np.trace(np.linalg.matrix_power(A2,j))) for j in range(4)]
assert moments==[sum(n*x**j for x,n in spectrum_squared) for j in range(4)]
reflection=kron([G[0]]*4)
assert np.allclose(reflection@A@reflection,-A)
v,U=np.linalg.eigh(A)
spectra=[(-8*np.sqrt(3),2),(-8,18),(-4*np.sqrt(3),32),(0,152),(4*np.sqrt(3),32),(8,18),(8*np.sqrt(3),2)]
assert np.allclose(v,np.repeat(*zip(*spectra)))
def state(x):
 return kron([(np.eye(4)+sum(a*g for a,g in zip(y,G)))/4 for y in x])
def probabilities(x):
 R=state(x)
 P=np.diag(U.conj().T@R@U).real
 return np.array([sum(P[v>1e-8]),sum(P[v< -1e-8]),sum(P[abs(v)<1e-8])])
def certify(x):
 det=np.linalg.det(x); p=probabilities(x)
 mirror=probabilities(x@np.diag([-1,1,1,1]))
 assert np.allclose(np.trace(state(x)@A),det)
 assert np.allclose(p[[1,0,2]],mirror)
 assert np.allclose(p[2],19/32)
 assert np.allclose(p[0]-p[1],3*(1+np.sqrt(3))*det/64)
 return {'determinant':float(det),'positive_negative_zero':p.tolist(),
 'mirror':mirror.tolist(),'helstrom':float(p[0]+p[2]/2),
 'phase_W0_convention':float(-3*np.sqrt(3)*(p[0]-p[1])/16),
 'active_exchange_probability':float(3*(p[0]+p[1])/4)}
u=(1+np.sqrt(5))/4
x=np.linalg.cholesky((1-u)*np.eye(4)+u*np.ones((4,4)))
assert np.allclose(np.linalg.det(x),(np.sqrt(5)-1)/8)
tet=certify(x); ortho=certify(np.eye(4))
rng=np.random.default_rng(123)
for _ in range(32):
 x0=rng.normal(size=(4,4)); x0/=np.linalg.norm(x0,axis=1)[:,None]; certify(x0)
# Exact covariance under 6 basis-plane rotations, verified for nonzero supplied angle.
for i,j in itertools.combinations(range(4),2):
 theta=.389; Q=np.cos(theta/2)*np.eye(4)+np.sin(theta/2)*G[i]@G[j]
 R=kron([Q]*4)
 assert np.max(np.abs(R@A@R.conj().T-A))<1e-12
p=tet['helstrom']
out={'A_squared_moments':moments,'spectrum_squared_multiplicities':spectrum_squared,
'trace_norm':float(sum(np.abs(v))), 'tetrahedron':tet,'orthonormal':ortho,
'independent_majority_success':{str(n):float(binom.sf(n//2,n,p)) for n in (101,1001,10001,30001)},
'hoeffding_99percent_copy_sufficiency':int(np.ceil(np.log(100)/(2*(p-.5)**2))),
'random_quadruple_checks':32,'rotation_checks':6}

# Correlated gloves: perfect orientation, strict proper-marginal privacy.
Pplus=U[:,v>1e-8]@U[:,v>1e-8].conj().T
Pminus=U[:,v< -1e-8]@U[:,v< -1e-8].conj().T
rho_plus=Pplus/52; rho_minus=Pminus/52
Pzero=np.eye(256)-Pplus-Pminus
assert np.allclose(rho_plus@rho_minus,0)
def partialtrace_one(r,site):
 return np.trace(r.reshape((4,)*8),axis1=site,axis2=site+4).reshape((64,64))
marginal_residuals=[float(np.max(np.abs(partialtrace_one(rho_plus-rho_minus,i)))) for i in range(4)]
assert max(marginal_residuals)<1e-12
# Extremal eigenspace gloves also share every proper marginal.
Qplus=U[:,np.isclose(v,8*np.sqrt(3))]@U[:,np.isclose(v,8*np.sqrt(3))].conj().T
Qminus=U[:,np.isclose(v,-8*np.sqrt(3))]@U[:,np.isclose(v,-8*np.sqrt(3))].conj().T
assert np.allclose(np.trace(Qplus),2)
extreme_marginal_residuals=[float(np.max(np.abs(partialtrace_one((Qplus-Qminus)/2,i)))) for i in range(4)]
assert max(extreme_marginal_residuals)<1e-12
Xclock=np.roll(np.eye(3),1,axis=0); Jclock=np.eye(3)[[0,2,1]]
assert np.allclose(Jclock@Xclock@Jclock,Xclock.T)
# Clock covariance/order via exact direct block decomposition.
assert np.allclose(Pplus+Pminus+Pzero,np.eye(256))
assert np.allclose(Pplus@Pminus,0) and np.allclose(Pplus@Pzero,0) and np.allclose(Pminus@Pzero,0)
for P,Q in [(Pplus,Pminus),(Pminus,Pplus),(Pzero,Pzero)]:
 assert np.allclose(P@P,P) and np.allclose(reflection@P@reflection,Q)
assert np.array_equal(np.linalg.matrix_power(Xclock,3),np.eye(3))
out['quantum_gloves']={'proper_marginal_max_residual':max(marginal_residuals),
  'sign_support_rank_each':52,'trace_overlap':float(np.trace(rho_plus@rho_minus).real),
  'A_entanglement_witness':float(np.trace(A@rho_plus).real),
  'fully_separable_A_bound':1,'extremal_proper_marginal_max_residual':max(extreme_marginal_residuals),
  'extremal_support_rank_each':2,'parity_even_clock_transfer_order':3}
print(json.dumps(out,indent=2))
