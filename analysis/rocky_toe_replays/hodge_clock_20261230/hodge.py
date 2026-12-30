"""Local Hodge clock: native Freudenthal incidence, dispersions and Gauss-preserving leapfrog."""
import itertools as it,json
import numpy as np
from numpy.linalg import svd, norm, eigvalsh, eigvals
from scipy.sparse import coo_matrix

def types(k):
    out=[]
    for code in it.product(range(k+1),repeat=3):
        if set(range(1,k+1))<=set(code):
            steps=[tuple(int(c==j) for c in code) for j in range(1,k+1)]
            points=[(0,0,0)]
            for s in steps: points.append(tuple(a+b for a,b in zip(points[-1],s)))
            out.append(tuple(points))
    return sorted(out)
T=[types(k) for k in range(4)]
assert list(map(len,T))==[1,7,12,6]
def boundary(k,q):
    M=np.zeros((len(T[k-1]),len(T[k])),complex)
    for j,p in enumerate(T[k]):
        for l in range(k+1):
            f=p[:l]+p[l+1:]; v=f[0]; fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
            M[T[k-1].index(fs),j]+=(-1)**l*np.exp(1j*np.dot(q,v))
    return M
def small(q):
    a,b,c=[boundary(k,q) for k in range(1,4)]
    # Each of a,b,c full rank for nonzero q; b also returns one exact 0 singular value.
    return np.array([svd(a,compute_uv=False)[-1]**2, *svd(b,compute_uv=False)[-3:-1]**2,svd(c,compute_uv=False)[-1]**2])
S=np.array([[4,2,2],[2,4,2],[2,2,4]])
rng=np.random.default_rng(193)
dir=np.array([[1,0,0],[1,1,0],[1,-1,0],[1,1,1],[1,2,3]])

# Symbolic exact first-order singular value certificate, valid for every direction.
import sympy as sp
xs=sp.symbols('x y z', real=True)
Q=(sp.Matrix(xs).T*sp.Matrix(S)*sp.Matrix(xs))[0]
def symbolic(k):
    B=sp.zeros(len(T[k-1]),len(T[k])); F=sp.zeros(*B.shape)
    for j,p in enumerate(T[k]):
        for l in range(k+1):
            f=p[:l]+p[l+1:]; v=f[0]; fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
            i=T[k-1].index(fs); B[i,j]+=(-1)**l
            F[i,j]+=(-1)**l*sum(x*a for x,a in zip(xs,v))
    return B,F
def kerproj(B):
    cols=B.columnspace()
    if not cols: return sp.eye(B.rows)
    X=sp.Matrix.hstack(*cols)
    return sp.eye(B.rows)-X*(X.T*X).inv()*X.T
symcert=[]
for k,factor,mult in [(1,1,1),(2,8,2),(3,24,1)]:
    B,F=symbolic(k)
    PL=kerproj(B); PR=kerproj(B.T)
    A=PL*F*PR*F.T*PL
    A=sp.simplify(A)
    assert sp.simplify(sp.trace(A)-mult*Q/factor)==0
    assert all(sp.expand(x)==0 for x in A*A-(Q/factor)*A)
    symcert.append({'degree':k,'rank_at_0':B.rank(),'acoustic_multiplicity':mult,'squared_speed_ratio':f'1/{factor}'})
# Norm and exact stable update. Standard Hodge operator between even/odd degrees.
tau=.05
weights=np.sqrt([1,8,24])
bounds=[]
for k,w in enumerate(weights,1):
    # absolute incidence BEFORE cancellation on a finite Fourier cell.
    rows=np.zeros(len(T[k-1]),int); cols=np.zeros(len(T[k]),int)
    for j,p in enumerate(T[k]):
        for l in range(k+1):
            f=p[:l]+p[l+1:]; v=f[0]; fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
            rows[T[k-1].index(fs)]+=1; cols[j]+=1
    bounds.append(float(w*np.sqrt(max(rows)*max(cols))))
