"""Winding J mirror-only pairing, exact slab mass law and CAR gauge control."""
import json, math,itertools
import numpy as np
from scipy.linalg import eigh,svdvals,expm
from fractions import Fraction as F
import sympy as sp
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.])]
I2=np.eye(2)
def chain(L,M,Delta):
    T=M*np.eye(L)-np.eye(L,k=-1)
    H=np.block([[np.zeros((L,L)),T],[T.T,np.zeros((L,L))]])
    P=np.zeros_like(H);P[-1,-1]=1
    B=H+1j*Delta*P
    return H,P,B,T
def exact_schur():
    # exact rational arithmetic at zero tangential sine, independent M for identity.
    out=[]
    for L in range(2,8):
        for M in [F(1,5),F(1,2),F(4,5),F(2),F(4)]:
            for delta in [F(1,3),F(1),F(3)]:
                t=sp.eye(L)*sp.Rational(M.numerator,M.denominator)
                for i in range(1,L):t[i,i-1]=-1
                H=sp.zeros(2*L);H[:L,L:]=t;H[L:,:L]=t.T
                B=H.copy();B[-1,-1]=sp.I*sp.Rational(delta.numerator,delta.denominator)
                ind=[0,2*L-1];mid=[i for i in range(2*L) if i not in ind]
                eff=B.extract(ind,ind)-B.extract(ind,mid)*B.extract(mid,mid).inv()*B.extract(mid,ind)
                assert eff[0,0]==0 and eff[0,1]==sp.Rational(M.numerator,M.denominator)**L and eff[1,1]==B[-1,-1]
                eff2=eff[0,0]-eff[0,1]*eff[1,0]/eff[1,1]
                expected=sp.I*sp.Rational(M.numerator,M.denominator)**(2*L)/sp.Rational(delta.numerator,delta.denominator)
                assert sp.simplify(eff2-expected)==0
                # exact inverse block (when M nonzero)
                u=t.inv();iv=sp.zeros(2*L);P=sp.zeros(L);P[-1,-1]=1
                iv[:L,:L]=-sp.I*sp.Rational(delta.numerator,delta.denominator)*u.T*P*u
                iv[:L,L:]=u.T;iv[L:,:L]=u
                assert B*iv==sp.eye(2*L)
                out.append(dict(L=L,M=str(M),Delta=str(delta),effective_mass_over_i=str(sp.im(eff2))))
    return out

def min_mass(L,M,Delta):
    H,P,B,T=chain(L,M,Delta)
    if M==0:return 0.
    # use inverse norm for tiny singular values; exact closed inverse formula avoids roundoff cancellation
    Ti=np.zeros((L,L))
    for i in range(L):
        for j in range(i+1):Ti[i,j]=M**(-(i-j+1))
    inv=np.block([[-1j*Delta*(Ti.T@P[L:,L:]@Ti),Ti.T],[Ti,np.zeros_like(Ti)]])
    v=svdvals(inv)[0]
    result=1/v
    Ssum=sum(M**(-2*r) for r in range(1,L+1))
    usum=sum(M**(-r) for r in range(1,L+1))
    assert result>=1/(Delta*Ssum+usum)*(1-1e-9)
    assert result<=1/(Delta*Ssum)*(1+1e-9)
    return result
