"""Actual interacting SU4 quartet on the end of an SSH chain; NOT a 3+1D Weyl slab."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from itertools import combinations,product,combinations_with_replacement
import json

def make(L,diff,r,g):
    occ=[[sum(1<<i for i in a) for a in combinations(range(L),k)] for k in range(L+1)]
    bs=[]
    for n in range(L+1):
        ns=[n+x for x in diff]
        if min(ns)<0 or max(ns)>L:continue
        bs.extend(sum(v<<(L*f) for f,v in enumerate(a)) for a in product(*(occ[k] for k in ns)))
    ix={m:i for i,m in enumerate(bs)}
    rr=[];cc=[];vv=[]
    mask=sum(1<<(L*f+L-1) for f in range(4))
    for j,m in enumerate(bs):
        for f in range(4):
            for i in range(L-1):
                a=1<<(L*f+i);b=a<<1
                if bool(m&a)!=bool(m&b):
                    rr.append(ix[m^a^b]);cc.append(j);vv.append(r if i%2==0 else 1.)
        if m&mask in (0,mask):
            y=m;sg=1
            inds=[L*f+L-1 for f in range(4)]
            for i in (inds if m&mask else inds[::-1]):
                sg*=(-1)**((y&((1<<i)-1)).bit_count());y^=1<<i
            rr.append(ix[y]);cc.append(j);vv.append(-g*sg)
    H=coo_matrix((vv,(rr,cc)),shape=(len(bs),len(bs))).tocsr()
    assert (H-H.T).nnz==0
    return H,bs,ix

def low(H,k):
    if H.shape[0]<=k+1:
        e,v=np.linalg.eigh(H.toarray());return e[:k],v[:,:k]
    e,v=eigsh(H,k=k,which='SA',tol=1e-11,v0=np.random.default_rng(17).normal(size=H.shape[0]))
    i=np.argsort(e);return e[i],v[:,i]

def exact_two_cell():
    from fractions import Fraction as F
    # All 256 states, site-major order. Right quartet ground (0+15)/sqrt2.
    U=np.zeros((256,16),dtype=np.int64);A=np.zeros_like(U)
    for x in range(16):U[x,x]=U[x+240,x]=1;A[x,x]=1;A[x+240,x]=-1
    I=np.eye(256,dtype=np.int64);R4=4*I-2*U@U.T-A@A.T
    T=np.zeros_like(I)
    for m in range(256):
        for i in range(4):
            if ((m>>i)^(m>>(i+4)))&1:
                T[m^(1<<i)^(1<<(i+4)),m]=(-1)**((m&((1<<(i+4))-(1<<(i+1)))).bit_count())
    E2n=-U.T@T@R4@T@U;assert np.array_equal(E2n,-16*np.eye(16,dtype=int))
    # E2=-2. Fourth order numerator over 128, R=R4/4, P=U/sqrt2.
    E4n=-U.T@T@R4@T@R4@T@R4@T@U+16*(U.T@T@R4@R4@T@U)
    assert np.array_equal(E4n,E4n.T)
    diag=[str(F(int(E4n[i,i]),128)) for i in range(16)]
    off=[(i,j,str(F(int(E4n[i,j]),128))) for i in range(16) for j in range(i) if E4n[i,j]]
    vals=np.linalg.eigvalsh(E4n/128)
    return dict(second_order=-2,fourth_order_diagonal=diag,fourth_order_offdiagonal=off,
        fourth_order_eigenvalues=vals.tolist(),gap_coefficient=float(vals[1]-vals[0]),
        single_particle_gap_coefficient=float(E4n[1,1]/128-vals[0]))
def wilson_pole_control():
    # Quadratic surrogate ONLY: reproduce exact atomic self energy E²/z.
    # Coating more terminal layers cannot remove the mirror in this model.
    from scipy.linalg import eigh
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    G=[np.kron(X,a) for a in (X,Y,Z)]+[np.kron(Z,I),np.kron(Y,I)]
    T=(-G[3]-1j*G[4])/2;m=.4;rows=[]
    for L,coat,E in product((16,24,32),(1,2,4),(13,29)):
        n=4*(L+coat);H=np.zeros((n,n),complex);V=[np.zeros_like(H) for _ in range(3)]
        for i in range(L):
            s=slice(4*i,4*i+4);H[s,s]=m*G[3]
            for a in range(3):V[a][s,s]=G[a]
            if i+1<L:
                t=slice(4*i+4,4*i+8);H[s,t]=T;H[t,s]=T.conj().T
        pos=list(range(L))+list(range(L-coat,L))
        for j,i in enumerate(range(L-coat,L)):
            s=slice(4*i,4*i+4);t=slice(4*(L+j),4*(L+j)+4);H[s,t]=H[t,s]=E*np.eye(4)
        ev,U=eigh(H);ix=np.argsort(abs(ev))[:4];P=U[:,ix]
        loc,W=eigh(P.conj().T@np.diag(np.repeat(pos,4))@P);U=P@W
        vel=[];chir=[];peaks=[];aux=[];covered=[]
        for j in (0,2):
            Q=U[:,j:j+2];Vs=[Q.conj().T@v@Q for v in V]
            vel.append(float(np.sqrt(np.trace(Vs[0]@Vs[0]).real/2)))
            chir.append(float(np.trace(Vs[0]@Vs[1]@Vs[2]).imag/2))
            w=np.sum(abs(Q)**2,axis=1).reshape(-1,4).sum(1)/2
            peaks.append(int(np.argmax(w[:L])));aux.append(float(w[L:].sum()));covered.append(float(w[L-coat:L].sum()))
        pred=E*E/(E*E+1-m*m)
        assert peaks==[0,L-coat-1] and chir[0]*chir[1]<0
        assert abs(vel[1]-pred)<1e-5 and covered[1]<1e-8
        rows.append(dict(L=L,coated_layers=coat,atomic_pole=E,nearzero_max=float(max(abs(ev[ix]))),
            physical_peaks=peaks,velocities=vel,chirality=chir,auxiliary_weights=aux,coated_physical_weights=covered,mirror_velocity_exact_limit=pred))
    return rows
def run():
    rows=[]
    for L in (2,4):
        for r in (.1,.25):
            for g in (0.,.5,2.,8.):
                H,b,_=make(L,(0,0,0,0),r,g);e,u=low(H,2);E=e[0]
                # SU4 permutations permit sorted occupation differences; include all inequivalent sectors.
                other=[]
                for c in combinations_with_replacement(range(L+1),3):
                    if not any(c):continue
                    A,_,_=make(L,(0,)+c,r,g)
                    other.append((float(low(A,1)[0][0]),c))
                gap=min(e[1],min(x[0] for x in other))-E
                assert gap>-1e-9
                H1,_,ix=make(L,(1,0,0,0),r,g);a,V=low(H1, min(16,H1.shape[0]))
                weights=[]
                for site in range(L):
                    p=np.zeros(H1.shape[0])
                    for j,m in enumerate(b):
                        if not m>>site&1:p[ix[m|(1<<site)]]=u[j,0]*(-1)**((m&((1<<site)-1)).bit_count())
                    assert abs(p@p-.5)<1e-3,(L,r,g,site,p@p,e,gap)
                    w=(V.T@p)**2
                    weights.append(dict(site=site,lowest_pole_weight=float(w[abs(a-a[0])<1e-8].sum()),
                        weight_below_point2=float(w[a-E<.2].sum()),lowest_16_weight=float(w.sum())))
                rows.append(dict(L=L,weak_bond=r,quartet=g,ground=float(E),global_gap=float(gap),single_particle_gap=float(a[0]-E),weights=weights,
                    ground_sector_dim=len(b),probe_sector_dim=H1.shape[0]))
    return dict(rows=rows,exact_two_cell=exact_two_cell(),wilson_pole_control=wilson_pole_control(),scope='four-flavor SSH finite chain, exact interacting quartet term at right end, full sector audit; no 3+1D chirality or thermodynamic proof')
if __name__=='__main__':print(json.dumps(run(),indent=2))
