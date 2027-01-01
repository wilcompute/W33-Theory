"""Sign-tag spectral selector and one-erasure-transparent reciprocal clock."""
import json
import numpy as np
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import eigsh, expm_multiply
from itertools import combinations
I2=np.eye(2)
X=np.array([[0,1],[1,0.]])
Z=np.diag([1.,-1.])
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
sing=np.array([0,1,-1,0.])/np.sqrt(2)
a=.55;b=.15;d=1.;g=.15;offset=1.

def vec(n):
    if n[2]<-1+1e-12:return np.array([0.,1.],complex)
    return np.array([np.sqrt((1+n[2])/2),(n[0]+1j*n[1])/np.sqrt(2*(1+n[2]))])
def full_clock(ns,c,q=None):
    m=len(ns);q=np.ones(m)/m if q is None else q
    kets=[vec(n) for n in ns];W=[];pins=[]
    for i,v in enumerate(kets):
        u=np.zeros(2*m,dtype=complex);w=u.copy()
        u[2*i:2*i+2]=v;w[2*i:2*i+2]=[-v[1].conjugate(),v[0].conjugate()]
        W.append(u);pins.append(w)
    rows=[(np.sqrt(q[j])*W[i]-np.sqrt(q[i])*W[j]).conjugate() for i,j in combinations(range(m),2)]
    rows.extend(v.conjugate() for v in pins)
    D1=np.array(rows);psi=np.einsum("i,ij->j",np.sqrt(q),W)
    n=2*m;D=np.vstack([np.kron(D1,np.eye(n)),np.kron(np.eye(n),D1)])
    B=np.zeros((m*m,n*n),complex)
    for i in range(m):
        for j in range(m):
            for s in range(2):
                for t in range(2):B[i*m+j,(2*i+s)*n+2*j+t]=sing[2*s+t]
    p=float(np.linalg.norm(B@np.kron(psi,psi))**2)
    L=np.vstack([D,c*B])
    H=np.block([[np.zeros((L.shape[1],L.shape[1])),L.conj().T],[L,np.zeros((L.shape[0],L.shape[0]))]])
    return H,p

def reduced_clock(p,c):
    # Exact active invariant six-port chiral block of the flat weighted parent.
    L=np.array([[0,np.sqrt(d),0],[0,0,np.sqrt(2*d)],[c*np.sqrt(p),c*np.sqrt(.5-2*p),c*np.sqrt(.5+p)]])
    return np.block([[np.zeros((3,3)),L.T],[L,np.zeros((3,3))]])
def selector(H):
    return np.kron(H@H+b*H,I2)+a*np.kron(H,Z)
def cubic(p,c):
    lo=0.;hi=c*c*p
    for _ in range(100):
        x=(lo+hi)/2
        if x*((d-x)*(2*d-x)+c*c*(1.5*d-x))>2*c*c*d*d*p:hi=x
        else:lo=x
    return (lo+hi)/2

def selectors():
    rows=[]
    for ns in [tet,tet[[0,0,1,1]],tet[[0,1,2,0]]]:
        for c in [.05,.25,.5]:
            H,p=full_clock(ns,c);r=np.sqrt(cubic(p,c))
            assert r<a-b and a+b<1 and 2*r<a+b
            e=np.linalg.eigvalsh(selector(H))
            assert np.allclose(e[:2],[r*r-(a+b)*r,r*r-(a-b)*r],atol=1e-10)
            assert abs(e[2])<1e-10
            rows.append(dict(p=p,c=c,r=r,gap=float(e[1]-e[0]),target_gap=2*b*r,
                             dark_gap=float(e[2]-e[1]),lower_dark_gap_formula=r*(a-b-r),
                             dimension=len(e),energy=[float(x) for x in e[:3]]))
    scales=[]
    for T in [2,8,32,128,1024,2**20]:
        p=1/(4*T*T);r=np.sqrt(cubic(p,.5));gap=2*b*r;sep=r*(a-b-r)
        scales.append(dict(T=T,p=p,r=r,clock_gap=gap,dark_separation=sep,ratio=sep/gap,
                           inverse_gap=1/gap))
    # Sign tag supplies nonanalytic lower envelope without changing polynomial H'.
    # A fixed analytic tag-free filter with nonzero linear slope fails both-sign selection.
    # Even the double-well quartic selector plus linear slope puts one branch above dark.
    tagfree=[dict(r=r,fplus=r**4-d*r*r+b*r,fminus=r**4-d*r*r-b*r,both_below_zero=False) for r in [1e-1,1e-3,1e-6]]
    return rows,scales,tagfree

