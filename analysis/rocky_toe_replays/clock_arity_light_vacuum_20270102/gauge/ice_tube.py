"""Finite-spin 3D cross-section tube: exact physical configurations and transverse spectra."""
from pathlib import Path
import itertools as it,json,math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

edges=[(0,2),(0,1),(1,3),(2,3)]
D=np.zeros((4,4),int)
for k,(u,v)in enumerate(edges):D[u,k]=1;D[v,k]=-1
def bits(s):return np.array([(s>>i)&1 for i in range(4)])
ref=D@bits(6)
def configs(L,periodic=True,charges=None,boundary=(6,6)):
    # charge layer dictionaries optional; pure periodic fixed axial flux two
    if charges is None:charges=[np.zeros(4,int)for _ in range(L)]
    trans=[]
    for z in range(L):
        t={}
        for a,b in it.product(range(16),repeat=2):
            if periodic and (a.bit_count()!=2 or b.bit_count()!=2):continue
            tgt=ref+charges[z]+bits(a)-bits(b)
            hh=[h for h in range(16)if np.array_equal(D@bits(h),tgt)]
            if hh:t.setdefault(a,[]).extend((h,b)for h in hh)
        trans.append(t)
    ans=[]
    def rec(z,first,a,mask):
        if z==L:
            if a==(first if periodic else boundary[1]):ans.append(mask)
            return
        for h,b in trans[z].get(a,[]):
            rec(z+1,first,b,mask|((h|(b<<4))<<(8*z)))
    for a in (range(16)if periodic else (boundary[0],)):rec(0,a,a,0)
    assert len(ans)==len(set(ans))
    return sorted(ans)

def faces(L,periodic=True):
    ans=[]
    for z in range(L):
        r=8*z;ans.append(tuple(r+k for k in (0,3,2,1)))
        if z+1==L and not periodic:continue
        nxt=8*((z+1)%L)
        for e,(u,v) in enumerate(edges):ans.append((r+e,r+4+v,nxt+e,r+4+u))
    return ans

def ring(states,L,periodic=True):
    idx={s:i for i,s in enumerate(states)}
    rows=[];cols=[]
    for j,s in enumerate(states):
        for f in faces(L,periodic):
            b=tuple(s>>k&1 for k in f)
            if b in ((0,0,1,1),(1,1,0,0)):
                rows.append(idx[s^sum(1<<k for k in f)]);cols.append(j)
    H=coo_matrix((-np.ones(len(rows)),(rows,cols)),shape=(len(states),len(states))).tocsr()
    assert not(H-H.T).nnz
    return H

def momentum_basis(ty,k,L):
    n=len(ty);ix=np.full(n,-1,int);coeff=np.zeros(n,complex);seen=np.zeros(n,bool);m=0
    for s in range(n):
        if seen[s]:continue
        o=[];u=s
        while not seen[u]:seen[u]=True;o.append(u);u=ty[u]
        ell=len(o)
        if (k*ell)%L:continue
        for i,j in enumerate(o):ix[j]=m;coeff[j]=np.exp(2j*np.pi*k*i/L)/np.sqrt(ell)
        m+=1
    good=np.where(ix>=0)[0]
    return coo_matrix((coeff[good],(good,ix[good])),shape=(n,m)).tocsr()

def probe(states,L,d,k=1):
    # transverse E_x or E_y across open cross section, phase on axial layers
    ids=(0,2)if d==0 else (1,3)
    return np.array([sum(np.exp(2j*np.pi*k*z/L)*sum((s>>(8*z+i)&1)-.5 for i in ids)for z in range(L))/np.sqrt(2*L)for s in states])

def measure(H,b,maxiter):
    # Probe-seeded, fully reorthogonalized Lanczos. A degenerate eigenspace
    # enters through its projection of this probe, not an arbitrary subset
    # of a truncated degenerate ARPACK block.
    from scipy.linalg import eigh_tridiagonal
    norm=np.linalg.norm(b);v=b/norm
    Q=np.zeros((len(b),maxiter),complex);alpha=[];beta=[]
    old=np.zeros_like(v);bn=0.
    for j in range(maxiter):
        Q[:,j]=v
        w=H@v-bn*old
        a=float(np.vdot(v,w).real);w-=a*v
        for _ in range(2):w-=Q[:,:j+1]@(Q[:,:j+1].conj().T@w)
        alpha.append(a);bn=float(np.linalg.norm(w))
        if bn<1e-11 or j==maxiter-1:break
        beta.append(bn);old=v;v=w/bn
    ev,U=eigh_tridiagonal(alpha,beta)
    return ev,abs(U[0])**2

def poles(ev,weights,e):
    groups=[]
    for E,w in zip(ev-e,weights):
        if groups and abs(groups[-1][0]-E)<1e-7:groups[-1][1]+=float(w)
        else:groups.append([float(E),float(w)])
    return [x for x in groups if x[1]>1e-6]
def run(L):
    states=configs(L);H=ring(states,L);idx={s:j for j,s in enumerate(states)};N=len(states)
    ty=np.array([idx[((s<<8)&((1<<(8*L))-1))|(s>>(8*(L-1)))]for s in states])
    assert not(H[ty,:][:,ty]-H).nnz
    P0=momentum_basis(ty,0,L);H0=P0.conj().T@H@P0
    e,g=eigsh(H0,k=1,which='SA',tol=1e-12,v0=np.ones(H0.shape[0],complex));g=P0@g[:,0];e=e[0]
    assert np.linalg.norm(H@g-e*g)<1e-8
    P=momentum_basis(ty,1,L);Hq=P.conj().T@H@P
    if Hq.shape[0]<=500:ev,U=np.linalg.eigh(Hq.toarray())
    spectra=[]
    for d in (0,1):
        q=probe(states,L,d);b=q*g;bp=P.conj().T@b
        assert np.linalg.norm(P@bp-b)<1e-8
        var=float(np.vdot(b,b).real);fs=float(np.vdot(b,H@b-e*b).real)
        if Hq.shape[0]<=500:
            weights=abs(U.conj().T@bp)**2/var;nonzero=poles(ev,weights,e)[:3];conv=0.
        else:
            ev1,w1=measure(Hq,bp,72);ev2,w2=measure(Hq,bp,108)
            p1=poles(ev1,w1,e)[:3];nonzero=poles(ev2,w2,e)[:3]
            assert len(nonzero)==len(p1)==3
            conv=float(np.max(abs(np.array(nonzero)-np.array(p1))))
            assert conv<2e-5,(L,d,conv,p1,nonzero)
            weights=w2
        assert abs(weights.sum()-1)<1e-9
        spectra.append(dict(polarization=d,variance=var,f_sum_over_lambda=fs,mean_frequency_over_lambda=fs/var,
            reported_fraction=float(sum(x[1]for x in nonzero)),first_visible_pole=nonzero[0],visible_poles=nonzero,first_three_convergence=conv))
    assert abs(spectra[0]['first_visible_pole'][1]-spectra[1]['first_visible_pole'][1])<1e-6
    return dict(length=L,states=N,ring_entries=H.nnz,ground_over_lambda=float(e),momentum_dimension=Hq.shape[0],momentum=2*np.pi/L,spectra=spectra)

if __name__=='__main__':
    r=dict(scope='Exact pure spin-half ring on 2x2 open transverse tube periodic axial. Finite transverse spectral function, not 3D thermodynamic photon.',controls=[run(L)for L in (3,4,5,6)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS spin-half tube spectra',[(x['length'],x['states'],[s['first_visible_pole']for s in x['spectra']])for x in r['controls']])
