"""Causal nonlinear entrainment and finite-density, gauge-covariant local locking."""
import itertools,json,math
import numpy as np
from scipy.linalg import block_diag
g=np.diag([-1.,1.,1.,1.])
def dot(a,b):return float(a@g@b)
def entrainment():
    # Principal quadratic form M(k): sum of positive field-space outer products.
    # In frame rest(p+q), p and q have opposite spatial gradients.
    rng=np.random.default_rng(91); mins=[float('inf')]*3; max_v=0.; residual=0.
    ncases=0; root_cases=0; max_speed=0.
    weights=[.2,.3,.4]
    coeff=np.array([[1.,0.],[0.,1.]]+[[1.,j] for j in range(1,4)])
    # Catalecticant of degree-four collinear restriction.
    moment=np.array([[sum(weights[j-1]*j**(r+s) for j in range(1,4))
                      for s in range(3)] for r in range(3)])
    # Integral weights 2,3,4 determinant = 96 (Vandermonde squared *24)
    determinant=math.prod((2,3,4))*math.prod((j-i)**2 for i,j in [(1,2),(1,3),(2,3)])
    assert determinant==96 and np.linalg.det(moment)>0
    for _ in range(160):
        # unequal masses and momentum arbitrary; in p+q rest.
        m1,m2,k=np.exp(rng.uniform(-3,3,3))
        p=np.array([math.hypot(m1,k),k,0,0]);q=np.array([math.hypot(m2,k),-k,0,0])
        combined=[p,q]+[p+j*q for j in range(1,4)]
        X=[-dot(r,r)/2 for r in combined]
        fps=[1,1]+[2*w*x for w,x in zip(weights,X[2:])]
        fpps=[0,0]+[2*w for w in weights]
        # convention k_cov=(-omega, spatial vector), M=Fp*(-k^2)+Fpp*(r.k)^2
        def prin(omega,ksp):
            tc=np.array([-omega,*ksp]); k2=dot(tc,tc)
            return sum(((-fp*k2+fpp*(r@tc)**2)*np.outer(c,c)
                        for c,r,fp,fpp in zip(coeff,combined,fps,fpps)),np.zeros((2,2)))
        # longitudinal and arbitrary directions
        for _ in range(5):
            ksp=rng.normal(size=3);ksp/=np.linalg.norm(ksp)
            A=prin(1.,[0,0,0]); S=-prin(0.,ksp)
            B=(prin(1.,ksp)-A+S)/2
            for e in (A,S,prin(1.1,ksp)):
                assert np.linalg.eigvalsh(e)[0]>0
            for i,e in enumerate((A,S,prin(1.1,ksp))):mins[i]=min(mins[i],float(np.linalg.eigvalsh(e)[0]))
            # quadratic eigensystem A w²+2Bw-S=0
            mat=np.block([[np.zeros((2,2)),np.eye(2)],[np.linalg.solve(A,S),-2*np.linalg.solve(A,B)]])
            roots=np.linalg.eigvals(mat)
            assert np.max(abs(roots.imag))<1e-9 and np.max(abs(roots.real))<=1+1e-9
            max_speed=max(max_speed,float(np.max(abs(roots.real))))
            residual=max(residual,max(abs(np.linalg.det(prin(w.real,ksp)))/np.linalg.norm(A)**2 for w in roots))
            root_cases+=1
        for j,r in enumerate(combined[2:],1):
            speed=np.linalg.norm(r[1:])/r[0];assert speed<=(j-1)/(j+1)+1e-12
            max_v=max(max_v,speed)
        # Verify each current future timelike. Positive linear combination analytically.
        for i in range(2):
            cur=sum((c[i]*fp*r for c,r,fp in zip(coeff,combined,fps)),np.zeros(4))
            assert cur[0]>0 and dot(cur,cur)<0
        ncases+=1
    return dict(backgrounds=ncases,principal_direction_tests=root_cases,four_real_subluminal_roots_each=True,max_abs_phase_speed=max_speed,max_combination_speed=max_v,min_eigenvalues_temporal_spatial_timelike=mins,scaled_root_residual=residual,quartic_catalecticant_integer_det=determinant)
