"""Chiral reciprocal interval clock: paired history-constraint singular values."""
import numpy as np
from itertools import combinations
from fractions import Fraction as F
import json
from pathlib import Path
I2=np.eye(2)
ps=np.array([0,1,-1,0],complex)/np.sqrt(2)
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)

def ket(n):
    if n[2]<-1+1e-12:return np.array([0,1.],complex)
    return np.array([np.sqrt((1+n[2])/2),(n[0]+1j*n[1])/np.sqrt(2*(1+n[2]))])
def dirs(ns):return np.array([ket(n) for n in ns])
def parent(kets,q=None,path=False):
    """D1 row-local constraint amplitudes; paths or flat weighted direction graph."""
    m=len(kets)
    if q is None:q=np.ones(m)/m
    w=np.sqrt(q)
    W=[]; pins=[]
    for i,a in enumerate(kets):
        b=np.array([-a[1].conjugate(),a[0].conjugate()])
        A=np.zeros(2*m,complex);P=A.copy()
        A[2*i:2*i+2]=a;P[2*i:2*i+2]=b;W.append(A);pins.append(P)
    rows=[]
    if path:
        assert np.allclose(q,1/m)
        for i in range(m-1):
            # Both spin polarizations of each propagation constraint.
            rows.extend([(W[i+1]-W[i]).conjugate(),(pins[i+1]-pins[i]).conjugate()])
    else:
        for i,j in combinations(range(m),2):
            rows.append((w[j]*W[i]-w[i]*W[j]).conjugate())
    rows.extend(x.conjugate() for x in pins)
    D1=np.array(rows)
    psi=np.einsum('i,ij->j',w,W)
    K=D1.conj().T@D1
    assert np.linalg.norm(D1@psi)<1e-12
    d=min(1,2-2*np.cos(np.pi/m)) if path and m>1 else 1.
    ev=np.linalg.eigvalsh(K)
    assert abs(ev[1]-d)<1e-11
    if not path:assert np.linalg.norm(K-(np.eye(2*m)-np.outer(psi,psi.conj())))<1e-11
    return D1,psi,d

def build(kets,q=None,path=False):
    D1,psi,d=parent(kets,q,path)
    n=len(psi);m=n//2;Ia=np.eye(n)
    D=np.vstack([np.kron(D1,Ia),np.kron(Ia,D1)])
    S=np.kron(psi,psi); B=np.zeros((m*m,n*n),complex)
    # Address-pair labels retained; the comparison map removes only the spin singlet.
    for i in range(m):
        for j in range(m):
            for a in range(2):
                for b in range(2):B[i*m+j,(2*i+a)*n+2*j+b]=ps[2*a+b].conjugate()
    Q=B.conj().T@B
    assert np.linalg.norm(B@B.conj().T-np.eye(m*m))<1e-12
    p=float(np.linalg.norm(B@S)**2)
    rho=np.array([psi[2*i:2*i+2] for i in range(m)]).T
    rho=rho@rho.conj().T
    assert abs(p-np.linalg.det(rho).real)<1e-12
    return D,B,S,d,p

def chiral(D,B,c):
    L=np.vstack([D,c*B]);m,n=L.shape
    H=np.zeros((m+n,m+n),complex)
    H[:n,n:]=L.conj().T;H[n:,:n]=L
    return H,L

def cubic_lambda(p,c,d=1.):
    if p==0:return 0.
    lo,hi=0.,c*c*p
    for _ in range(100):
        z=(lo+hi)/2
        y=z*((d-z)*(2*d-z)+c*c*(1.5*d-z))-2*c*c*d*d*p
        if y>0:hi=z
        else:lo=z
    return (lo+hi)/2

def solve(kets,q,path,c,full=False):
    D,B,source,d,p=build(kets,q,path)
    H,L=chiral(D,B,c)
    E,V=np.linalg.eigh(L.conj().T@L);lam=max(0,float(E[0]));phi=V[:,0]
    assert E[1]>=d-1e-10
    lo=c*c*p*(1-c*c/d);hi=c*c*p
    assert lo-1e-11<=lam<=hi+1e-11
    r=0 if p<1e-14 else np.sqrt(lam/(c*c*p))
    overlap=abs(np.vdot(source,phi))**2
    assert overlap>=1-lam/d-1e-10
    row=dict(p=p,d=d,c=c,lambda_min=lam,gap=2*np.sqrt(lam),rate_ratio=float(r),source_overlap=float(overlap),dimension=len(H))
    if not path:
        expected=cubic_lambda(p,c)
        assert abs(lam-expected)<1e-11
        row['cubic_lambda']=expected
    if full:
        he,hv=np.linalg.eigh(H)
        assert np.max(abs(he+he[::-1]))<1e-10
        # Entire positive spectrum, compared with independent squared Hamiltonian.
        assert np.max(abs(he[-len(E):]-np.sqrt(np.maximum(E,0))))<3e-8
        if p>1e-12:
            t=np.pi/(2*np.sqrt(lam))
            a0=np.r_[source,np.zeros(H.shape[0]-len(source))]
            a=hv@(np.exp(-1j*t*he)*(hv.conj().T@a0))
            pb=float(np.sum(abs(a[-len(B):])**2));pa=float(np.linalg.norm(a[:len(source)])**2)
            row.update(transfer_B=pb,remaining_A=pa,exposure=float(t),branch_spectral_residual=float(np.max(abs(he+he[::-1]))),matter_coherence_abs=float(abs(np.vdot(a0,a))))
            assert pb>.85
    return row

