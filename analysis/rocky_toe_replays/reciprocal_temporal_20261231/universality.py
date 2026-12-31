"""Quantum crossed-quartic mass scale without charge, sum-rule and cutoff tests."""
import json, math
import numpy as np
from scipy.sparse import diags, eye,kron,csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import ai_zeros
from scipy.linalg import eigh
from scipy.integrate import quad

def hsite(N,g=1.):
    aa=diags(np.sqrt(np.arange(1,N+2)),1,shape=(N+2,N+2))
    q=(aa+aa.T)/np.sqrt(2)
    p=(aa-aa.T)/(1j*np.sqrt(2))
    # construct q²,p² in larger space, crop after products
    q2=(q@q).tocsr()[:N,:N]; p2=(p@p).real.tocsr()[:N,:N];q=q.tocsr()[:N,:N]
    I=eye(N,format='csr')
    H=(kron(p2,I)+kron(I,p2))*.5+g*g*kron(q2,q2)
    QX=kron(q,I,format='csr');QY=kron(I,q,format='csr')
    R2=kron(q2,I,format='csr')+kron(I,q2,format='csr')
    return H.tocsr(),QX,QY,R2
def solve(N,g=1.,nodd=18):
    H,X,Y,R2=hsite(N,g)
    parity={(a,b):np.array([i*N+j for i in range(a,N,2) for j in range(b,N,2)]) for a,b in [(0,0),(1,0),(0,1),(1,1)]}
    ev={}; vv={}
    for ab,ind in parity.items():
        e,v=eigsh(H[ind,:][:,ind],k=nodd if ab==(1,0) else 3,which='SA',tol=1e-11,maxiter=20000,v0=np.random.default_rng(11).normal(size=len(ind)))
        ii=np.argsort(e); ev[ab]=e[ii]; vv[ab]=v[:,ii]
    v0=np.zeros(N*N);v0[parity[(0,0)]]=vv[(0,0)][:,0]
    v1=np.zeros_like(v0);v1[parity[(1,0)]]=vv[(1,0)][:,0]
    E0=ev[(0,0)][0]; E1=ev[(1,0)][0]; gap=E1-E0
    assert E0<.75*g**(2/3)+1e-6
    assert abs(E1-ev[(0,1)][0])<1e-8
    next_even=ev[(0,0)][1]; next_oddodd=ev[(1,1)][0]
    assert E1<min(next_even,next_oddodd)
    X0=(X@v0)[parity[(1,0)]]
    trans=np.abs(vv[(1,0)].T@X0)**2
    weights=2*(ev[(1,0)]-E0)*trans
    q2_0=np.vdot(v0,R2@v0).real
    q2_1=np.vdot(v1,R2@v1).real
    assert weights.sum()<=1.00001 and weights[0]<.99999
    return dict(N=N,g=g,E0=float(E0),E1=float(E1),gap=float(gap),next_even=float(next_even),next_oddodd=float(next_oddodd),
                ground_r2=float(q2_0),excited_r2=float(q2_1),dipole=float(trans[0]),oscillator_strength=float(weights[0]),
                oscillator_strength_partial=float(weights.sum()),first_odd_energies=ev[(1,0)].tolist(),
                first_odd_weights=weights.tolist())
def lower_bound():
    an,ap,_,_=ai_zeros(1)
    E1=(-an[0]-ap[0])/32**(1/3)
    return dict(E1_lower=float(E1),E0_upper=.75,gap_lower=float(E1-.75))

def projected_hopping(data,N=24):
    # Project exact (up to Fock truncation) cells onto first n low states in all parity sectors.
    H,X,Y,R2=hsite(N)
    E,U=eigsh(H,k=16,which='SA',tol=1e-10,v0=np.random.default_rng(13).normal(size=H.shape[0]));ind=np.argsort(E);E=E[ind];U=U[:,ind]
    n=len(E);X=U.T@(X@U);Y=U.T@(Y@U);R=U.T@(R2@U)
    # two cells, one bond. Odd first excitations doubly degenerate (x,y).
    H0=np.diag((E[:,None]+E[None,:]).ravel());I=np.eye(n)
    W=.5*(np.kron(R,I)+np.kron(I,R))-np.kron(X,X)-np.kron(Y,Y)
    coeff=data['dipole'];delta_r2=data['excited_r2']-data['ground_r2'];gap=data['gap']
    # Symmetric/antisymmetric excitation sectors have distinct exact swap parities;
    # construct projectors and independently diagonalize.
    Uplus=[];Uminus=[]
    for a in range(n):
        for b in range(a,n):
            v=np.zeros(n*n);v[a*n+b]=1
            if a!=b:
                v[b*n+a]=1;v/=np.sqrt(2)
                w=v.copy();w[b*n+a]*=-1;Uminus.append(w)
            Uplus.append(v)
    P=np.array(Uplus).T;M=np.array(Uminus).T
    out=[]
    for J in [.005,.01,.02,.05,.1]:
        H2=H0+J*W
        es=eigh(P.T@H2@P,eigvals_only=True,subset_by_index=[0,2])
        ea=eigh(M.T@H2@M,eigvals_only=True,subset_by_index=[0,1])
        a=ea[0]-es[0]; s=es[1]-es[0]
        pred_a=gap+J*delta_r2/2+J*coeff
        pred_s=gap+J*delta_r2/2-J*coeff
        out.append(dict(J=J,symmetric_gap=float(s),antisymmetric_gap=float(a),
                        splitting=float(a-s),splitting_over_J=float((a-s)/J),predicted_s=pred_s,predicted_a=pred_a))
    assert abs(out[0]['splitting_over_J']-2*coeff)<.03
    return dict(projected_local_states=n,two_cell_dimension=n*n,results=out)

