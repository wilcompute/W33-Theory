"""One fixed exchange-channel dilation; inequivalent counts from monitoring."""
import numpy as np,math,json
from scipy.linalg import expm
from scipy.special import comb
def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
def main():
    rng=np.random.default_rng(147)
    cases=[];maxerr=0.;adapt=0.;countres=0.
    for d in [2,3,4]:
        I=np.eye(d*d); S=swap(d)
        for q in [.02,.1,.25]:
            K=np.stack([np.sqrt(1-q)*I,np.sqrt(q)*S])
            V=K.reshape(2*d*d,d*d)
            assert np.max(abs(V.conj().T@V-I))<1e-12
            for t in [q,max(q,.2),.75,1.]:
                p=q/t;c=np.sqrt(1-t);s=np.sqrt(t)
                C=np.array([[np.sqrt(max(0,1-p)/(1-q)),0],
                            [np.sqrt(p/2)*c/np.sqrt(1-q),1j*np.sqrt(p/2)*s/np.sqrt(q)],
                            [np.sqrt(p/2)*c/np.sqrt(1-q),-1j*np.sqrt(p/2)*s/np.sqrt(q)]])
                M=np.einsum('aj,jxy->axy',C,K)
                J=lambda A:np.einsum('aij,akl->ikjl',A,A.conj()).reshape(d**4,d**4)
                err=max(np.max(abs(C.conj().T@C-np.eye(2))),np.max(abs(J(M)-J(K))),np.max(abs(np.einsum('aij,aik->jk',M.conj(),M)-I)))
                maxerr=max(maxerr,float(err))
                # Retained independent reference and interventions between ticks: same output regardless of unraveling
                dim=2*d*d;z=rng.normal(size=dim)+1j*rng.normal(size=dim);z/=np.linalg.norm(z);rho=np.outer(z,z.conj())
                r=rho.copy();s0=rho.copy()
                KR=[np.kron(A,np.eye(2)) for A in K];MR=[np.kron(A,np.eye(2)) for A in M]
                for step in range(6):
                    G=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim));G=(G+G.conj().T)/2;W=expm(1j*.07*G)
                    # fixed branch of a trace-nonincreasing adaptive instrument, plus coherent control
                    D=np.diag(rng.uniform(.3,1,dim))@W
                    r=D@sum(A@r@A.conj().T for A in KR)@D.conj().T
                    s0=D@sum(A@s0@A.conj().T for A in MR)@D.conj().T
                    adapt=max(adapt,float(np.max(abs(r-s0))))
                # Count-conditioned offdiagonal block across swap parities: exact PGF and conditional contrast
                n=19; m=np.arange(n+1);pn=comb(n,m)*p**m*(1-p)**(n-m)
                weighted=pn*(1-2*t)**m
                countres=max(countres,float(abs(pn.sum()-1)),float(abs(weighted.sum()-(1-2*q)**n)),float(abs(m@pn-n*p)))
                cases.append({'d':d,'channel_q':q,'kick_t':t,'event_probability':p,'expected_count_19':n*p,'unobserved_parity_coherence':float(weighted.sum()),'mean_count':float(m@pn),'independent_reference_instrument_residual':float(np.max(abs(r-s0)))})
    # for continuous dephasing D=.4 and horizon 3, exact kick counts Poisson; no unique rate
    D=.4;T=3;ct=[]
    for t in [.001,.02,.2,.75,1.]:
        rate=D/t
        # Full scaled cumulant generator for observed counts, parity block evaluated at z=1
        ct.append({'kick_strength':t,'rate':rate,'mean_count':rate*T,'coherence':math.exp(-2*D*T),'count_variance':rate*T})
    assert maxerr<1e-12 and adapt<1e-12 and countres<1e-11
    print(json.dumps({'status':'pass','cases':cases,'max_fixed_dilation_residual':maxerr,'max_instrument_residual':adapt,'max_count_residual':countres,'continuous':ct},indent=2))
if __name__=='__main__':main()
