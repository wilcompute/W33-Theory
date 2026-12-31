"""Color-blind even-ring Wilson character inversion and joint SU(2) connection reconstruction."""
import itertools as it, collections, math, json
import numpy as np
import mpmath as mp
mp.mp.dps=75
rng=np.random.default_rng(1315802)

def paths(n,w,V,M):
    """K_r(z)=sum walks, exponent of positive seam crossing, to adjacent target n-1."""
    cur=[{} for _ in range(n)];cur[0][0]=1
    seq=[cur[-1]]
    for r in range(M):
        nex=[collections.defaultdict(int) for _ in range(n)]
        for j,poly in enumerate(cur):
            for a,c in poly.items():
                nex[(j+1)%n][a+(j==n-1)]+=c*w[j]
                nex[(j-1)%n][a-(j==0)]+=c*w[(j-1)%n]
                if j==1 and V:nex[j][a]+=c*V
        cur=[dict(p) for p in nex];seq.append(cur[-1])
    return seq

def poly(seq,m):
    """P^(m)(0)=i^m sum_l R[l] tr(W^l)/d; R exact integer."""
    R=collections.defaultdict(int)
    for r in range(m+1):
        sign=(-1)**r*math.comb(m,r)
        for a,c in seq[r].items():
            for b,e in seq[m-r].items():R[a-b]+=sign*c*e
    R={k:v for k,v in R.items() if v}
    assert all(R.get(-k,0)==(-1)**m*v for k,v in R.items())
    return R

def certificate(n,w,d):
    M=n*d+1; seqs={V:paths(n,w,V,M) for V in [0,1,-1]}
    polys=[]; ww=math.prod(w)
    for k in range(1,d+1):
        m=n*k; A=poly(seqs[0],m); p=poly(seqs[1],m+1);q=poly(seqs[-1],m+1)
        D={l:p.get(l,0)-q.get(l,0) for l in set(p)|set(q)};D={l:v for l,v in D.items() if v}
        assert max(map(abs,A))==max(map(abs,D))==k
        # pure winding k requires opposite-direction paths of lengths a=1+rn and b=(s+1)n-1.
        C=0; B=0
        for r in range(k):
            s=k-1-r;a=1+n*r;b=(s+1)*n-1
            assert a+b==m
            C+=math.comb(m,b)
            B+=(s+1)*math.comb(m+1,b+1)-r*math.comb(m+1,b)
        assert C>0 and B>0 and A[k]==-ww**k*C and D[k]==2*ww**k*B
        polys.append((A,D))
    return polys

def gen_unitary(d,global_phase=True):
    U=mp.eye(d)
    for _ in range(2*d+1):
        i,j=sorted(rng.choice(d,2,replace=False).tolist()); G=mp.eye(d)
        c=mp.mpf(3)/5; s=mp.mpf(4)/5; phase=mp.mpc(5,12)/13
        phase=phase**int(rng.integers(-4,5))
        G[i,i]=G[j,j]=c;G[i,j]=s*phase;G[j,i]=-s*phase.conjugate();U=G*U
    if global_phase:U=(mp.mpc(7,24)/25)**int(rng.integers(-3,4))*U
    return U
def ampseq(U,w,V,M):
    n=len(U);d=U[0].rows;cur=[mp.zeros(d) for _ in range(n)];cur[0]=mp.eye(d)
    seq=[cur[-1]];Ud=[x.H for x in U]
    for r in range(M):
        cur=[w[(j-1)%n]*U[(j-1)%n]*cur[(j-1)%n]+w[j]*Ud[j]*cur[(j+1)%n]+(V*cur[j] if j==1 else mp.zeros(d)) for j in range(n)]
        seq.append(cur[-1])
    return seq
def tr(A):return sum(A[i,i] for i in range(A.rows))
def derivative(seq,m,d):
    # Compute directly in the supplied noncommuting matrix links, not in cycle gauge.
    y=mp.mpc(0)
    for r in range(m+1):
        K=seq[r];L=seq[m-r]
        y+=(-1)**r*math.comb(m,r)*sum(K[i,j]*L[i,j].conjugate() for i in range(d) for j in range(d))
    y*=mp.j**m/d
    assert abs(y.imag)<mp.mpf('1e-40')
    return y.real
def eval_low(R,m,P,k):
    return (mp.j**m*(R.get(0,0)+sum(R.get(l,0)*P[l]+R.get(-l,0)*P[l].conjugate() for l in range(1,k)))).real
def newton(P,d):
    e=[mp.mpc(1)]
    for k in range(1,d+1):e.append(sum((-1)**(j-1)*d*P[j]*e[k-j] for j in range(1,k+1))/k)
    return [(-1)**j*v for j,v in enumerate(e)]
