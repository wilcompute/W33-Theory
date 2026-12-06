import numpy as np
from itertools import product
from scipy.linalg import eigvalsh
from math import sin,cos,tan,exp,factorial
I2=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I=np.eye(4)
a=[np.kron(Z,p) for p in (X,Y,Z)]
b=np.kron(X,I2)
Gamma=np.kron(Y,I2)
th=.025
def expinv(A,t): return cos(t)*np.eye(len(A))+1j*sin(t)*A
def Bs(j,p): return cos(p)*b-sin(p)*a[j]
def U(p,m):
    R=expinv(b,-th*(m+3)/2)
    S=[expinv(Bs(j,p[j]),th/2) for j in range(3)]
    return R@S[0]@S[1]@S[2]@S[2]@S[1]@S[0]@R
def h(p,m):
    return sum(sin(v)*A for v,A in zip(p,a))+(m+sum(1-cos(v) for v in p))*b
for m,d in ((1,0),(-1,-1),(-3,2),(-5,-1),(-7,0)):
    count=sum((-1)**sum(bits) for bits in product((0,1),repeat=3) if m+2*sum(bits)>0)
    assert count==d
    # H^2 is multiaffine in cos(p_j), so its min occurs at a corner.
    gap=min(abs(m+2*sum(bits)) for bits in product((0,1),repeat=3))
    B=(th*(abs(m+3)+3))**2*exp(th*(abs(m+3)+3))/2
    assert B<th*gap and th*(abs(m+3)+3)<2
    for p in product(np.linspace(-np.pi,np.pi,7),repeat=3):
        v=U(p,m)
        assert np.max(abs(v.conj().T@v-I))<2e-15
        assert np.max(abs(Gamma@v@Gamma-v.conj().T))<2e-15
        assert np.linalg.norm(v-I+1j*th*h(p,m),2)<=B+1e-14
    print("mass, winding, certified minimum distance from quasiphase 0:",m,d,th*gap-B)

def wall(N,p):
    B=np.kron(np.eye(N),b)
    C=-1j*a[2]@b; P=(I+C)/2
    S=np.kron(np.roll(np.eye(N),1,axis=0),P)+np.kron(np.eye(N),I-P)
    Bz=S@B@S.conj().T
    ms=np.where(np.arange(N)<N//2,-.5,.5)
    R=np.zeros_like(Bz)
    for z,m in enumerate(ms):
        R[4*z:4*z+4,4*z:4*z+4]=expinv(b,-th*(m+3)/2)
    f,g=[np.kron(np.eye(N),expinv(Bs(j,p[j]),th/2)) for j in (0,1)]
    v=R@f@g@expinv(Bz,th)@g@f@R
    K=(v.conj().T-v)/(2j*th)
    G=np.kron(np.eye(N),Gamma)
    assert np.max(abs(G@K@G+K))<1e-12
    return v,eigvalsh(K)
for N in (24,40,64):
    L=N//2
    v,E=wall(N,(0,0))
    center=np.sort(abs(E))[:5]
    e,V=np.linalg.eigh(-1j*a[2]@b)
    chi=V[:,0]
    fs=tan(th*.5/2)/tan(th/2); ft=tan(th*1.5/2)/tan(th/2)
    # The C=-1 recurrence is psi[z-1]=(f/t)_z psi[z]; apply it from z=L-1.
    zz=np.arange(N)
    c=np.where(zz<L,fs**(L-1-zz),ft**(L-1-zz))/np.cos(th*np.where(zz<L,.5,1.5)/2)
    vec=np.kron(c,chi); vec/=np.linalg.norm(vec)
    assert center[3]<.02 and center[4]>.49
    print("N, four smallest maximum |K|, bulk onset, exact-profile finite rim residual",
          N,center[3],center[4],np.linalg.norm(v@vec-vec))
for p in (.005,.01,.02):
    _,E=wall(48,(p,0))
    s=np.sort(abs(E))[:4]
    assert np.max(abs(s/p-1))<.01
    print("p, four small absolute boundary energies divided by p",p,s/p)
