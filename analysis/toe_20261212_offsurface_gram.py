"""Off-surface odd/vector resolvents and complete charge-resolved static Gram.
No assertion of full unrestricted transfer; neutral dynamical kernels not solved."""
import json
from itertools import combinations,product
from collections import defaultdict,Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh_tridiagonal
from toe_20261212_spin11_induced import gamma

def w(r):
    q=2*r-8;n=4*r;k=144-q*q+10*q
    return [F(k,160),(F(n*(n+2),8)-F(k,16))/126,(F(n*(n-1),2)-F(n*(n+2),8))/360]

def ladder(beta,eps,eta):
    q=np.arange(-8,9,2,dtype=float)
    a=np.sqrt((144-q[:-1]**2-10*q[:-1])*(144-q[1:]**2+10*q[1:]))
    e,U=eigh_tridiagonal(-144+beta*q*q,eps*a);g=U[:,0];E=e[0]
    assert abs(g@g-1)<1e-12
    assert np.max(abs(g*g-g[::-1]**2))<1e-12
    # Odd spinor c=285/2-45/4=525/4; normalized c_i^dag rungs.
    qa=q[:-1]+.5;norm=np.sqrt(np.arange(8,0,-1)/8)
    oa=a[:-1]*norm[1:]/norm[:-1]
    def mat(di,off):return np.diag(di)+np.diag(off,1)+np.diag(off,-1)
    Ho=mat(-525/4+beta*qa**2+.75*eta,eps*oa)-E*np.eye(8)
    v=norm*g[:-1];ov=np.linalg.solve(Ho,v)
    # Vector pair B^dag rung: B B^dag= (144-q²-10q)/10.
    # Cauchy saturation <r+1|B_a^dag B_a^dag|r>=a_r/10
    # implies B_a|r+1> proportional to B_a^dag|r>.
    nv=np.sqrt((144-q[:-1]**2-10*q[:-1])/10)
    nd=np.sqrt((144-q[1:]**2+10*q[1:])/10)
    assert np.max(abs(nv*nd-a/10))<1e-12
    va=a[:-1]*nv[1:]/nv[:-1]
    Hv=mat(-135+beta*(q[:-1]+1)**2,eps*va)-E*np.eye(8)
    b=nd*g[1:];bd=nv*g[:-1]
    # neutral charge q has its response in the nine-dimensional singlet ladder
    qg=q*g;qs=U.T@qg
    assert abs(qs[0])<1e-12
    assert min(np.linalg.eigvalsh(Ho))>0 and min(np.linalg.eigvalsh(Hv))>0
    return dict(input=[beta,eps,eta],ground=float(E),singlet_gap=float(e[1]-E),
        odd_poles=np.linalg.eigvalsh(Ho).tolist(),odd_norm=float(v@v),
        odd_resolvent=float(v@ov),odd_resolvent_squared=float(ov@ov),
        odd_single_pole_residual=float(np.linalg.norm(Ho@v-(v@Ho@v)/(v@v)*v)),
        vector_normal=float(b@np.linalg.solve(Hv,b)),vector_anomalous=float(bd@np.linalg.solve(Hv,b)),
        vector_poles=np.linalg.eigvalsh(Hv).tolist(),charge_response=float(np.sum(qs[1:]**2/(e[1:]-E))),
        ground_probabilities=(g*g).tolist())
