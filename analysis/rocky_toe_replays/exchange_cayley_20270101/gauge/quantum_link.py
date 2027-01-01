"""Full two-cell physical-U(1) Cayley gauge sector with actual electric field.
A static opposite charge at right defines the neutral total charge sector. No rotor cutoff:
Gauss law fixes the integer field for each many-body occupation state.
"""
from pathlib import Path
import json,itertools as it
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,eye,diags
from scipy.sparse.linalg import eigsh,LinearOperator,expm_multiply
from cayley_u1 import matrices,D

def states_fixed(n,k):
    return sorted(sum(1<<i for i in ids) for ids in it.combinations(range(n),k))

def hop(state,i,j,n=16):
    # c_i^dagger c_j in JW basis with mode 0 most significant.
    bi=1<<(n-1-i);bj=1<<(n-1-j)
    if not (state&bj) or state&bi:return None
    a=(-1)**((state>>(n-j)).bit_count());u=state^bj
    a*=(-1)**((u>>(n-i)).bit_count())
    return u|bi,a

def local_ground(T,num,Q16,C2):
    ids=np.flatnonzero(num==3);e,V=np.linalg.eigh(T[np.ix_(ids,ids)])
    assert abs(e[0]+24)<1e-9 and e[1]>e[0]+1
    v0=np.zeros(D,complex);v0[ids]=V[:,0]
    assert np.linalg.norm(Q16@v0)<1e-10
    v1=C2.conj().T@v0/np.sqrt(32)
    assert abs(np.linalg.norm(v1)-1)<1e-10
    assert np.linalg.norm(Q16@v1-16*v1)<1e-10
    assert np.linalg.norm(T@v1+24*v1)<1e-10
    return v0,v1

def build():
    _,T,num,Q16,C2=matrices()
    assert np.max(abs(T.imag))==0 and np.max(abs(Q16.imag))==0
    T=T.real.astype(int);Q8=(Q16.real/2).astype(int);assert np.array_equal(2*Q8,Q16)
    states=states_fixed(16,7);index={s:i for i,s in enumerate(states)};n=len(states)
    assert n==11440
    lr=[];lc=[];ld=[];hr=[];hc=[];hd=[];qr=[];qc=[];qd=[]
    fields=np.array([(s>>8).bit_count()-3 for s in states],int)
    for col,s in enumerate(states):
        L,R=s>>8,s&255;E=int(fields[col])
        # Boundary fields 0 and 1, background 3 at both sites; alternatively
        # external right boundary absorbs the compensating opposite charge.
        assert E==L.bit_count()-3 and 1-E==R.bit_count()-3
        for m,I0 in enumerate((L,R)):
            for i in np.flatnonzero(T[:,I0]):
                z=(int(i)<<8)|R if m==0 else (L<<8)|int(i);row=index[z]
                assert fields[row]==E
                lr.append(row);lc.append(col);ld.append(T[i,I0])
            for i in np.flatnonzero(Q8[:,I0]):
                z=(int(i)<<8)|R if m==0 else (L<<8)|int(i);row=index[z]
                qr.append(row);qc.append(col);qd.append(Q8[i,I0])
        for i in range(8):
            for a,b,de in ((i,8+i,1),(8+i,i,-1)):
                z=hop(s,a,b)
                if z is None:continue
                target,sign=z;row=index[target]
                assert fields[row]==E+de
                # raising/lowering electric link is exact in every retained hop
                hr.append(row);hc.append(col);hd.append(sign)
    make=lambda r,c,d:coo_matrix((d,(r,c)),shape=(n,n)).tocsr()
    Hloc=make(lr,lc,ld)+48*eye(n,format='csr',dtype=int);Hhop=make(hr,hc,hd);Q=make(qr,qc,qd)
    for M in Hloc,Hhop,Q:
        A=M-M.T;A.eliminate_zeros();assert A.nnz==0
    # Q is eight times total uniform occupancy. Exact commutator with each term.
    for M in Hloc,Hhop,diags(fields**2,format='csr',dtype=int):
        A=M@Q-Q@M;A.eliminate_zeros();assert A.nnz==0
    # Target single uniform charge (eigenvalue Q=8): projector P1=Q(16-Q)/64.
    v0,v1=local_ground(T,num,Q16,C2)
    low=np.array([[v1[s>>8]*v0[s&255],v0[s>>8]*v1[s&255]] for s in states])
    assert np.linalg.norm(low.conj().T@low-np.eye(2))<1e-12
    assert np.linalg.norm(Hloc@low)<1e-11 and np.linalg.norm(Q@low-8*low)<1e-11
    V=Hhop@low;P=low.conj().T@V;R=V-low@P
    assert np.linalg.norm(R.conj().T@R-(24/7)*np.eye(2))<1e-11
    assert np.linalg.norm(P@P-np.eye(2))<1e-11
    assert np.linalg.norm(Hloc@R-28*R)<1e-10
    # All virtual transverse hops lie in one excitation shell, at +28.
    # The field shifts up or down by one, with norm squared 12/7 in each.
    for a,e in ((0,1),(1,0)):
        for b in (-1,1):
            assert abs(np.linalg.norm(R[fields==e+b,a])**2-12/7)<1e-11
        assert np.linalg.norm(R[(fields!=e-1)&(fields!=e+1),a])<1e-12
    # All unperturbed onsite excited energies in this total-uniform-charge sector
    # are >=12; adding positive electric energy can only strengthen that bound.
    assert np.linalg.norm(low.conj().T@(fields[:,None]**2*low)-np.diag([1,0]))<1e-12
    return states,Hloc,Hhop,Q,fields,low,P,len(hd),len(lc)

