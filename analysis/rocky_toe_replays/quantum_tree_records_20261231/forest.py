"""Reversible number-conserving forest reference completion of the K4 tree state."""
import itertools as it, json
import numpy as np
import sympy as sp
A0=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
D=np.array([A0[i]-A0[j] for i,j in it.combinations(range(4),2)]).T
C0=np.column_stack((np.eye(3,dtype=int),D))
basis=list(it.combinations(range(9),3))
minors=np.array([int(sp.Matrix(C0[:,s]).det()) for s in basis])
inc=np.array([[int(i+3 in s) for i in range(6)] for s in basis])
N=inc.sum(axis=1)
assert np.count_nonzero(minors[N==3])==16
assert np.count_nonzero(minors[N==0])==1

def state(z,th):
    return minors*np.exp(inc@(np.log(z)/2+1j*th))/np.sqrt(np.sum(minors**2*np.exp(inc@np.log(z))))

def norm(z):return np.linalg.det(np.eye(3)+(D*z)@D.T)
def qgt(z,th):
    w=state(z,th); p=abs(w)**2; mu=p@inc
    cov=(inc.T*p)@inc-np.outer(mu,mu)
    tangent=np.column_stack((w[:,None]*(inc-mu)/2,1j*w[:,None]*(inc-mu)))
    return w,mu,cov,tangent.conj().T@tangent

# Exact forest-polynomial coefficients, count generating function, and individual-rate inversion.
zsym=sp.symbols('z:6');t=sp.symbols('t')
poly=sum(int(m)**2*sp.prod(zsym[j]*t for j,b in enumerate(v) if b) for m,v in zip(minors,inc))
assert sp.expand(poly-(sp.eye(3)+t*sp.Matrix(D)*sp.diag(*zsym)*sp.Matrix(D).T).det())==0
for e in range(6): assert sp.expand(poly).coeff(t,1).coeff(zsym[e])==8
uniform=sp.expand(poly.subs({z:sp.Rational(1,16) for z in zsym}))
assert sp.expand(uniform-(1+t)**3)==0
rng=np.random.default_rng(2041)
maxerr=dict(norm=0.,reconstruction=0.,qgt=0.,projector=0.,overlap=0.,tangent=0.)
mincov=1.; maxphase=0.; rows=[]
for k in range(32):
    z=np.exp(rng.uniform(-4,1,6))/16 if k else np.ones(6)/16
    th=rng.uniform(-np.pi,np.pi,6)
    w,mu,F,Q=qgt(z,th); p=abs(w)**2
    p0=p[N==0].sum();p3=p[N==3].sum()
    A=(D*z)@D.T
    recon=np.array([p[(N==1)&(inc[:,e]==1)].sum()/p0/8 for e in range(6)])
    maxerr['norm']=max(maxerr['norm'],abs(p3/p0-np.linalg.det(A)),abs(p0*norm(z)-1))
    maxerr['reconstruction']=max(maxerr['reconstruction'],np.max(abs(z-recon)))
    expected=np.block([[F/4,1j*F/2],[-1j*F/2,F]])
    maxerr['qgt']=max(maxerr['qgt'],np.max(abs(Q-expected)))
    mincov=min(mincov,np.linalg.eigvalsh(F)[0])
    C=np.column_stack([np.eye(3),D*np.sqrt(z)*np.exp(-1j*th)])
    B=C.conj().T@np.linalg.solve(C@C.conj().T,C)
    maxerr['projector']=max(maxerr['projector'],np.max(abs(np.diag(B)[3:]-mu)),np.max(abs(B@B-B)))
    z2=z*np.exp(rng.normal(0,.3,6)); th2=th+rng.normal(0,.5,6)
    direct=np.vdot(w,state(z2,th2))
    overlap=np.linalg.det(np.eye(3)+(D*(np.sqrt(z*z2)*np.exp(1j*(th2-th))))@D.T)/np.sqrt(norm(z)*norm(z2))
    maxerr['overlap']=max(maxerr['overlap'],abs(overlap-direct))
    e=k%6;dz=np.eye(6)[e]*1e-5
    deriv=(state(z*np.exp(dz),th)-state(z*np.exp(-dz),th))/(2e-5)
    maxerr['tangent']=max(maxerr['tangent'],np.max(abs(deriv-w*(inc[:,e]-mu[e])/2)))
    # a rectangular Berry loop: scale step followed by uniform phase advance
    dtheta=.23; zs=1.2*z
    loop=[state(z,th),state(zs,th),state(zs,th+dtheta),state(z,th+dtheta)]
    phase=np.angle(np.prod([np.vdot(loop[i],loop[(i+1)%4]) for i in range(4)]))
    maxphase=max(maxphase,abs(phase))
    rows.append([float(p0),float(p3),float(np.linalg.eigvalsh(F)[0]),float(phase)])
assert max(maxerr.values())<1e-8
z=np.ones(6)/16;w,mu,F,Q=qgt(z,np.zeros(6))
assert np.allclose(np.linalg.eigvalsh(F),[1/8]+[3/16]*3+[7/32]*2)
pn=np.array([sum(abs(w[N==k])**2) for k in range(4)])
assert np.allclose(pn,np.array([1,3,3,1])/8)
# Absolute clock phase after adding reference. For k cyclic states, square-root measurement success.
clock=[]
for k in [2,3,4,5,8]:
    pmod=np.array([pn[np.arange(4)%k==j].sum() for j in range(k)])
    success=sum(np.sqrt(pmod))**2/k
    states=np.column_stack([state(z,np.full(6,2*np.pi*j/k)) for j in range(k)])
    gram=states.conj().T@states
    assert np.linalg.matrix_rank(gram,tol=1e-9)==min(k,4)
    clock.append(dict(labels=k,success=success,rank=min(k,4)))
# Orthogonal one-record success/failure and finite positive gap.
assert abs(np.vdot(w,state(z,np.full(6,np.pi))))<1e-12
print(json.dumps(dict(total_basis=len(basis),support_by_n=[int(np.count_nonzero(minors[N==k])) for k in range(4)],determinant_polynomial=str(sp.expand(uniform)),uniform_fisher=np.linalg.eigvalsh(F).tolist(),uniform_number_probs=pn.tolist(),uniform_clock_qfi=4*(pn@np.arange(4)**2-(pn@np.arange(4))**2),clock=clock,weighted_cases=len(rows),minimum_fisher_eigenvalue=mincov,max_rectangle_phase=maxphase,errors=maxerr,rows=rows),indent=2))