def reciprocal():
    D,B,src,d,p=build(dirs(tet),None,False)
    H0,_=chiral(D,B,0.)
    H1,_=chiral(D,B,1.)
    V=H1-H0
    n=len(H0);J=.85;g=.10;Em=2*J
    # The fixed central offset C ensures positivity of the full chiral clock.
    # It is not a cooling ground-clock construction.
    offset=np.linalg.norm(H0,2)+g*Em*np.linalg.norm(V,2)
    Hm=J*(np.eye(2)-np.array([[0,1],[1,0]],float))
    Htot=np.kron(np.eye(2),H0+offset*np.eye(n))+np.kron(Hm,np.eye(n)+g*V)
    eig=np.linalg.eigvalsh(Htot)
    tar=np.sort(np.r_[np.linalg.eigvalsh(H0)+offset,np.linalg.eigvalsh(H0+g*Em*V)+offset+Em])
    assert eig[0]>-1e-9 and np.max(abs(eig-tar))<1e-9
    a0=np.r_[src,np.zeros(n-len(src))]
    Hc=H0+g*Em*V
    lam=cubic_lambda(p,g*Em)
    e,u=np.linalg.eigh(Hc)
    exposure=np.pi/(2*np.sqrt(lam));a=u@(np.exp(-1j*exposure*e)*(u.conj().T@a0))
    coherence=float(abs(np.vdot(a0,a)))
    # Explicit full matrix propagation of equal matter-energy superposition in computational basis.
    # |0> equals (|+>+|->)/sqrt2; remove bare offset/energy only for comparing magnitude.
    e2,u2=np.linalg.eigh(Htot)
    phi0=np.r_[a0,np.zeros(n)]
    out=u2@(np.exp(-1j*exposure*e2)*(u2.conj().T@phi0))
    M=np.array([out[:n],out[n:]])
    R=M@M.conj().T
    U=np.array([[1,1],[1,-1]],float)/np.sqrt(2)
    R=U.T@R@U
    assert abs(2*abs(R[0,1])-coherence)<1e-9
    return dict(J=J,g=g,excitation=Em,p=p,central_gap=2*np.sqrt(lam),relative_clock_rate=np.sqrt(lam)/(g*Em*np.sqrt(p)),offset=float(offset),minimum_energy=float(eig[0]),matter_coherence_abs=coherence,full_bipartite_residual=float(abs(2*abs(R[0,1])-coherence)),transfer_B=float(np.linalg.norm(a[-len(B):])**2),full_dimension=len(Htot))

def geometry():
    # Conditional geometry switch on the same address/violation port space.
    # These are selected central branches, not full ground states.
    D0,B0,s0,d0,p0=build(dirs(tet),None,False)
    D1,B1,s1,d1,p1=build(dirs(tet[[0,0,1,1]]),None,False)
    eta=.001;g=.1;rows=[]
    for E in [.25,.5,1.,2.]:
        H0,L0=chiral(D0,B0,g*E);H1,L1=chiral(D1,B1,g*E)
        n=len(H0);H=np.zeros((2*n,2*n),complex)
        H[:n,:n]=H0+eta*np.eye(n);H[n:,n:]=H1+eta*np.eye(n)
        H[:n,n:]=-eta*np.eye(n);H[n:,:n]=-eta*np.eye(n)
        e,u=np.linalg.eigh(H)
        k=np.where(abs(e)<.5)[0][0]
        ground_weight=float(np.linalg.norm(u[:n,0])**2)
        central_weight=float(np.linalg.norm(u[:n,k])**2)
        assert central_weight>.5
        rows.append(dict(E=E,central_energy=float(e[k]),central_balanced_weight=central_weight,full_ground_energy=float(e[0]),full_ground_balanced_weight=ground_weight))
    return rows

