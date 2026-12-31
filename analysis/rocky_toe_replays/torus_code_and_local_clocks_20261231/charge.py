"""Periodic detuning resonances, annealed tags, and positive port-balance protection."""
import itertools,json
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply

def history(n, g=.1, err=.35, det=1., pen=0.):
    # Occupied link prefix: 0=correct, 1=wrong, particle at length(prefix).
    words=[w for j in range(n) for w in itertools.product((0,1),repeat=j)]
    idx={w:i for i,w in enumerate(words)}
    c=np.array([(-1)**i/2 for i in range(n)])
    defects=[]; rows=[]; cols=[]; vals=[]
    for i,w in enumerate(words):
        G=np.zeros(n,dtype=int)
        for j,a in enumerate(w):
            if a: G[j]+=1; G[j+1]-=1
        defects.append(G)
        for a,t in ((0,g),(1,g*err)):
            if len(w)<n-1:
                j=idx[w+(a,)]
                rows.extend((i,j)); cols.extend((j,i)); vals.extend((t,t))
    G=np.array(defects)
    # defect unit is q_W-q_C=5; pen here coefficient in units of that squared difference.
    H=coo_matrix((vals,(rows,cols)),shape=(len(words),)*2).tocsr()
    E=det*G@c+pen*np.sum(G*G,axis=1)
    return words,G,H+diags(E)

def exact3():
    out=[]
    for g in (.1,.05,.02,.01,.005):
        w,G,H=history(3,g=g)
        e,U=eigh(H.toarray()); widx=w.index((1,1)); p0=U[0].conj()
        # Perturbative splitting of the degenerate zero mode / wrong-endpoint pair.
        tstar=np.pi/(1.5*(.35*g)**2)
        t=np.linspace(.7*tstar,1.3*tstar,2001)
        psi=(np.exp(-1j*t[:,None]*e)*p0)@U.T
        peak=float(max(abs(psi[:,widx])**2))
        at=float(abs((np.exp(-1j*tstar*e)*p0)@U[widx])**2)
        out.append(dict(g=g,tstar=tstar,peak_WW=peak,at_tstar=at))
    assert abs(out[-1]['peak_WW']-4/9)<.005
    return out

def quantum_tags():
    # Identical AF links select relative orientation, no site-specific frequencies.
    # Defect couples linearly to annealed quantum tags. Concavity test.
    out=[]
    for n in (4,6,8,10):
        spins=np.array(list(itertools.product((-1,1),repeat=n)))
        d=2**n; r=np.repeat(np.arange(d),n); c=np.array([[i^(1<<(n-1-j)) for j in range(n)] for i in range(d)]).ravel()
        transverse=coo_matrix((np.full(len(r),-.4),(r,c)),shape=(d,d)).tocsr()
        E=2*np.sum(spins[:,:-1]*spins[:,1:],axis=1)
        def ground(G):
            en,U=eigsh(transverse+diags(E+spins@G),k=1,which='SA',tol=1e-11,v0=np.ones(d))
            return float(en[0]), U[:,0]
        en0,psi=ground(np.zeros(n))
        corr=float(np.mean((abs(psi)**2)@(spins[:,:-1]*spins[:,1:])))
        G=np.zeros(n); G[0]=1;G[2]=-1
        ep,_=ground(G);em,_=ground(-G)
        assert abs(ep-em)<1e-8 and ep<en0
        out.append(dict(n=n,AF_neighbor=corr,defect_shift=ep-en0,conjugacy=abs(ep-em)))
    return out

def ports():
    # Identical microscopic centered density pairs on a star. A fixed N0
    # is encoded by equal number of positive and particle-hole ports.
    checks=0
    for m in (2,3,4,5,6):
        x=np.array(list(itertools.product((0,1),repeat=2*m)),dtype=int)
        y=x-.5
        pair=sum(y[:,i]*y[:,j] for i,j in itertools.combinations(range(2*m),2))
        # J times pairs, constant shift m/4
        shift=pair+m/4
        exact=.5*(np.sum(x,axis=1)-m)**2
        assert np.max(abs(shift-exact))==0.
        checks+=len(x)
    # Two endpoint separation via mislabelled (charge -2 vs +3) prefix.
    # Positive star energy coefficient pen=1/2 for five-unit physical charge
    # corresponds to 12.5 in dimensionless defect units.
    out=[]
    for n in (3,5,7,9,11):
        g=.1;err=.35;pen=1.
        w,G,H=history(n,g=g,err=err,det=0,pen=pen)
        psi0=np.zeros(len(w));psi0[0]=1
        D=np.sum(G*G,axis=1)
        A=H-diags(pen*D)
        rownorm=float(np.max(np.asarray(abs(A).sum(axis=1)).ravel()))
        bound=rownorm/(2*pen)
        second_bound=((np.linalg.norm(H@psi0)+rownorm)/(2*pen))**2
        tmax=200
        psi=expm_multiply(-1j*H,psi0,start=0,stop=tmax,num=401)
        prob=abs(psi)**2
        maxleak=float(np.max(prob[:,D>0].sum(axis=1)))
        assert maxleak<=min(bound,second_bound)+1e-9
        assert np.max(abs(prob.sum(axis=1)-1))<1e-9
        out.append(dict(n=n,states=len(w),observed_max_leakage=maxleak,
                        all_time_bound_energy=bound,all_time_bound_second_moment=second_bound,max_correct_end_probability=float(max(prob[:,w.index((0,)*(n-1))])),
                        max_norm_error=float(np.max(abs(prob.sum(axis=1)-1)))))
    return checks,out

def main():
    c,p=ports()
    r=dict(resonant_7_state=exact3(),annealed_quantum_tags=quantum_tags(),
           microscopic_port_identity_checks=c,positive_port_transport=p)
    print(json.dumps(r,indent=2,sort_keys=True))
if __name__=='__main__':main()