def ramsey(p=.25,c=.30):
    H=reduced_clock(p,c);r=np.sqrt(cubic(p,c))
    ev,U=np.linalg.eigh(H);v=U[:,np.argmin(abs(ev-r))]
    Gamma=np.diag([1.,1.,1.,-1.,-1.,-1.]);w=Gamma@v
    assert np.linalg.norm(H@v-r*v)<1e-12 and np.linalg.norm(H@w+r*w)<1e-12
    vplus=np.kron(v,[0.,1.]);vminus=np.kron(w,[1.,0.])
    phi=(vplus+vminus)/np.sqrt(2);phim=(vplus-vminus)/np.sqrt(2)
    R=np.kron(Gamma,X);O=selector(H)
    assert np.linalg.norm(R@vplus-vminus)<1e-12
    e,u=np.linalg.eigh(O)
    rows=[]
    for t in [0.,1.,2.,6.,12.,25.]:
        v0=u@(np.exp(-1j*t*e)*(u.conj().T@phi));z=float(np.vdot(v0,R@v0).real)
        target=float(np.cos(2*b*r*t));assert abs(z-target)<1e-12
        rows.append([t,z,target])
    # A supplied product grading/tag flip pulse prepares the superposition from
    # the chosen lower ground state, without coupling to higher modes.
    pulse=(np.eye(12)-1j*R)/np.sqrt(2);pulsed=pulse@vminus
    pulse_rows=[]
    for t in [0.,1.,3.,7.,12.,25.]:
        v0=u@(np.exp(-1j*t*e)*(u.conj().T@pulsed))
        z=float(np.vdot(v0,R@v0).real);target=-float(np.sin(2*b*r*t))
        assert abs(z-target)<1e-12
        pulse_rows.append([t,z,target])
    x=phi.reshape(6,2);y=phim.reshape(6,2)
    tag_lost_trace_distance=float(np.linalg.norm(x@x.conj().T-y@y.conj().T,ord='nuc')/2)
    assert tag_lost_trace_distance<1e-12
    return dict(r=r,readout=rows,ground_pulse_readout=pulse_rows,tag_lost_phase_distinguishability=tag_lost_trace_distance),phi

def geometry():
    rows=[]
    for E in [.25,.5,1.,2.]:
        H0,p0=full_clock(tet,g*E);H1,p1=full_clock(tet[[0,0,1,1]],g*E)
        O0=selector(H0);O1=selector(H1);n=len(O0);eta=.001
        G=np.block([[O0+eta*np.eye(n),-eta*np.eye(n)],[-eta*np.eye(n),O1+eta*np.eye(n)]])
        e,u=np.linalg.eigh(G);prob=float(np.linalg.norm(u[:n,0])**2)
        assert prob>.5 and e[0]<0
        rows.append(dict(E=E,ground_energy=float(e[0]),balanced_probability=prob,
                         uncoupled_gap=abs((cubic(p0,g*E)-(a+b)*np.sqrt(cubic(p0,g*E)))-
                                           (cubic(p1,g*E)-(a+b)*np.sqrt(cubic(p1,g*E))))))
    return rows

def code(q):
    a0=np.arange(q)
    idx=[];jdx=[]
    for j in range(q):
        idx.extend(a0*q*q+((a0+j)%q)*q+(a0+2*j)%q);jdx.extend([j]*q)
    V=csr_matrix((np.ones(q*q)/np.sqrt(q),(idx,jdx)),shape=(q**3,q))
    assert np.linalg.norm((V.T@V).toarray()-np.eye(q))<1e-12
    # commuting stabilizer projectors: global X shift and Z constraint x0-2x1+x2=0.
    xx=np.array(np.unravel_index(np.arange(q**3),(q,q,q))).T
    ids=np.arange(q**3);rr=np.concatenate([np.ravel_multi_index(((xx+r)%q).T,(q,q,q)) for r in range(q)])
    PX=csr_matrix((np.ones(q**4)/q,(rr,np.tile(ids,q))),shape=(q**3,q**3))
    PZ=diags(((xx[:,0]-2*xx[:,1]+xx[:,2])%q==0).astype(float))
    assert np.linalg.norm((PX@V-V).data)<1e-12 and np.linalg.norm((PZ@V-V).data)<1e-12
    assert np.linalg.norm((PX@PZ-V@V.T).data)<1e-12
    return V,2*eye(q**3,format='csr')-PX-PZ

def decoder(q,s,t):
    u=3-s-t;iv=pow(t-s,-1,q)
    x,y=np.indices((q,q));j=(y-x)*iv%q;z=(x+(u-s)*j)%q
    perm=(j*q+z).ravel();return csr_matrix((np.ones(q*q),(perm,np.arange(q*q))),shape=(q*q,q*q))
def pairlift(O,q,s,t):
    U=decoder(q,s,t)
    return U.T@kron(csr_matrix(O),eye(q,format='csr'),format='csr')@U