def data():
    states,Hloc,Hhop,Q,fields,V,P,nh,nl=build();n=len(states)
    def proj(x):return Q@(16*x-Q@x)/64
    rng=np.random.default_rng(7301);rows=[]
    for kappa,t in it.product((0.,.25,1.,3.),(.05,.2,.5,1.)):
        H=Hloc.astype(float)-t*Hhop+diags(kappa*fields**2,format='csr')
        # Positive artificial sector shift merely selects N_uniform=1 for eigensolver;
        # it is identically zero on every computed eigenvector.
        A=LinearOperator((n,n),matvec=lambda x:H@x+80*(x-proj(x)),dtype=float)
        x0=proj(rng.normal(size=n));x0/=np.linalg.norm(x0)
        ev,U=eigsh(A,k=2,which='SA',v0=x0,tol=2e-10,maxiter=2000)
        j=np.argsort(ev);ev=ev[j];U=U[:,j]
        max_sector=max(np.linalg.norm(u-proj(u))for u in U.T)
        assert max_sector<1e-7
        v=U[:,0];overlap=float(np.linalg.norm(V.conj().T@v)**2)
        comp=V.conj().T@(H@V);E2=float(np.linalg.eigvalsh(comp)[0])
        # Schur complement bound for full ground in target sector.
        delta=12-8*t;cross2=(24/7)*t*t
        assert delta>0 and E2<=1e-11
        bound=cross2/delta
        assert E2-bound-1e-8<=ev[0]<=E2+1e-8
        qprob=cross2/(delta*delta+cross2)
        assert overlap>=1-qprob-1e-8
        # Dynamic electric is measured directly; uniform carrier occupation on
        # the left computed from Q8 component by low overlap plus exact local Q matrix below.
        e2=float(np.dot(v*v,fields**2));meanE=float(np.dot(v*v,fields))
        rows.append(dict(kappa=kappa,hopping=t,full_ground=float(ev[0]),full_gap=float(ev[1]-ev[0]),
                         projected_ground=E2,projection_overlap=overlap,
                         schur_energy_error_upper=bound,excited_probability_upper=qprob,
                         mean_electric=meanE,mean_electric_squared=e2,sector_residual=max_sector))
    return dict(physical_states=n,hop_nonzero_entries=nh,onsite_entries=nl,
                exact_gauss_checks=nh,uniform_number_commutators_exact=3,
                ground_pair_product_compression='two-state charged hop −t, electric costs kappa and 0',
                exact_leakage_norm_squared_per_hopping_squared='24/7',
                exact_virtual_excitation_shell=28,exact_two_direction_weights='12/7 each',
                second_order_virtual_field_energy=[dict(kappa=k,
                  left=-12/7*(1/(28-k)+1/(28+3*k)),right=-24/(7*(28+k)),
                  electric_step_shift=-12/7*(8*k*k/((28+k)*((28+k)**2-4*k*k)))) for k in (0.,.25,1.,3.)],results=rows)

if __name__=='__main__':
    out=data();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('states',out['physical_states'],'hop entries',out['hop_nonzero_entries'])
    for r in out['results']:print(r)