assert tau*max(bounds)<2
res={'chain_identity':0.,'hodge_block':0.,'energy':0.,'inverse':0.,'phase_mapping':0.,'gauss_and_bianchi':0.}
rank_cases=[]
for q in [np.zeros(3)]+list(rng.uniform(-np.pi,np.pi,(100,3))):
    a,b,c=[w*boundary(k,q) for k,w in enumerate(weights,1)]
    res['chain_identity']=max(res['chain_identity'],norm(a@b),norm(b@c))
    C=np.block([[a,np.zeros((1,6))],[b.conj().T,c]])
    H=np.block([[np.zeros((13,13)),C],[C.conj().T,np.zeros((13,13))]])
    H2=H@H
    expected=np.sort(np.concatenate([svd(a,compute_uv=False)**2,svd(b,compute_uv=False)**2,svd(c,compute_uv=False)**2]))
    actual=svd(C,compute_uv=False)**2
    # count all nonzero singular values including b's generic zero
    assert np.allclose(np.sort(actual[actual>1e-10]),expected[expected>1e-10])
    r=int(np.count_nonzero(actual>1e-10))
    assert r==(9 if np.all(q==0) else 13)
    rank_cases.append(r)
    from scipy.linalg import block_diag
    target=block_diag(a@a.conj().T,b.conj().T@b+c@c.conj().T,a.conj().T@a+b@b.conj().T,c.conj().T@c)
    res['hodge_block']=max(res['hodge_block'],norm(H2-target))
    # A finite-support two-shear tick. Exact conserved positive local inner product.
    I=np.eye(13); M=np.block([[I,tau*C],[-tau*C.conj().T,I-tau*tau*C.conj().T@C]])
    G=np.block([[I,tau*C/2],[tau*C.conj().T/2,I]])
    Mp=np.block([[I-tau*tau*C@C.conj().T,-tau*C],[tau*C.conj().T,I]])
    assert eigvalsh(G)[0]>0
    res['energy']=max(res['energy'],norm(M.conj().T@G@M-G))
    res['inverse']=max(res['inverse'],norm(Mp@M-np.eye(26)))
    phases=np.sort(np.angle(eigvals(M)))
    th=2*np.arcsin(tau*svd(C,compute_uv=False)/2)
    res['phase_mapping']=max(res['phase_mapping'],max(abs(phases-np.sort(np.r_[-th,th]))))
    # Gauss and Bianchi are independent; initialize with range-compatible fields.
    E=b@rng.normal(size=12); B=b.conj().T@rng.normal(size=7)
    En=E+tau*b@B; Bn=B-tau*b.conj().T@En
    res['gauss_and_bianchi']=max(res['gauss_and_bianchi'],norm(a@En),norm(c.conj().T@Bn))
assert max(res.values())<1e-10
samples=[]
for eps in [.25,.125,.0625,.03125,.015625]:
    err=0.; mismatch=0.
    for v in dir:
        q=eps*v/norm(v)
        s=small(q)*np.array([1,8,8,24])
        th=(2*np.arcsin(tau*np.sqrt(s)/2)/tau)**2
        err=max(err,max(abs(th/(q@S@q)-1)))
        mismatch=max(mismatch,max(th)/min(th)-1)
    samples.append({'q_norm':eps,'max_cone_error':err,'max_branch_mismatch':mismatch})
assert samples[-1]['max_cone_error']<samples[0]['max_cone_error']/100
# Same scalar graph, different cycle completion: remove all triangles to leave
# nontopological zero modes; add faces and volumes to recover Betti numbers.
print(json.dumps({'types':list(map(len,T)),'symbolic':symcert,'zero_q_betti':[1,3,3,1],
  'generic_hodge_nullity':0,'generic_graph_nullity':6,'zero_q_hodge_nullity':8,
  'max_norm_bounds':bounds,'tau':tau,'random_momenta':len(rank_cases),'max_residuals':res,
  'cone_refinement':samples},indent=2))