def dispersion_checks():
    rng=np.random.default_rng(78);maxres=0.;min_prob=1.
    # verify H_BdG^2=sin²+K² at real generic momenta, arbitrary L, pair
    for L,delta in itertools.product([2,4,7],[.2,1.,5.]):
        for _ in range(4):
            k=rng.uniform(-np.pi,np.pi,3);M=np.sum(1-np.cos(k));s=np.sin(k)
            H,P,B,T=chain(L,M,delta)
            Z=np.diag(np.r_[np.ones(L),-np.ones(L)])
            spin=sum(v*a for v,a in zip(s,S))
            # physical left chirality negative slope: -tau_z σ·s
            H_W=np.kron(H,I2)-np.kron(Z,spin)
            Hbdg=np.kron(S[2],H_W)+np.kron(S[0],delta*np.kron(P,I2))
            K=np.kron(S[2],H)+np.kron(S[0],delta*P)
            err=np.max(abs(Hbdg@Hbdg-(np.kron(K@K,I2)+np.dot(s,s)*np.eye(8*L))))
            maxres=max(maxres,float(err));assert err<1e-10
            e=eigh(Hbdg,eigvals_only=True)
            pred=math.sqrt(np.dot(s,s)+min_mass(L,M,delta)**2)
            assert abs(np.min(abs(e))-pred)<1e-10
    # all-zero support and spectrum at k=0, no Nambu double-count
    for L,delta in itertools.product([2,4,7],[.2,1.,5.]):
        H,P,B,T=chain(L,0,delta);K=np.kron(S[2],H)+np.kron(S[0],delta*P)
        e,U=eigh(K)
        zero=U[:,abs(e)<1e-10];assert zero.shape[1]==2
        # one physical boundary orbital, two Nambu partners.
        mask=np.zeros(4*L);mask[[0,2*L]]=1
        assert np.max(abs(zero.conj().T@np.diag(mask)@zero-I2))<1e-10
        assert abs(np.min(abs(e[abs(e)>1e-10]))-min(1.,delta))<1e-10
    # sample entire momentum grid; exact identity ensures continuum exclusion of other zeros.
    out=[]
    for L in [2,4,8]:
        for delta in [.2,1.,5.,20.]:
            mins=[];corners=[]
            for bits in itertools.product([0,1],repeat=3):
                M=2*sum(bits)
                if M:
                    v=min_mass(L,float(M),delta);corners.append(dict(bits=bits,lowest=v))
            for k in itertools.product(np.arange(9)*2*np.pi/9,repeat=3):
                M=np.sum(1-np.cos(k));s=np.sin(k)
                e=math.sqrt(np.dot(s,s)+min_mass(L,M,delta)**2)
                mins.append(e)
            assert sum(e<1e-12 for e in mins)==1
            out.append(dict(L=L,Delta=delta,grid_points=len(mins),zero_points=1,lowest_nonzero=min(e for e in mins if e>1e-12),corners=corners))
    # asymptotic tests at fixed M and large Delta and at fixed Delta, shrinking M
    asym=[]
    for L in [2,4,8]:
        for M in [.1,.05,.02,.01]:
            v=min_mass(L,M,1.);ratio=v/M**(2*L)
            asym.append(dict(L=L,M=M,Delta=1.,mass=v,small_M_ratio=ratio))
        for delta in [1.,10.,100.,1000.]:
            M=2.;v=min_mass(L,M,delta);ssum=sum(M**(-2*r) for r in range(1,L+1))
            asym.append(dict(L=L,M=M,Delta=delta,mass=v,large_Delta_ratio=v*delta*ssum))
    return dict(square_residual=maxres,grid=out,asymptotic=asym)
def arbitrary_static_flux():
    # Shared across layers; U1 charge +1 sector, its charge conjugate supplies holes.
    # At a nontrivial covariant flux, ker M=0. Pure gauge has one constant section per spin.
    rng=np.random.default_rng(247);L=3;N=L**3;ids=np.arange(N).reshape((L,)*3)
    rows=[]
    for typ in ['flat','pure_gauge','twist','random_flux']:
        phases=rng.uniform(-np.pi,np.pi,N)
        T=[]
        for j in range(3):
            A=np.zeros((N,N),complex)
            for x,y in zip(ids.ravel(),np.roll(ids,-1,axis=j).ravel()):
                if typ=='flat': angle=0
                elif typ=='pure_gauge':angle=phases[x]-phases[y]
                elif typ=='twist':angle=.27 if j==0 else 0
                else: angle=rng.uniform(-np.pi,np.pi)
                A[x,y]=np.exp(1j*angle)
            T.append(A)
        M=sum(np.eye(N)-(A+A.conj().T)/2 for A in T)
        D=sum(np.kron((A-A.conj().T)/(2j),sx) for A,sx in zip(T,S))
        M2=np.kron(M,I2);n=M2.shape[0]
        vals,U=eigh(M2);mask=abs(vals)<1e-10
        ker=U[:,mask]
        assert np.max(abs(D@ker))<1e-10 if ker.size else True
        layers=2;Tchain=np.kron(np.eye(layers),M2)-np.kron(np.eye(layers,k=-1),np.eye(n))
        Dchain=np.kron(np.eye(layers),D)
        H=np.block([[-Dchain,Tchain],[Tchain.conj().T,Dchain]])
        P=np.zeros_like(H);P[-n:,-n:]=np.eye(n)
        B=H+1j*P;e=svdvals(B);zeros=np.sum(e<1e-9)
        # B nullity equals ker M2 dimension by exact boundary recursion.
        assert zeros==mask.sum()
        rows.append(dict(type=typ,spatial_sites=N,dimension=B.shape[0],ker_M=int(mask.sum()),physical_zero_dimension=int(zeros),min_singular=float(e[-1])))
    return rows