def main():
    import sympy as sp
    p,c,d,z=sp.symbols('p c d z')
    polynomial=z*(z-d)*(z-2*d)-c*c*(p*(z-d)*(z-2*d)+(sp.Rational(1,2)-2*p)*z*(z-2*d)+(sp.Rational(1,2)+p)*z*(z-d))
    expected=z**3-(3*d+c*c)*z*z+(2*d*d+sp.Rational(3,2)*c*c*d)*z-2*c*c*d*d*p
    assert sp.expand(polynomial-expected)==0
    rng=np.random.default_rng(317)
    rows=[]
    # Arbitrary pure-direction and weight histories. Constant number of types.
    for i in range(16):
        m=2+i%4
        ns=rng.normal(size=(m,3));ns/=np.linalg.norm(ns,axis=1)[:,None]
        q=rng.dirichlet(np.ones(m));c=.08+.025*(i%6)
        rows.append(solve(dirs(ns),q,False,c,full=i<4))
    # Same multiset, different histories: compressed parent dependence is only p.
    reorder=[]
    for seq in ([0,0,1,1],[0,1,0,1],[0,1,1,0],[0,1,2,0],[0,0,1,2]):
        kets=dirs(tet[list(seq)])
        row=dict(sequence=list(seq),path=solve(kets,None,True,.20),flat=solve(kets,None,False,.20))
        reorder.append(row)
    assert len(set(round(r['flat']['gap'],12) for r in reorder[:3]))==1
    assert max(r['path']['gap'] for r in reorder[:3])-min(r['path']['gap'] for r in reorder[:3])>1e-7
    null=solve(dirs([tet[0]]*2),None,False,.25)
    assert null['lambda_min']<1e-12
    # Fixed invariant interval while coordinate count grows. Two close spinors
    # reproduce p=1/(4T²); evaluate exact cubic by cancellation-free bisection.
    growth=[]
    c=.25
    for T in [2,4,8,16,32,64,128,256,1024,2**20]:
        p=1/(4*T*T);lam=cubic_lambda(p,c)
        r=np.sqrt(lam/(c*c*p))
        asym=1/np.sqrt(1+.75*c*c)
        cal=r/asym
        upper=1/np.sqrt(1-(3+c*c)*c*c*p/(2+1.5*c*c))
        assert np.sqrt(1-c*c)<=r<=1 and 1-1e-12<=cal<=upper+1e-12
        # epsilon = .01 gap error. Chiral c=√((2ε−ε²)d), path/flat.
        dp=2-2*np.cos(np.pi/T) if T<1024 else 4*np.sin(np.pi/(2*T))**2
        eps=.01;cp=np.sqrt((2*eps-eps*eps)*min(dp,1));cf=np.sqrt(2*eps-eps*eps)
        growth.append(dict(T=T,p=p,lambda_min=lam,raw_rate_ratio=r,calibrated_rate_ratio=cal,calibrated_upper=upper,conservative_path_exposure=T/(cp*(1-eps)),conservative_flat_exposure=T/(cf*(1-eps))))
    # Fixed-radius ordered geometrical locality: graph Laplacian Rayleigh of centered addresses.
    # Degree ≤ Dmax, rates ≤ J, maximum address jump ≤ R. Test random graphs with all
    # nearest edges to ensure connectedness; compare exact gap and bound 6 J Dmax R²/(T²−1).
    loc=[]
    for T in [16,32,64,128]:
        R=3;J=1.;K=np.zeros((T,T));degree=np.zeros(T,int)
        for i in range(T):
            for j in range(i+1,min(T,i+R+1)):
                if j==i+1 or rng.random()<.4:
                    z=.2+.8*rng.random();K[i,i]+=z;K[j,j]+=z;K[i,j]-=z;K[j,i]-=z;degree[i]+=1;degree[j]+=1
        v=np.arange(T)-(T-1)/2
        ray=float(v@K@v/(v@v));gap=float(np.linalg.eigvalsh(K)[1]);bound=6*J*degree.max()*R*R/(T*T-1)
        assert gap<=ray+1e-12 and ray<=bound+1e-12
        loc.append(dict(T=T,jump=R,maxdegree=int(degree.max()),gap=gap,rayleigh=ray,gap_upper=bound))
    # Exact protected-code first-order coupling obstruction. Four-spin singlet
    # code via total spin: single-site Pauli compressions are scalar; at least
    # one two-site swap acts nontrivially.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);P=[X,Y,Z]
    def site(a,i):return np.kron(np.kron(np.eye(2**i),a),np.eye(2**(3-i)))
    Jr=[sum(site(a,i) for i in range(4))/2 for a in P];Q2=sum(x@x for x in Jr)
    ev,u=np.linalg.eigh(Q2);C=u[:,abs(ev)<1e-10]
    assert C.shape==(16,2)
    KL=max(np.linalg.norm(C.conj().T@site(a,i)@C) for a in P for i in range(4))
    S=(np.eye(16)+sum(site(a,0)@site(a,1) for a in P))/2
    pair=np.linalg.eigvalsh(C.conj().T@S@C)
    assert KL<1e-12 and np.allclose(pair,[-1,1])
    return dict(symbolic_cubic=True,random_rows=rows,chronology=reorder,null=null,scaling=growth,locality=loc,protected_clock=dict(single_site_KL=KL,two_site_swap_eigenvalues=pair.tolist()),reciprocal=reciprocal(),geometry=geometry())
if __name__=='__main__':
    print(json.dumps(main(),indent=2))
