"""Direct high-pass mirror interaction: Haar blocking, atom spectral completion.
Run: OPENBLAS_NUM_THREADS=1 python chiral.py
"""
import itertools,json,numpy as np, scipy.sparse as sp
rng=np.random.default_rng(13152)
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def axis(B,K):
    # Discrete sin(p), p=(K+2 pi n)/B; plane wave e^(ip x)
    u=sp.lil_matrix((B,B),dtype=complex)
    for i in range(B):u[i,(i+1)%B]=np.exp(1j*K) if i==B-1 else 1
    u=u.tocsr()
    return (u-u.conj().T)/(2j)
def kinetic(B,K):
    I=sp.eye(B,format='csr'); res=sp.csr_matrix((2*B**3,2*B**3),dtype=complex)
    for j in range(3):
        L=[I,I,I];L[j]=axis(B,K[j]);v=sp.kron(sp.kron(L[0],L[1]),L[2])
        res+=sp.kron(v,pauli[j],format='csr')
    return res
rows=[];maxres=0;count=0
for B in (2,3,4,8,16):
    D=np.tile(np.eye(2),(B**3,1))/B**1.5
    errors=[];new=[]
    for K in list(itertools.product([0,np.pi],repeat=3))+[rng.uniform(-np.pi,np.pi,3) for _ in range(24)]:
        h=kinetic(B,K)
        HD=h@D; low=D.conj().T@HD
        goal=sum(np.sin(K[j])*pauli[j] for j in range(3))/B
        err=np.linalg.norm(low-goal);maxres=max(maxres,err);assert err<1e-12
        count+=1
        if all(abs(np.sin(K))<1e-9):
            c=HD-D@low; r=sum(np.abs(K)>1e-10)
            gram=c.conj().T@c; target=2*r/B*np.eye(2)
            err=np.linalg.norm(gram-target);assert err<1e-11
            new.append(dict(Kpi=np.array(K)/np.pi,chirality=(-1)**r,coupling_gram=gram[0,0].real))
    rows.append(dict(B=B,lowpass_velocity_supercell=1/B,velocity_original_position=1,minimal_doubler_momentum=np.pi/B,nodes=[dict(Kpi=x['Kpi'].tolist(),chirality=int(x['chirality']),coupling_gram=float(x['coupling_gram'])) for x in new]))
# Actual odd operators of the five-flavor two-spin sextic atom
q=np.array([-9,-5,-1,7,8]); assert q.sum()==sum(q**3)==0
def car(n):
    N=1<<n;s=np.arange(N);bits=(s[:,None]>>np.arange(n))&1;c=[]
    for j in range(n):
        cols=s[bits[:,j]==1]; rows=cols^(1<<j)
        signs=np.array([(-1)**int(x&((1<<j)-1)).bit_count() for x in cols])
        c.append(sp.csr_matrix((signs,(rows,cols)),shape=(N,N),dtype=complex))
    return c,bits
c,bits=car(10);Q=bits@np.repeat(q,2);parity=bits.sum(1)%2
def singlet(i,j):return c[2*i]@c[2*j+1]-c[2*i+1]@c[2*j]
def pair(i):return c[2*i+1]@c[2*i]
def hop(i,j):return sum(c[2*i+k].conj().T@c[2*j+k] for k in range(2))
O=[singlet(0,1)@pair(3),hop(3,0)@pair(4),pair(2).conj().T@singlet(0,3),pair(1).conj().T@singlet(0,2),pair(2)@singlet(1,3)]
H=sp.diags((2.*Q.astype(float)**2))+sum(o+o.conj().T for o in O)+1j*sp.diags(bits[:,8]+bits[:,9]-1)@(O[0]-O[0].conj().T)
Cph=sp.eye(1024,format='csr',dtype=complex)
for x in c:Cph=Cph@(x+x.conj().T)
assert np.linalg.norm((Cph@H@Cph.conj().T-H).data)==0
Splus=sum(c[2*f].conj().T@c[2*f+1] for f in range(5))
Sz=sp.diags(.5*(bits[:,::2].sum(1)-bits[:,1::2].sum(1)))
assert np.linalg.norm((H@Splus-Splus@H).data)==0
assert np.linalg.norm((H@Sz-Sz@H).data)==0
for j,x in enumerate(c): assert np.linalg.norm((Cph@x@Cph.conj().T+x.conj().T).data)==0
def blocks(H,Q,par):
    out=[]
    for ch in sorted(set(Q)):
      for p in [0,1]:
        ix=np.flatnonzero((Q==ch)&(par==p))
        if len(ix):
          vals,U=np.linalg.eigh(H[ix][:,ix].toarray());out.append((ix,vals,U))
    return out
def amplitudes(ops,gs,E,bs):
    xx=[];FF=[]
    for s in [1,-1]:
      vectors=np.array([(o if s==1 else o.conj().T)@gs for o in ops]).T
      for indices,energies,U in bs:
        a=U.conj().T@vectors[indices]
        if s==-1:a=a.conj()
        xx.extend(s*(energies-E));FF.extend(a)
    return np.asarray(xx),np.asarray(FF)
