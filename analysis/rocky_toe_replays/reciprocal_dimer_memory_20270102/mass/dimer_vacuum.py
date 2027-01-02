"""Particle-hole paired dimer medium: exact Schur inertia and excitation stress.
All data dimensionless. No empirical input. Run Python 3 with NumPy/SciPy."""
from pathlib import Path
import itertools as it, json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent
rng=np.random.default_rng(20270102)
def model(A,N,t,K=1):
    n=len(N); Z=np.zeros((n,n)); T=np.diag(t*N); D=np.diag(K*N)
    B=t*(N[:,None]+N[None,:])/2*A
    H=np.block([[Z,T,Z],[T,Z,D],[Z,D,B]])
    return H,B,T,D
def stress(A,n,t,K=1):
    N=np.zeros(len(A));N[n]=1
    return model(A,N,t,K)[0]
def inertia(e,tol=1e-9):
    return [int(sum(e<-tol)),int(sum(abs(e)<=tol)),int(sum(e>tol))]
def branch(a,t,K=1):
    a=np.asarray(a); H=np.zeros(a.shape+(3,3))
    H[...,0,1]=H[...,1,0]=t
    H[...,1,2]=H[...,2,1]=K
    H[...,2,2]=t*a
    return np.linalg.eigvalsh(H)[...,1]
def native(k,h):
    R=16; a=np.zeros((R,R)); C=np.zeros((R,9))
    for s in range(R):
        C[s,(s&3).bit_count()*3+(s&12).bit_count()]=1
        for x in range(4):
            if s>>x&1:continue
            q=s|(1<<x);sgn=1
            if x>=2 and not(s&12):
                b=s&3;q=(q&~3)|((b&1)<<1)|((b&2)>>1)
                sgn=-1 if b==3 else 1
            a[q,s]+=sgn
    C/=np.linalg.norm(C,axis=0)[None,:]
    D=C.T@((h+4*np.sum((1-np.cos(k))**2))*np.eye(R)+3*a)@C
    g=np.linalg.svd(D,compute_uv=False)[::-1]
    return np.sqrt(g*g+4*np.sum(np.sin(k)**2))
def random_checks():
    checks=[]; resid=0
    for n in [2,3,4,7,9,16]:
        for sample in range(8):
            N=rng.uniform(.3,2,n); t=.15; K=.8
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(z+z.conj().T)/2
            if sample%2==0: A[-1]=A[:,-1]=0
            H,B,T,D=model(A,N,t,K)
            P=H[:n,n:];Q=H[n:,n:]
            S=-P@np.linalg.solve(Q,P.conj().T)
            residual=np.max(abs(S-(t/K)**2*B));resid=max(resid,residual)
            assert residual<1e-12
            d=inertia(eigh(B,eigvals_only=True)); q=inertia(eigh(Q,eigvals_only=True)); full=inertia(eigh(H,eigvals_only=True))
            assert q==[n,0,n] and full==[d[0]+n,d[1],d[2]+n]
            # verify exact kernel transport (one isolated address in even cases)
            if sample%2==0:
                x=np.zeros(n);x[-1]=1
                v=np.r_[x,np.zeros(n),-np.linalg.solve(D,T@x)]
                assert np.linalg.norm(H@v)<1e-12
            checks.append(dict(n=n,sample=sample,target_inertia=d,full_inertia=full))
    return dict(cases=checks,max_schur_residual=float(resid))
def fock_matrix(H,npart):
    n=len(H);states=[sum(1<<i for i in S) for S in it.combinations(range(n),npart)]
    idx={s:j for j,s in enumerate(states)};rows=[];cols=[];vals=[]
    for c,s in enumerate(states):
        for j in range(n):
            if not(s>>j&1):continue
            y=s^(1<<j)
            for i in range(n):
                if y>>i&1 or abs(H[i,j])<1e-16:continue
                sign=(-1)**(((s&((1<<j)-1)).bit_count()+(y&((1<<i)-1)).bit_count())%2)
                rows.append(idx[y|(1<<i)]);cols.append(c);vals.append(H[i,j]*sign)
    return coo_matrix((vals,(rows,cols)),shape=(len(states),)*2).tocsr(),len(states)
