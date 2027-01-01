"""Native incidence supercharge, exact pairing and curvature-block deletion."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
def torus(L):
    faces=[]
    for i,j in it.product(range(L),repeat=2):
        a=i*L+j;b=((i+1)%L)*L+j;c=((i+1)%L)*L+(j+1)%L;d=i*L+(j+1)%L
        faces.extend([tuple(sorted((a,b,c))),tuple(sorted((a,c,d)))])
    assert len(set(faces))==2*L*L
    return L*L,sorted(set(e for f in faces for e in it.combinations(f,2))),sorted(faces)
def k5():return 5,list(it.combinations(range(5),2)),list(it.combinations(range(5),3))
def ops(n,E,F,theta,w):
    u=np.exp(1j*theta); ix={e:i for i,e in enumerate(E)}
    A=np.zeros((len(E),n),complex);B=np.zeros((len(F),len(E)),complex)
    for q,(i,j) in enumerate(E):A[q,i]=-1;A[q,j]=u[q]
    for q,(i,j,k) in enumerate(F):B[q,ix[i,j]]=1;B[q,ix[j,k]]=u[ix[i,j]];B[q,ix[i,k]]=-1
    C=np.zeros((len(F),n),complex)
    for q,(i,j,k) in enumerate(F):C[q,k]=u[ix[i,j]]*u[ix[j,k]]-u[ix[i,k]]
    assert np.max(abs(B@A-C))<1e-12
    A=A*np.sqrt(w[1])[:,None]/np.sqrt(w[0])[None,:]
    B=B*np.sqrt(w[2])[:,None]/np.sqrt(w[1])[None,:]
    C=C*np.sqrt(w[2])[:,None]/np.sqrt(w[0])[None,:]
    assert np.max(abs(B@A-C))<1e-12
    return A,B,C
def spectra(A,B):
    Q=np.hstack([A,B.conj().T]);E=Q.conj().T@Q;O=Q@Q.conj().T
    Bd=block_diag(A.conj().T@A,B@B.conj().T)
    a,b,d=[np.maximum(np.linalg.eigvalsh(H),0) for H in (E,O,Bd)]
    return a,b,d,E,O,Bd
def f(x,t,m):return np.log(-np.expm1(-t*(x+m)))
def test():
    rng=np.random.default_rng(7761)
    rows=[];split=[];count=0
    for geom,cell in [('K5',k5()),('torus3',torus(3)),('torus4',torus(4)),('torus6',torus(6))]:
        n,E,F=cell;chi=n-len(E)+len(F)
        phi=rng.normal(size=len(E))
        v=rng.normal(size=n);base=np.array([v[i]-v[j] for i,j in E])
        for trial in range(3):
            w=[np.exp(rng.uniform(-.6,.6,d)) for d in [n,len(E),len(F)]]
            for eps in [0,.001,.01,.1,.5]:
                th=base+eps*phi
                A,B,C=ops(n,E,F,th,w)
                a,b,d,EH,OH,BD=spectra(A,B)
                c2=np.linalg.norm(C)**2
                assert abs(sum(d)-sum(b))<1e-8
                assert abs(sum(d*d)-sum(b*b)+2*c2)<1e-7
                # All equal mass choices exact cancellation aside from index, arbitrary curvature and weighted metrics.
                errors=[];slip=[]
                for tm,mass in it.product([.001,.03,.1,1.],[.01,.2,2.,70.]):
                    exact=sum(f(a,tm,mass))-sum(f(b,tm,mass))-chi*f(0,tm,mass)
                    broken=sum(f(d,tm,mass))-sum(f(b,tm,mass))-chi*f(0,tm,mass)
                    assert abs(exact)<1e-8 and broken>=-1e-8
                    # Strong concavity of log: exact all-curvature sandwich.
                    def curvature(x):
                        z=np.exp(-tm*(x+mass))
                        return tm*tm*z/(1-z)**2
                    lo=curvature(max(a.max(),d.max()))*c2
                    hi=curvature(0)*c2
                    assert lo-1e-8<=broken<=hi+1e-8
                    errors.append(abs(exact));slip.append(broken);count+=1
                # compare curvature squared and heat small-time slope at finite dimensions.
                theta=1e-4
                # remove cancellation by expm1, and constant index/linear cancellation
                # Use the exact second-moment identity to remove catastrophic
                # cancellation of the linear/constant terms. Higher terms
                # are the convergent entire exponential series.
                from math import factorial
                dh=-c2+sum((-1)**k*theta**(k-2)/factorial(k)*(np.sum(d**k)-np.sum(b**k)) for k in range(3,13))
                if c2<1e-25: # flat spectrum is exactly paired
                    assert abs(dh)<1e-12
                    dh=0.0
                if c2>1e-6:assert abs(dh/c2+1)<.03
                # Verify gauge covariance at the operator level.
                g=rng.normal(size=n);A2,B2,C3=ops(n,E,F,th+np.array([g[i]-g[j] for i,j in E]),w)
                gv=np.exp(1j*g);ge=np.exp(1j*g[np.array(E)[:,0]]);gf=np.exp(1j*g[np.array(F)[:,0]])
                assert np.max(abs(A2-ge[:,None]*A*gv.conj()[None,:]))<1e-12
                assert np.max(abs(B2-gf[:,None]*B*ge.conj()[None,:]))<1e-12
                assert np.max(abs(C3-gf[:,None]*C*gv.conj()[None,:]))<1e-12
                if trial==0:
                    rows.append(dict(geom=geom,chi=chi,eps=eps,curvature_sq=c2,exact_pair_residual=max(errors),broken_action_t03_m02=slip[5],heat_quadratic_coefficient=dh))
            # common arbitrary family mass matrix (noncommuting shape in flavor), no mass-by-mass tuning.
            A,B,C=ops(n,E,F,base+.1*phi,w)
            fmass=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));U=fmass@fmass.conj().T
            a,b,d,_,_,_=spectra(A,B)
            mm=np.linalg.eigvalsh(U)+.1
            # direct tensor spectra identity
            paired=sum(f((a[:,None]+mm).ravel(),.1,0))-sum(f((b[:,None]+mm).ravel(),.1,0))-chi*sum(f(mm,.1,0))
            assert abs(paired)<1e-8
            # break pairing only in boson family, curvature-independent constant splitting.
            for delta in [.001,.01,.1]:
                diff=sum(f((a[:,None]+mm+delta).ravel(),.1,0))-sum(f((b[:,None]+mm).ravel(),.1,0))-chi*sum(f(mm,.1,0))
                derivative=sum(.1/np.expm1(.1*(a[:,None]+mm))).sum()
                assert diff>0
                if trial==0:split.append(dict(geom=geom,delta=delta,action=diff,linear_ratio=diff/(delta*derivative)))
    return dict(evaluations=count,tests_3family=12,weighted_curvature_controls=rows,mass_split=split)
if __name__=='__main__':
    out=test();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
