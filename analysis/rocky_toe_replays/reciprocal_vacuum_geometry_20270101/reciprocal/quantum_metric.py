"""Full two-cell Cayley transverse vacuum linked by all eight chart modes.
The compact rotor is exact: one-link Gauss law fixes E=Q_L-3, no cutoff.
Static gauge angle dependence is gauge orbit; quantum metric is Var(Q_L).
"""
from pathlib import Path
import json,itertools as it
import numpy as np
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from cayley_u1 import matrices,D

def fixed_states(n,k):return sorted(sum(1<<i for i in ids) for ids in it.combinations(range(n),k))
def hop(s,i,j,n=16):
    bi=1<<(n-1-i);bj=1<<(n-1-j)
    if not (s&bj) or s&bi:return None
    a=(-1)**((s>>(n-j)).bit_count());u=s^bj
    a*=(-1)**((u>>(n-i)).bit_count())
    return u|bi,a

def build():
    _,T,num,Q16,C2=matrices()
    assert np.max(abs(T.imag))==0 and np.max(abs(Q16.imag))==0
    T=T.real.astype(int);Q8=(Q16.real/2).astype(int);assert np.array_equal(2*Q8,Q16)
    states=fixed_states(16,6);idx={s:i for i,s in enumerate(states)};n=len(states);assert n==8008
    fields=np.array([(s>>8).bit_count()-3 for s in states],int)
    L=[];V=[];Q=[]
    for col,s in enumerate(states):
        a,b=s>>8,s&255
        for M,trip in ((T,L),(Q8,Q)):
            for m,z in enumerate((a,b)):
                for i in np.flatnonzero(M[:,z]):
                    target=(int(i)<<8)|b if m==0 else (a<<8)|int(i)
                    row=idx[target];assert fields[row]==fields[col]
                    trip.append((row,col,M[i,z]))
        for i in range(8):
            for p,q,de in ((i,8+i,1),(8+i,i,-1)):
                z=hop(s,p,q)
                if z is None:continue
                target,sign=z;row=idx[target];assert fields[row]==fields[col]+de
                V.append((row,col,sign))
    def make(t):
        a,b,c=zip(*t);return coo_matrix((c,(a,b)),shape=(n,n)).tocsr()
    Hloc=make(L)+48*eye(n,format='csr',dtype=int);Hhop=make(V);Q=make(Q)
    for M in (Hloc,Hhop,Q):
        R=M-M.T;R.eliminate_zeros();assert R.nnz==0
    for M in (Hloc,Hhop,diags(fields**2,format='csr',dtype=int)):
        R=M@Q-Q@M;R.eliminate_zeros();assert R.nnz==0
    return Hloc,Hhop,Q,fields,len(V)

def run():
    Hloc,Hhop,Q,F,checks=build();n=len(F)
    # Shift nonzero N0_total out of low spectrum; exact on chosen N0_total=0.
    # Remaining Hloc gap is at least12: local env3+env3 unique under total charge6.
    Hp=Hloc.astype(float)+8*Q
    rng=np.random.default_rng(271828)
    rows=[];lead=3/686
    for t in (.0125,.025,.05,.1,.2,.5):
        H=Hp-t*Hhop
        e,v=eigsh(H,k=1,which='SA',tol=1e-12,v0=rng.normal(size=n))
        psi=v[:,0];w=psi**2
        assert np.linalg.norm(Q@psi)<1e-7 and abs(F@w)<1e-9
        metric=float((F*F)@w-(F@w)**2)
        # Fubini-Study overlap identity: g=sum |∂g|²−|<g|∂g>|²=Var(Q_L).
        theta=.0005
        # Stable overlap loss using the exact pair-character identity.
        fvals=np.unique(F);prob=np.array([w[F==f].sum() for f in fvals]);prob/=prob.sum()
        fdmetric=float(prob@((2/theta**2)*np.sin(theta*(fvals[:,None]-fvals[None,:])/2)**2)@prob)
        assert abs(fdmetric-metric)<2e-8
        if t<=.05:assert abs(metric/t**2-lead)<2e-6
        # With finite electric kinetic κ, this is the exact one-link physical
        # reciprocal vacuum. Uniform derivative at κ=0 is charge variance.
        kappa=1e-3
        ek=eigsh(H+diags(kappa*F*F),k=1,which='SA',tol=1e-12,v0=psi,return_eigenvectors=False)[0]
        fdE=(ek-e[0])/kappa;assert abs(fdE-metric)<1e-5
        # The same virtual transitions generate the dynamical electric inertia.
        # On a single gauge link J=i[Q_L,H]; no static angle response.
        a=float(e[0]);b=(F-F@w)*psi;j=H@b-a*b
        def solve(vec,omega):
            # Positive shift of the known ground direction is identically void
            # on b,j. Lowest other eigenvalue exceeds 8 in all controls.
            op=LinearOperator((n,n),matvec=lambda x:H@x-(a+omega)*x+20*psi*np.dot(psi,x))
            sol,info=cg(op,vec,rtol=1e-11,atol=1e-15,maxiter=300)
            assert info==0
            return float(vec@sol)
        inertia=2*solve(b,0.)
        diamagnetic=2*float(b@j)
        assert abs(diamagnetic-2*solve(j,0.))<1e-10
        ward=[]
        for omega in (1.,3.,5.):
            K=diamagnetic-solve(j,omega)-solve(j,-omega)
            K2=-omega**2*(solve(b,omega)+solve(b,-omega))
            assert abs(K-K2)<1e-10
            ward.append(dict(omega=omega,kernel=K,mixed_identity_residual=abs(K-K2)))
        if t<=.05:assert abs(inertia/t**2-2*lead/28)<2e-7
        rows.append(dict(t=t,ground=float(e[0]),quantum_metric=metric,metric_over_t_squared=metric/t**2,
                         fidelity_second_difference=fdmetric,energy_derivative=fdE,mean_charge=float(F@w),electric_inertia=inertia,
                         inertia_over_t_squared=inertia/t**2,diamagnetic=diamagnetic,
                         finite_frequency_Ward=ward))
    return dict(physical_Fock_states=n,exact_Gauss_hop_checks=checks,
        perturbative_quantum_metric_coefficient='3/686',perturbative_electric_inertia_coefficient='3/9604',transverse_gap_pair=28,
        Born_Oppenheimer='kappa(sum covariant rotor momenta squared + Tr quantum metric) + E_vac(A)',
        results=rows)
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('Gauss checks',out['exact_Gauss_hop_checks'],'metrics/t^2',[r['metric_over_t_squared'] for r in out['results']])