def test_ring(n,d,w,global_phase):
    polys=certificate(n,w,d)
    U=[gen_unitary(d,global_phase) for _ in range(n)]
    W=mp.eye(d)
    for x in U:W=x*W
    expected=[mp.mpc(1)]+[tr(W**k)/d for k in range(1,d+1)]
    maxunit=max(abs((W.H*W-mp.eye(d))[i,j]) for i in range(d) for j in range(d))
    seq={V:ampseq(U,w,V,n*d+1) for V in [0,1,-1]}
    P=[mp.mpc(1)]
    for k,(A,D) in enumerate(polys,1):
        m=n*k
        R=(derivative(seq[0],m,d)-eval_low(A,m,P,k))/(2*(mp.j**m*A[k]).real)
        I=(derivative(seq[1],m+1,d)-derivative(seq[-1],m+1,d)-eval_low(D,m+1,P,k))/(-2*(mp.j**(m+1)*D[k]).imag)
        P.append(mp.mpc(R,I))
    error=max(abs(a-b) for a,b in zip(P,expected)); assert error<mp.mpf('1e-40')
    coeff=newton(P,d); coef_err=max(abs(a-b) for a,b in zip(coeff,newton(expected,d)))
    # independent characteristic-polynomial check against actual matrix eigenspectrum.
    vals=np.linalg.eigvals(np.array(W.tolist(),complex))
    err=max(abs(a-b) for a,b in zip(np.array(coeff,complex),np.poly(vals)));assert err<1e-11
    return dict(n=n,d=d,weights=w,unitarity_residual=float(maxunit),moment_error=float(error),newton_error=float(coef_err),characteristic_error=float(err),largest_derivative=n*d+1,first_coefficient=A[1] if d==1 else polys[0][0][1],last_cos_integer=str(polys[-1][0][d]),last_detune_integer=str(polys[-1][1][d]))
cases=[]
# 240 exact integer polynomial identities, mixed cycle lengths and weights.
count=0
for n in (4,6,8,10,12):
    for w in [[1]*n,[1+(i%2) for i in range(n)],[int(rng.integers(1,4)) for _ in range(n)]]:
        certificate(n,w,8);count+=8*2
for n,d in [(4,2),(4,3),(4,4),(4,5),(6,3),(8,3),(8,4)]:
    cases.append(test_ring(n,d,[1+int(i%3==1) for i in range(n)],global_phase=d%2!=0))

# SU(2) joint connection tomography using color-blind word traces.
I2=np.eye(2);sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def make(a,v):return a*I2+1j*np.einsum('i,ijk->jk',v,sig)
def scalar(U):return float(np.trace(U).real/2)
qraw=rng.normal(size=(81,4));qraw/=np.linalg.norm(qraw,axis=1)[:,None]
Us=[make(x[0],x[1:]) for x in qraw];a=np.array([scalar(U) for U in Us])
# choose first 3 independent anchors (generic sample)
A=range(3); G=np.empty((3,3)); queries=81; pair=0
for i,j in it.product(A,A):
    if i==j:G[i,i]=1-a[i]**2
    elif i<j:G[i,j]=G[j,i]=a[i]*a[j]-scalar(Us[i]@Us[j]);pair+=1
R=np.linalg.cholesky(G) # anchor row vectors
# choose handedness from one oriented triple.
trip=scalar(Us[0]@Us[1]@Us[2]); det=trip-a[0]*a[1]*a[2]+a[2]*G[0,1]+a[0]*G[1,2]+a[1]*G[0,2]
assert abs(abs(det)-abs(np.linalg.det(R)))<1e-13
if np.linalg.det(R)*det<0:R[:,2]*=-1
V=np.zeros((81,3));V[:3]=R
for i in range(3,81):
    g=np.array([a[i]*a[j]-scalar(Us[i]@Us[j]) for j in A]);pair+=3
    V[i]=np.linalg.solve(R,g)
recovered=[make(a[i],V[i]) for i in range(81)]
O=np.linalg.solve(qraw[:3,1:],R)
assert np.max(abs(O@O.T-np.eye(3)))<1e-12 and np.linalg.det(O)>0
axis_error=float(np.max(abs(qraw[:,1:]@O-V)));assert axis_error<1e-12
words=1000;worst=0.
for _ in range(words):
    seq=rng.integers(0,81,size=int(rng.integers(2,15)));X=I2.astype(complex);Y=X.copy()
    for j in seq:
        X=X@Us[j];Y=Y@recovered[j]
    worst=max(worst,abs(np.trace(X-Y)))
assert worst<1e-11
# Reflect every axis: singles & pair traces same, triple changes, gauge inequivalent at rank3.
mirror=[make(a[i],V[i]*np.array([1,1,-1])) for i in range(81)]
pair_err=max(abs(scalar(X@Y)-scalar(mirror[i]@mirror[j])) for i,X in enumerate(recovered) for j,Y in enumerate(recovered))
assert pair_err<1e-12
trip_diff=abs(scalar(recovered[0]@recovered[1]@recovered[2])-scalar(mirror[0]@mirror[1]@mirror[2]))
assert abs(trip_diff-2*abs(det))<1e-12
print(json.dumps(dict(exact_even_ring_integer_checks=count,ring_tests=cases,SU2=dict(holonomies=81,single_traces=81,pair_traces=pair,oriented_triple_traces=1,total_traces=81+pair+1,axis_error=axis_error,random_word_checks=words,max_word_trace_error=float(worst),reflection_pair_trace_error=float(pair_err),reflection_triple_half_trace_difference=float(trip_diff),orientation_determinant=float(np.linalg.det(O)))),indent=2))