def static_probe(N=32):
    H,X,Y,R=hsite(N)
    # x^2 is R2 minus y^2, compute with enlarged basis to prevent crop artifact.
    a=diags(np.sqrt(np.arange(1,N+2)),1,shape=(N+2,N+2));q=(a+a.T)/np.sqrt(2)
    X2=kron((q@q).tocsr()[:N,:N],eye(N,format='csr'),format='csr')
    ind=np.array([i*N+j for i in range(0,N,2) for j in range(0,N,2)])
    even=H[ind,:][:,ind].toarray();A=X2[ind,:][:,ind].toarray()
    E,U=eigh(even);v=U[:,0];c=U.T@A@v
    moment=c[0];variance=np.sum(c[1:]**2)
    susceptibility=np.sum(c[1:]**2/(E[1:]-E[0]))
    assert susceptibility>0 and variance>0
    rows=[]
    for t in [.0005,.001,.005,.01,.1,.5,1.]:
        Eg=eigh(even+t*A,eigvals_only=True,subset_by_index=[0,0])[0]
        observed=(Eg-E[0]-t*moment)/t**2
        assert Eg<=E[0]+t*moment+1e-10
        rows.append(dict(t=t,E_shift=float(Eg-E[0]),linear=t*moment,quadratic_pred=t*moment-t*t*susceptibility,observed_quadratic=float(observed)))
    assert abs(rows[0]['observed_quadratic']+susceptibility)<1e-3
    return dict(N=N,mean_x2=float(moment),variance_x2=float(variance),second_order_susceptibility=float(susceptibility),rows=rows)

def anomaly_comparator():
    # Supplied one-loop logarithmic potential V(v)=B v^4(log(v²/v0²)-1/2)
    # in physical local frame. Coordinate sigma=a v has minimum a v0.
    B=.02;v0=1.;a=np.array([.4,.7,1.,1.3,2.])
    sigma=a*v0
    # derivative of a^4 V(sigma/a) wrt sigma
    deriv=lambda s:4*B*s**3*np.log(s*s/(a*a*v0*v0))
    assert np.max(abs(deriv(sigma)))<1e-14
    assert np.max(abs(deriv(np.ones_like(a))))>.01
    return dict(a=a.tolist(),sigma_min=sigma.tolist(),uniform_sigma_gradient=deriv(np.ones_like(a)).tolist(),
                coordinate_curvature=(8*B*sigma*sigma).tolist())

def fermionic_cancellation():
    pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.])]
    s=np.array([1.,-1.])/np.sqrt(2)
    assert np.max(abs(pauli[0]@s+s))<1e-15
    assert abs(np.vdot(s,pauli[1]@s))<1e-15
    # Factorization cross terms sigma_i sigma_3 [-i partial_i, gxy].
    assert np.array_equal(-1j*pauli[0]@pauli[2],-pauli[1])
    assert np.array_equal(-1j*pauli[1]@pauli[2],pauli[0])
    I=quad(lambda u:2*np.sin(np.pi*(u-1))**2/(16*u*u),1,2,epsabs=1e-13)[0]
    E=(np.pi**2/2+I)
    rows=[]
    for R in [1,3,9,27,81]:
        trial=E/R**2;upper=(np.pi**2/2+1/16)/R**2
        assert trial<upper
        rows.append(dict(R=R,trial_energy=trial,upper_bound=upper))
    return rows

def main():
    rows=[solve(N) for N in [20,30,40,50]]
    base=rows[-1];bound=lower_bound()
    assert base['gap']>bound['gap_lower']
    assert abs(rows[-2]['gap']-base['gap'])<1e-5
    scale=[]
    for g in [.5,2.]:
        r=solve(40,g,nodd=8)
        scale.append(dict(g=g,E0_scaling=r['E0']/g**(2/3),gap_scaling=r['gap']/g**(2/3)))
        assert abs(r['gap']/g**(2/3)-base['gap'])<2e-5
    # physical lattice spacing b; exact dilation all energies scale 1/b and field variance b^-2
    refinements=[dict(b=b,physical_gap=base['gap']/b,physical_x2=base['ground_r2']/(2*b*b)) for b in [1,.5,.25,.125]]
    # Homogeneous adiabatic variation at fixed graph and spectral weights.
    pressure=[]
    for b in [.5,1.,2.]:
        E=base['E0']/b;V=b**3;rho=E/V
        db=b*1e-5
        p=-(base['E0']/(b+db)-base['E0']/(b-db))/((b+db)**3-(b-db)**3)
        assert abs(p/rho-1/3)<1e-8
        pressure.append(dict(b=b,energy=E,volume=V,rho=rho,pressure_fd=p,w=p/rho))
    return dict(bound=bound,fermionic_cancellation=fermionic_cancellation(),homogeneous_pressure=pressure,convergence=rows,scale=scale,hopping=projected_hopping(base),
                refinements=refinements,static_probe=static_probe(),local_anomaly_comparator=anomaly_comparator())
if __name__=='__main__':print(json.dumps(main(),indent=2))