def local_checks():
    # actual 4 target orbitals with unequal lapse and complex signed path
    A=np.zeros((4,4),complex)
    for i,a in enumerate([1.,1j,-1.]):A[i+1,i]=a;A[i,i+1]=np.conj(a)
    N=np.array([.82,1.17,.93,1.08]); checks=[]
    for t in [.1,.05,.02,.01]:
        H,B,T,D=model(A,N,t);ev,V=eigh(H);e=ev[6];v=V[:,6]
        assert ev[5]<0<e
        # derivative of actual many-body energy of adding a fermion to filled negative sea
        hgrad=np.array([np.vdot(v,stress(A,i,t)@v).real for i in range(4)])
        vacuum=np.array([sum(np.vdot(V[:,j],stress(A,i,t)@V[:,j]).real for j in range(6)) for i in range(4)])
        eps=1e-4;fd=[]
        for i in range(4):
            x=np.eye(4)[i]*eps
            ep=eigh(model(A,N+x,t)[0],eigvals_only=True);em=eigh(model(A,N-x,t)[0],eigvals_only=True)
            # difference of two many-body total energies in each perturbed sample
            fd.append(((sum(ep[:7])-sum(ep[:6]))-(sum(em[:7])-sum(em[:6])))/(2*eps))
        res=max(abs(hgrad-fd))
        be,bv=eigh(B/t);w=bv[:,2]
        pred=np.array([np.vdot(w,(A*np.add.outer(np.eye(4)[i],np.eye(4)[i])/2)@w).real for i in range(4)])
        assert res<2e-8 and abs(hgrad@N-e)<2e-13
        # hole energy has same sign behavior on this bipartite graph
        hv=V[:,5]
        hole=-np.array([np.vdot(hv,stress(A,i,t)@hv).real for i in range(4)])
        assert np.max(abs(hole-hgrad))<2e-12
        checks.append(dict(t=t,particle_gap=float(e),actual_vacuum_energy=float(sum(ev[:6])),
                           excitation_stress=hgrad.tolist(),vacuum_stress=vacuum.tolist(),
                           fd_stress=fd,max_fd_residual=float(res),
                           leading_stress_scaled=pred.tolist(),relative_scaled_stress_error=float(np.linalg.norm(hgrad/t**3-pred)/np.linalg.norm(pred)),
                           local_uniform_lapse_identity=float(hgrad@N-e)))
    H,B,T,D=model(A,N,.1);ev=eigh(H,eigvals_only=True); fock=[]
    for n in [5,6,7]:
        F,dim=fock_matrix(H,n); e0=float(eigsh(F,k=1,which='SA',tol=1e-13,return_eigenvectors=False)[0])
        exact=float(sum(ev[:n]));assert abs(e0-exact)<3e-11
        fock.append(dict(particles=n,dimension=dim,actual_CAR_ground=e0,Slater_ground=exact))
    return dict(local_cases=checks,fock=fock)
def bands():
    g=native(np.zeros(3),1)[:3];assert np.max(abs(g-[.000744908134518,.084021315067712,.405202322096089]))<1e-11
    controls=[]
    for t in [.2,.1,.05,.02,.01]:
        f=branch(g,t); der=(t**3-t*f*f)/(1+t*t+2*t*g*f-3*f*f)
        cone=4*f*der/g
        c0=t**3/(1+t*t)
        cubic=f**3-t*g*f*f-(1+t*t)*f+t**3*g
        assert np.max(abs(cubic))<1e-12
        assert max(abs(branch(np.r_[-g,g],t)+branch(np.r_[g,-g],t)))<1e-12
        # analytic squared curvature verified in the lightest branch with scaled small k
        fd=[]
        for j in range(3):
            k=np.zeros(3);k[j]=2e-5
            fp=branch(native(k,1)[:3],t)
            fd.append((fp*fp-f*f)/(k[j]**2)/(c0*c0))
        assert np.max(abs(np.array(fd)-cone/c0**2))<2e-3
        controls.append(dict(t=t,actual_particle_hole_gaps=f.tolist(),normalized_gaps=(f/c0).tolist(),
                             c0=float(c0),velocity_squared=(cone).tolist(),scaled_velocity_squared=(cone/c0**2).tolist(),
                             finite_difference_scaled_velocity=np.array(fd).tolist()))
    # massless h=0: exact rank-six zero for target spin suppressed in this table.
    corner=[]
    for b in it.product([0,np.pi],repeat=3):
        gg=native(np.array(b),0);ff=branch(gg,.1)
        corner.append(dict(momentum_pi=[int(x>0)for x in b],zero_singular_branches=int(sum(abs(ff)<1e-10)),
                           smallest_gap=float(ff[0])))
    assert corner[0]['zero_singular_branches']==3 and all(r['zero_singular_branches']==0 for r in corner[1:])
    # all 33 generic momenta: monotonic spectral map and odd branch
    max_poly=0
    for k in [np.zeros(3),*rng.uniform(-np.pi,np.pi,(32,3))]:
        a=native(k,1);f=branch(a,.05);r=f**3-.05*a*f*f-(1+.05**2)*f+.05**3*a
        max_poly=max(max_poly,float(max(abs(r))))
        assert abs(np.min(f))>0 and np.all(np.diff(f)>=-1e-13) and max_poly<1e-12
    return dict(native_unscaled_masses=g.tolist(),controls=controls,massless_corners=corner,momentum_cases=33,max_polynomial_residual=max_poly)
def run():
    return dict(random_schur_inertia=random_checks(),reciprocal_lapse=local_checks(),native_bands=bands(),
                scope="Free quadratic finite CAR construction with supplied strong dimers, signed target graph, same lapse for local exchanges, and filling. Actual excitation gravity cancels common vacuum contribution relative to filled reference. Absolute vacuum stress, dynamical gauge fields, microscopic gravity and measured masses not derived.")
if __name__=='__main__':
    out=run()
    (HERE/'dimer_vacuum.json').write_text(json.dumps(out,indent=2)+'\n')
    l=out['reciprocal_lapse']['local_cases'];print('Schur cases',len(out['random_schur_inertia']['cases']), 'stress errors', [x['relative_scaled_stress_error'] for x in l])
    print('Fock sectors',out['reciprocal_lapse']['fock'])
    for r in out['native_bands']['controls']: print('native',r['t'],r['actual_particle_hole_gaps'],r['scaled_velocity_squared'])