ab=blocks(H,Q,parity);levels=np.sort(np.concatenate([b[1] for b in ab]));E0=levels[0];delta=levels[1]-E0
ix,ev,U=min(ab,key=lambda b:b[1][0]); psi=np.zeros(1024,complex);psi[ix]=U[:,0]
assert np.linalg.norm(Q*psi)<1e-9 and abs(delta-(2*np.sqrt(2)-2))<1e-9
atom=[];maxgfres=0.;maxdress=0.
# All spin probes grouped by charge. Composite Liouvillian operator Lc=[H,c].
for f in range(5):
    ops=[c[2*f+j].conj().T for j in range(2)]
    Lops=[H@o-o@H for o in ops]
    zz,F=amplitudes(ops,psi,E0,ab); zb,LF=amplitudes(Lops,psi,E0,ab)
    assert np.linalg.norm(LF-zz[:,None]*F)<1e-9
    assert np.linalg.norm(F.conj().T@F-np.eye(2))<1e-9
    mask=np.linalg.norm(F,axis=1)>1e-12;z=zz[mask];A=F[mask];B=LF[mask]
    ef=np.linalg.eigvalsh(A.conj().T@(A/(-z[:,None])))
    M1=A.conj().T@(z[:,None]*A)
    G0=A.conj().T@(A/(-z[:,None]))
    # Full dynamically complete retarded function identity for finite complex frequency
    AB=np.c_[A,B]
    for om in [0,.1j,.5j,1j,2j,1+.33j]:
        G=A.conj().T@(A/(om-z[:,None]))
        GG=AB.conj().T@(AB/(om-z[:,None]))
        goal=np.block([[G,om*G-np.eye(2)],[om*G-np.eye(2),om**2*G-om*np.eye(2)-M1]])
        err=np.linalg.norm(GG-goal);maxgfres=max(maxgfres,err);assert err<1e-9
    # Null directions only; if none, skip. Normalize composite from null vector.
    vals,V=np.linalg.eigh(G0); null=V[:,abs(vals)<1e-9]
    E=np.c_[A,B@null];Gaug=E.conj().T@(E/(-z[:,None]))
    svals=np.linalg.svd(Gaug,compute_uv=False)
    assert null.shape[1]==2
    assert np.linalg.norm(M1)<1e-9
    assert np.linalg.norm(Gaug-np.block([[np.zeros((2,2)),-null],[-null.conj().T,np.zeros((2,2))]]))<1e-9
    assert svals[-1]>1e-12
    # Verify inverse Liouvillian ground-excitation dressing by action on gs.
    for j,o in enumerate(ops):
        vplus=np.zeros(1024,complex);vminus=np.zeros(1024,complex)
        for ixe,e,Ue in ab:
            x=e-E0;ms=x>1e-10
            vplus[ixe]=Ue[:,ms]@((Ue[:,ms].conj().T@(o@psi)[ixe])/x[ms])
            vminus[ixe]=Ue[:,ms]@((Ue[:,ms].conj().T@(o.conj().T@psi)[ixe])/x[ms])
        # X=|v+><gs|-|gs><v-|. [H,X] matches creation operator on gs and adjoint on gs.
        X=np.outer(vplus,psi.conj())-np.outer(psi,vminus.conj())
        err=max(np.linalg.norm((H@X-X@H)@psi-o@psi),np.linalg.norm((H@X-X@H).conj().T@psi-o.conj().T@psi))
        maxdress=max(maxdress,err);assert err<1e-10
        assert max(np.linalg.norm(vplus),np.linalg.norm(vminus))<1/delta+1e-10
    atom.append(dict(charge=int(q[f]),pole_min_abs=float(min(abs(z))),elementary_G0_eigenvalues=ef.tolist(),nullity=int(null.shape[1]),completed_G0_min_singular_value=float(svals[-1]),first_moment=np.real(np.diag(M1)).tolist()))
# Conservative volume-uniform bound for the strongly interacting fixed B family.
bound=[]
for B in (2,4,8):
 for R in (1e5,1e6,1e7,1e8):
    eta=.1;t=1.;cmax=t*np.sqrt(6/B)
    excitation_bound=min(B**3-1,(60*np.sqrt(2)*B**3*t/(R*delta))**2)
    tail=min(1.,(cmax/(R*delta)*(np.sqrt(2)+720*B**3*t/eta))**2)
    bound.append(dict(B=B,R=R,eta=eta,excited_atom_sum_upper=excitation_bound,minimum_lowpass_spectral_mass=max(0,1-tail)))
print(json.dumps(dict(exact_PH_SU2=True,volume_uniform_analytic_bounds=bound,block_checks=count,block_maxres=maxres,block_results=rows,atom_gap=float(delta),atom_charge_moments=[int(sum(q**i)) for i in (1,2,3,4)],atom_composite_checks=30,atom=atom,max_resolvent_completion_error=maxgfres,max_local_dressing_error=maxdress),indent=2))