def liftfull(W,q,s,t):
    u=3-s-t;xx=np.array(np.unravel_index(np.arange(q**3),(q,q,q)))
    perm=np.ravel_multi_index(xx[[s,t,u]],(q,q,q))
    U=csr_matrix((np.ones(q**3),(perm,np.arange(q**3))),shape=(q**3,q**3))
    return U.T@kron(W,eye(q,format='csr'),format='csr')@U
def logical_h(p,E,q):
    M=selector(reduced_clock(p,g*E))+offset*np.eye(12)
    # logical padding state high, bare matter energy on all logical labels
    O=np.zeros((q,q));O[:12,:12]=M;O[12:,12:]=4*np.eye(q-12)
    return O+E*np.eye(q)

def protected():
    q=13;p=.25;E=2.;V,C=code(q)
    O=[logical_h(p,x,q) for x in [0,E]]
    W=[];Hs=[];maxres=0
    for o in O:
        assert np.min(np.linalg.eigvalsh(o))>0
        lifts={};H=0
        for s,t in combinations(range(3),2):
            P=pairlift(o,q,s,t);F=liftfull(P,q,s,t);lifts[(s,t)]=P
            res=F@V-V@csr_matrix(o);maxres=max(maxres,float(np.linalg.norm(res.data)));H=H+F/3
        W.append(lifts)
        # all-intact code-selecting parent; for a single absent share its occupancy
        # coefficient vanishes, and only the complementary pair lift has weight 1.
        Delta=10.
        assert Delta>np.max(np.linalg.eigvalsh(o))
        Hs.append((H+Delta*C).tocsr())
    assert maxres<1e-11
    ev=eigsh(Hs[1],k=4,which='SA',return_eigenvectors=False,tol=1e-10,v0=np.ones(q**3))
    ev=np.sort(ev);exact=np.linalg.eigvalsh(O[1])[:4];assert np.max(abs(ev-exact))<1e-8
    # Actual entangled matter+clock input in matter-energy eigenbasis.
    rng=np.random.default_rng(772)
    psi=rng.normal(size=(2,q))+1j*rng.normal(size=(2,q))
    psi/=np.linalg.norm(psi)
    T=3.4
    eo,uo=zip(*[np.linalg.eigh(o) for o in O])
    def logical_at(t):
        return np.array([u@(np.exp(-1j*t*e)*(u.conj().T@v)) for e,u,v in zip(eo,uo,psi)])
    target=logical_at(T)
    omega=np.eye(q)/np.sqrt(q)
    rows=[];errmax=0.
    for time in [0.,.19,1.2,2.9,T]:
        physical=np.array([expm_multiply(-1j*time*H,V@z) for H,z in zip(Hs,psi)])
        assert np.linalg.norm(physical-np.array([V@z for z in logical_at(time)]))<1e-10
        for erased in range(3):
            s,t=[i for i in range(3) if i!=erased]
            # Keep the discarded register solely as a Stinespring/environment label.
            M=physical.reshape(2,q,q,q).transpose(0,1+s,1+t,1+erased).reshape(2,q*q,q)
            evolved=np.array([expm_multiply(-1j*(T-time)*w[(s,t)],m) for w,m in zip(W,M)])
            dec=decoder(q,s,t)
            decoded=np.array([(dec@v).reshape(q,q,q) for v in evolved])
            amp_target=target[:,:,None,None]*omega[None,None,:,:]
            residual=float(np.linalg.norm(decoded-amp_target));errmax=max(errmax,residual)
            assert residual<2e-10
            # trace out the syndrome and discarded environment to verify matter coherences.
            Y=decoded.reshape(2*q,q*q);rho=Y@Y.conj().T
            red_err=float(np.linalg.norm(rho-np.outer(target.ravel(),target.ravel().conj())))
            assert red_err<2e-10
            rows.append(dict(loss_time=time,erased=erased,amplitude_residual=residual,density_residual=red_err))
    # Negative control: absent-share terms removed but surviving weight erroneously stays 1/3.
    slower=logical_at(T/3)
    slow_infidelity=float(1-abs(np.vdot(slower,target))**2)
    assert slow_infidelity>.1
    return dict(code_prime=q,code_dimension=q**3,logical_dimension=q,active_dimension=12,
                intact_pair_intertwining=maxres,physical_ground_spectrum=ev.tolist(),
                logical_ground_spectrum=exact.tolist(),ground_residual=float(np.max(abs(ev-exact))),
                max_erasure_amplitude_residual=errmax,erasure_rows=rows,
                negative_control_unweighted_loss_infidelity=slow_infidelity)

def main():
    rows,scales,tagfree=selectors()
    ram,_=ramsey()
    return dict(selector=rows,growth=scales,analytic_filter_negative_control=tagfree,ramsey=ram,
                geometry=geometry(),protected=protected())
if __name__=='__main__':print(json.dumps(main(),indent=2))