def gauss_control():
    # small reciprocal Z3 compact link, two sites, q=-1,0,+1 per site.
    # Pair term spinless q+,q- is just CAR/gauge comparator, NOT 3D wall.
    q=[-1,0,1,-1,0,1];N=6;D=3*(2**N)
    def ann(j,b):
        if not (b>>j)&1:return None
        return b^(1<<j), (-1)**((b&((1<<j)-1)).bit_count())
    def cre(j,b):
        if (b>>j)&1:return None
        return b^(1<<j), (-1)**((b&((1<<j)-1)).bit_count())
    def site(b,e):return b*3+(e%3)
    diagGa=np.zeros((2,D),int);E2=np.zeros(D);num=np.zeros(D);pairnum=np.zeros(D)
    Hhop=np.zeros((D,D));Hp=np.zeros_like(Hhop)
    for b in range(2**N):
        n0=sum(q[i]*((b>>i)&1) for i in range(3));n1=sum(q[i]*((b>>i)&1) for i in range(3,6))
        for e in range(3):
            j=site(b,e);diagGa[:,j]=[(e-n0)%3,(-e-n1)%3]
            E2[j]=(min(e,3-e))**2;num[j]=b.bit_count();pairnum[j]=((b>>3)&1)*((b>>5)&1)
            # hopping from site0 to site1, electric e decreases q
            for i in range(3):
                a=ann(i,b)
                if a is None:continue
                c=cre(i+3,a[0])
                if c is not None:
                    i2=site(c[0],e-q[i]);Hhop[i2,j]+=a[1]*c[1]
            # gauge-neutral pair on site1: q=-1,+1, equal and opposite
            a=cre(3,b)
            if a is not None:
                c=cre(5,a[0])
                if c is not None:Hp[site(c[0],e),j]+=a[1]*c[1]
    Hhop=Hhop+Hhop.T;Hp=Hp+Hp.T
    for G in diagGa:
        phase=np.exp(2j*np.pi*G/3)
        assert np.max(abs(phase[:,None]*Hhop-Hhop*phase[None,:]))<1e-12
        assert np.max(abs(phase[:,None]*Hp-Hp*phase[None,:]))<1e-12
    assert np.max(abs((num[:,None]-num[None,:])*Hhop))==0
    assert np.max(abs((num[:,None]-num[None,:])*Hp))>0
    inds=np.flatnonzero(np.all(diagGa==0,axis=0))
    # independent parity check: both conserve even/odd sectors
    parity=(-1.)**num
    assert np.max(abs((parity[:,None]-parity[None,:])*Hp))==0
    psi=np.zeros(D,complex);psi[site(0,0)]=1.
    rows=[]
    for g in [0.,.5,2.]:
        H=-.7*Hhop+.9*Hp+g*np.diag(E2)
        for time in [1.,2.,4.]:
            v=expm(-1j*time*H)@psi;prob=abs(v)**2
            residual=1-sum(prob[inds]);assert abs(residual)<1e-12
            rows.append(dict(g=g,time=time,Gauss_defect=float(residual),charge_pair_occupation=float(prob@pairnum),number=float(prob@num),electric_energy=float(prob@E2)))
    return dict(hilbert_dimension=D,physical_dimension=len(inds),nonzero_hop_entries=int(np.count_nonzero(Hhop)),nonzero_pair_entries=int(np.count_nonzero(Hp)),evolution=rows)
if __name__=='__main__':
    print(json.dumps(dict(schur=exact_schur(),dispersion=dispersion_checks(),gauge=gauss_control(),static_flux=arbitrary_static_flux()),indent=2))