def grams():
    _,_,M=gamma()
    p=list(combinations(range(32),2));ix={a:i for i,a in enumerate(p)}
    V=np.zeros((496,10),complex);P0=np.zeros((496,496))
    for i,j in product(range(16),repeat=2):
        a=ix[i,16+j];b=ix[j,16+i];P0[a,a]+=.5;P0[a,b]+=.5;V[a]=M[:,i,j]
    P10=V@V.conj().T/16;P126=P0-P10;P360=np.eye(496)-P0
    psi=defaultdict(complex)
    def sign(t):return (-1)**sum(a>b for i,a in enumerate(t) for b in t[i+1:])
    for a in range(10):
        z=np.flatnonzero(V[:,a])
        for i,j in product(z,repeat=2):
            t=p[i]+p[j]
            if len(set(t))==4:psi[tuple(sorted(t))]+=sign(t)*np.conj(V[i,a]*V[j,a])
    psi={k:v for k,v in psi.items() if v}
    assert sum(abs(v)**2 for v in psi.values())==7680
    A=np.zeros((496,496),complex)
    for z,v in psi.items():
        for a,b in combinations(range(4),2):
            x=(z[a],z[b]);y=tuple(z[k] for k in range(4) if k not in (a,b))
            A[ix[x],ix[y]]=sign(x+y)*np.conj(v)
    AA=A@A.conj().T
    # Singular values are exact on invariant sectors, not assumed.
    singular=[]
    for P in (P10,P126,P360):
        eig=np.trace(AA@P).real/np.trace(P).real
        assert abs(eig-round(eig))<1e-9 and np.max(abs(AA@P-round(eig)*P))<1e-8
        singular.append(int(round(eig)))
    # Charge-resolved connected neutral Gram in canonical E_ij = c_i^dag c_j-r/8 delta.
    rows=[];I=np.eye(32);old=ladder(1.,.5,0.);probs=old['ground_probabilities']
    meanR=np.zeros((496,496),complex);meanE=np.zeros((1024,1024),complex)
    from math import lcm
    PP=[np.rint((16*P).real)+1j*np.rint((16*P).imag) for P in (P10,P126,P360)]
    assert all(np.array_equal(16*P,Q) for P,Q in zip((P10,P126,P360),PP))
    ref=None;refden=None
    for r in range(9):
        ws=w(r);R=sum(float(z)*P for z,P in zip(ws,(P10,P126,P360)))
        assert abs(np.trace(R).real-F(4*r*(4*r-1),2))<1e-9
        R4=np.zeros((32,32,32,32),complex)
        for a,b in zip(*np.nonzero(R)):
            i,j=p[a];k,l=p[b];v=R[a,b]
            R4[i,j,k,l]=R4[j,i,l,k]=v;R4[j,i,k,l]=R4[i,j,l,k]=-v
        u=r/8
        E=(u*np.einsum('ik,jl->ijkl',I,I)-R4.transpose(3,0,1,2)-u*u*np.einsum('ij,kl->ijkl',I,I)).reshape(1024,1024)
        assert np.max(abs(E-E.conj().T))<1e-12
        assert np.max(abs(E@I.ravel()))<1e-12
        # Exact Gaussian-integer proof of E(r)=r(8-r)/7 * E(1).
        den=lcm(64,*(16*v.denominator for v in ws))
        RI=sum(int(den*v/16)*P for v,P in zip(ws,PP))
        RI4=np.zeros((32,32,32,32),complex)
        for a,b in zip(*np.nonzero(RI)):
            i,j=p[a];k,l=p[b];v=RI[a,b]
            RI4[i,j,k,l]=RI4[j,i,l,k]=v;RI4[j,i,k,l]=RI4[i,j,l,k]=-v
        EI=(int(den*F(r,8))*np.einsum('ik,jl->ijkl',I,I)-RI4.transpose(3,0,1,2)-int(den*F(r,8)**2)*np.einsum('ij,kl->ijkl',I,I)).reshape(1024,1024)
        assert np.array_equal(EI,np.rint(EI.real)+1j*np.rint(EI.imag))
        assert np.max(abs(EI-den*E))<1e-9
        if r==0:assert not EI.any()
        elif r==1:ref=EI;refden=den
        else:
            assert max(np.max(abs(EI))*7*refden,np.max(abs(ref))*r*(8-r)*den)<2**53
            assert np.array_equal(7*EI*refden,r*(8-r)*ref*den)
        ev=np.linalg.eigvalsh(E);assert ev[0]>-1e-9
        vals=Counter(str(F(float(x)).limit_denominator(100000)) for x in ev)
        rows.append(dict(r=r,pair_weights=list(map(str,ws)),neutral_spectrum=dict(vals)))
        meanR+=probs[r]*R;meanE+=probs[r]*(E+(u-.5)**2*np.outer(I.ravel(),I.ravel()))
        if r in (0,8):assert np.max(abs(E))<1e-12
    expected=(944*np.eye(496)-64*P0+144*V@V.conj().T)/3680
    assert np.max(abs(meanR-expected))<1e-12
    assert abs(np.trace(meanE).real-(32*16-2*float(np.trace(meanR).real)-8))<1e-8 # trace sum Eij^dag Eij
    return dict(anomalous_singular_values_squared=singular,rows=rows,strong_mean_pair_residual=float(np.max(abs(meanR-expected))))
def run():
    rows=[ladder(*x) for x in [(1.,.5,0.),(.92246261479679,.461231307398395,-.15376177284295),(.9220208897414,.4614521699261,-.15376177284295),(.9,.46,-.15),(.95,.45,-.2)]]
    x=rows[0]
    assert abs(x['ground']+272)<1e-10
    assert x['odd_single_pole_residual']<1e-10
    assert abs(x['odd_resolvent']-1/58)<1e-12
    assert abs(x['vector_normal']-8644/11385)<1e-12
    assert abs(x['vector_anomalous']+1712/2277)<1e-12
    assert abs(x['charge_response']-8/69)<1e-12
    return dict(resolvents=rows,static_grams=grams(),scope='odd and vector-pair and charge scalar resolvents exact ladder reduction conditional on top singlet ground; static neutral Gram reconstructed; no full two-Nambu dynamical response or full RG')
if __name__=='__main__':print(json.dumps(run(),indent=2))
