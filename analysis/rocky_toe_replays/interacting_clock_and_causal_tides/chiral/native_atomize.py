"""Directed interior mass-gap and finite Chebyshev range for native W33 atomization."""
from fractions import Fraction as F
from native_gap_roundoff import *

# Same exact r=2 Gaussian-rational hopping construction as make_basis,
# but keep the interior and mixed blocks instead of eliminating them.
H=sp.Matrix([[sp.Rational(a) for a in row]
             for row in json.loads(w.DATA)['harmonic_period_basis']])
J=80*H*(H.T*H).inv()
scale=int(sp.ilcm(*[x.q for x in J]))
J=np.array((J*scale).tolist(),dtype=np.int64)
Uplus=np.array([[-1,0],[0,1j],[1j,0],[0,1]],complex)
Uminus=np.array([[1,0],[0,-1j],[1j,0],[0,1]],complex)
assert np.array_equal(w.A@Uplus,Uplus)
assert np.array_equal(w.A@Uminus,-Uminus)
assert np.array_equal(Uplus.conj().T@Uplus,2*np.eye(2))
assert np.array_equal(Uminus.conj().T@Uminus,2*np.eye(2))
def pr(K):
    p=Uplus.conj().T@K@Uminus/2
    return p.real/scale+1j*(p.imag/scale)
def sub(ix): return np.array([2*j+a for j in ix for a in (0,1)])
ii,bb=sub(w.interior),sub(w.boundary)
def kernel(lam):
    K=np.kron(np.eye(80),pr((8+lam)*scale*w.g5)).astype(complex)
    for e,(a,b) in enumerate(w.ed):
        if e in w.vol: continue
        h=w.g5@(-2*scale*np.eye(4)+sum(w.gamma[j]*J[e,j]/2 for j in range(3)))
        K[2*a:2*a+2,2*b:2*b+2]=pr(h)
        K[2*b:2*b+2,2*a:2*a+2]=pr(h.conj().T)
    return K,um(4,U,ma(K))

# All intermediate Gaussian dyadics here are below 2^45.
# Use seventeen dyadic samples: nearest sample distance <=1/16.
gI=F(7,4)
worst=0.
for k in range(17):
    lam=-1.5+k*.125
    K,entryerr=kernel(lam); C=K[np.ix_(ii,ii)]
    e=positive(C,um(len(ii),entryerr),float(gI+F(1,16)))
    assert e is not None,(lam,la.svdvals(C)[-1])
    worst=max(worst,e)
print('interior static mass gap >',gI,'max directed residual',worst)
def norm_cert(A,err,target):
    # Check norm(A_exact) < target by a directed Gram factorization.
    n=A.shape[1]; Ah=A.conj().T; H=Ah@A
    tau=down(target**2)
    G=-H.copy(); G.flat[::n+1]+=tau
    L=la.cholesky(G,lower=True,check_finite=False); LH=L.conj().T
    # Independently validate its factor and a positive spectral floor
    # for L L^H, then use the resulting strict margin.
    Li=la.solve_triangular(L,np.eye(n,dtype=complex),lower=True,check_finite=False)
    Z=np.eye(n)-L@Li
    res=um(n,product_error(L,Li,np.eye(n),Z))
    assert res<1
    rho=down(down(1-res)/opupper(Li))
    floor=down(rho*rho)
    E=us(um(n,product_error(L,LH,G,G-L@LH)),um(n,us(dot_err(Ah,A),um(4,U,us(ma(H),tau,ma(G))))),
      um(err,us(um(2,opupper(A)),err)))
    assert E < floor,(floor,E)
    return E
K,err=kernel(-1.5)
B1=K[np.ix_(bb,ii)]; B2=K[np.ix_(ii,bb)]
be=um(up(math.sqrt(B1.size)),err)
B=30
norm_cert(B1,be,B)
norm_cert(B2,be,B)
C=K[np.ix_(ii,ii)]
ce=um(len(ii),err)
eta=F(83,10)
for A,F0 in ((C,B2),(C.conj().T,B1.conj().T)):
    Y=la.solve(A,F0,check_finite=False)
    re=um(up(math.sqrt(F0.size)),product_error(A,Y,F0,F0-A@Y))
    y_err=up(us(re,be,um(ce,opupper(Y)))/float(gI))
    norm_cert(Y,y_err,down(float(eta)))
for lam in (-1.5,.5):
    K,ee=kernel(lam)
    norm_cert(K[np.ix_(ii,ii)],um(len(ii),ee),20.)
# Convexity for the mass interpolation, then add the time sine as a norm-one term.
M=21
# At t=0, use exact Schur factorization and the new mixed bound.
g0=1/(1/gI+(1+eta**2)/5)
n=1
while True:
    delta=2*((M-gI)/(M+gI))**n
    perturb=B*delta+B*B/gI*delta**2
    if perturb<g0/2:
        break
    n+=1
print('directed norm B <',B,'norm C(t) <=',M,'mixed solve norm at time zero <',float(eta))
print('full native lower gap',float(g0))
print('Chebyshev n',n,'residual <=',float(delta),'time range <=',4*n-1)
print('decoupling perturbation <=',float(perturb),'decoupling gap >=',float(g0-perturb))
print('congruence gap >=',float(g0/(1+B*(1+delta)/gI)**2))

# A shorter-range bridge: set F -> (1-u)F and E ->
# E - (2u-u^2) F P(C) F^*, and certify the Schur complement
# directly, instead of literally conjugating by the triangular matrix.
n_short=1
while True:
    d_short=2*((M-gI)/(M+gI))**n_short
    s_err=B*B/gI*d_short
    if s_err<g0/2:
        break
    n_short+=1
s_floor=g0-s_err
path_floor=1/(1/gI+(1+(B/gI)**2)/s_floor)
print('short direct Schur construction Chebyshev n',n_short,'time range <=',2*n_short-1)
print('short all-u Schur error <=',float(s_err),'active gap >=',float(s_floor),
      'full path gap >=',float(path_floor))