def local_lock():
    L=4; Lam=4.;delta=-.5; hopping=.35; Ecost=.2
    # All fixed N=L neutral matter occupations and electric configurations.
    basis=[]
    for n in itertools.product(range(3),repeat=L):
        if sum(n)!=L:continue
        for e in itertools.product(range(3),repeat=L):
            if all((e[x]-e[(x-1)%L]-(n[x]-1))%3==0 for x in range(L)):basis.append((n,e))
    inds={s:i for i,s in enumerate(basis)}; D=len(basis); R=2**L
    H=np.zeros((D,D));hopchecks=0
    for i,(n,e) in enumerate(basis):
        H[i,i]=Ecost*sum(min(z,3-z)**2 for z in e)
        for x in range(L):
            y=(x+1)%L
            for a,b,sgn in [(x,y,-1),(y,x,1)]:
                if n[a]==0 or n[b]==2:continue
                nn=list(n);ee=list(e);nn[a]-=1;nn[b]+=1;ee[x]=(ee[x]+sgn)%3
                dest=(tuple(nn),tuple(ee));assert dest in inds
                H[inds[dest],i]+=-hopping*math.sqrt(n[a]*(n[b]+1));hopchecks+=1
    assert np.max(abs(H-H.T))<1e-12
    eig=[]; rotations=[]; localHs=[]
    for n in range(3):
        a=n/(n+1);u=np.array([math.sqrt(1-a),math.sqrt(a)])
        h=Lam*(np.eye(2)-np.outer(u,u))+delta*np.diag([0,1])
        es,vs=np.linalg.eigh(h);eig.append(es);rotations.append(vs);localHs.append(h)
    resource_configs=list(itertools.product(range(2),repeat=L));Wblocks=[]
    diag=np.empty((D,R))
    for i,(n,e) in enumerate(basis):
        w=rotations[n[0]]
        for x in range(1,L):w=np.kron(w,rotations[n[x]])
        Wblocks.append(w)
        for j,r in enumerate(resource_configs):diag[i,j]=sum(eig[n[x]][r[x]] for x in range(L))
    W=block_diag(*Wblocks)
    Hd=np.kron(H,np.eye(R))+np.diag(diag.ravel())
    HP=W@Hd@W.T
    # Physical local onsite lock plus dressed hopping (energy term unchanged).
    native=np.zeros_like(HP)
    for i,(n,e) in enumerate(basis):
        hh=np.zeros((R,R))
        for x in range(L):
            op=np.array([[1.]])
            for y in range(L):op=np.kron(op,localHs[n[y]] if y==x else np.eye(2))
            hh+=op
        native[i*R:(i+1)*R,i*R:(i+1)*R]=hh
    reference=native+W@np.kron(H,np.eye(R))@W.T
    assert np.max(abs(HP-reference))<1e-12
    spectra=[float(np.linalg.eigvalsh(H+np.diag(diag[:,j]))[0]) for j in range(R)]
    gap_lower=min(float(es[1]-es[0]) for es in eig)
    observed=min(spectra[1:])-spectra[0]
    assert observed>=gap_lower-1e-11
    # Off-diagonal link blocks factor as identity on all untouched local resource registers.
    support_checks=0
    for i in range(D):
      for j in range(D):
       if i==j or H[i,j]==0:continue
       ni,_=basis[i];nj,_=basis[j]
       op=np.array([[1.]])
       for x in range(L):
          z=np.eye(2) if ni[x]==nj[x] else rotations[ni[x]]@rotations[nj[x]].T
          op=np.kron(op,z)
       assert np.max(abs(HP[i*R:(i+1)*R,j*R:(j+1)*R]-H[i,j]*op))<1e-12
       support_checks+=1
    return dict(sites=L,matter_gauge_states=D,resource_sectors=R,total_states=D*R,gauss_hops=hopchecks,local_support_checks=support_checks,resource_gap_lower=gap_lower,observed_resource_sector_gap=observed,ground_energy=spectra[0],physical_intertwiner_residual=float(np.max(abs(HP-reference))),lambda_lock=Lam,delta=delta)
if __name__=='__main__':print(json.dumps(dict(entrainment=entrainment(),local_lock=local_lock()),indent=2,sort_keys=True))
