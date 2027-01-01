"""Exact one-uniform-charge compact U(1) sector of Cayley cells with rank-one link.
Path: static compensator creates linear electric string (uniform all-time bound).
Cycle: dynamical harmonic field plus a magnetic flux loop unfolds to one integer line.
No transverse hopping in these controls; arbitrary interacting transverse environment is frozen
in a fixed-Q_perp eigenstate, so the rank-one model is an exact invariant sector.
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply

def path_test():
    rows=[];times=np.array([0.,1.,2.,4.,8.,16.]);thop=1.
    for L in (32,64,128,256):
      for kappa in (.125,.5,1.,3.):
        ds=np.arange(L);V=kappa*ds;ev,U=eigh_tridiagonal(V,-thop*np.ones(L-1))
        psi=U@((U[0,:,None])*np.exp(-1j*ev[:,None]*times[None,:]))
        p=abs(psi)**2;means=ds@p;norms=p.sum(0)
        energy=(V@p)-2*thop*np.real(np.sum(psi[:-1].conj()*psi[1:],axis=0))
        assert max(abs(norms-1))<1e-10 and max(abs(energy))<1e-9
        bound=2*thop/kappa
        assert means.max()<=bound+1e-8
        assert ds@(U[:,0]**2)<=bound+1e-8
        rows.append(dict(L=L,kappa=kappa,ground=float(ev[0]),ground_mean_distance=float(ds@(U[:,0]**2)),
                        max_mean_distance_snapshots=float(max(means)),all_time_mean_upper=bound,mean_distances=means.tolist()))
    return rows

def fields(L,x,k):return np.array([k-int(j<x) for j in range(L)],int)
def enc(L,x,k):return x-L*k
def dec(L,y):
    x=y%L;k=(x-y)//L;return x,k

def cycle(L,cut,kappa,t,m):
    # Native Gauss basis and exact integer-line transfer matrix.
    st=sorted([(x,k)for x in range(L)for k in range(-cut,cut+1)],key=lambda z:enc(L,*z))
    ids={v:i for i,v in enumerate(st)};n=len(st);yy=np.array([enc(L,*z)for z in st])
    maps=[];allchecks=0
    data={'matter':([],[]),'magnetic':([],[])}
    for i,(x,k) in enumerate(st):
        assert dec(L,yy[i])==(x,k)
        E=fields(L,x,k)
        q=np.eye(L,dtype=int)[x]-np.eye(L,dtype=int)[0]
        assert np.array_equal(E-np.roll(E,1),q)
        # Matter forward decreases E on its traversed bond, magnetic term shifts all E.
        for sign in (-1,1):
            if sign==1:
                nxt=((x+1)%L,k-int(x==L-1));d=j=x;de=-1
            else:
                nxt=((x-1)%L,k+int(x==0));d=j=(x-1)%L;de=1
            assert enc(L,*nxt)==yy[i]+sign
            assert np.array_equal(fields(L,*nxt)-E,de*np.eye(L,dtype=int)[d]);allchecks+=1
            if nxt in ids:
                data['matter'][0].append(ids[nxt]);data['matter'][1].append(i)
            nxtmag=(x,k+sign)
            assert enc(L,*nxtmag)==yy[i]-sign*L
            assert np.array_equal(fields(L,*nxtmag)-E,sign*np.ones(L,dtype=int));allchecks+=1
            if nxtmag in ids:
                data['magnetic'][0].append(ids[nxtmag]);data['magnetic'][1].append(i)
    mats={a:coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)).tocsr()for a,(i,j) in data.items()}
    V=np.array([kappa*(fields(L,*z)@fields(L,*z)) for z in st]);Ue=diags(V,format='csr')
    H=Ue-t*mats['matter']-m*mats['magnetic']
    # Exact unfolded equivalence (finite interval represented as contiguous y, with open truncation).
    H2=diags([np.full(n-1,-t),np.full(n-1,-t),np.full(n-L,-m),np.full(n-L,-m),V],
             [-1,1,-L,L,0],format='csr')
    R=H-H2;R.eliminate_zeros();assert R.nnz==0
    # A symmetric Krylov seed can miss odd excitations on reflection-symmetric
    # rings; diagonalize the complete modest finite sector instead.
    E,U=np.linalg.eigh(H.toarray());E=E[:2];U=U[:,:2]
    normH=2*(t+m);delta=kappa*L*cut*cut-normH
    state=ids[(0,0)];ini=np.eye(1,n,state).ravel()
    psi=expm_multiply(-1j*H,ini,start=0.,stop=4.,num=9)
    p=abs(psi)**2;assert max(abs(p.sum(1)-1))<1e-10
    energy=np.einsum('ij,ij->i',psi.conj(),(H@psi.T).T).real
    assert max(abs(energy))<1e-8
    winding2=np.array([k*k for x,k in st]);charge_dist=np.array([min(x,L-x)for x,k in st])
    return dict(L=L,cut=cut,kappa=kappa,matter_hop=t,magnetic_hop=m,physical_basis_size=n,
                exact_Gauss_and_link_updates=allchecks,unfolded_equivalence=True,
                ground=float(E[0]),gap=float(E[1]-E[0]),ground_winding_squared=float(winding2@(U[:,0]**2)),
                max_dynamic_winding_squared=float(max(p@winding2)),max_dynamic_charge_distance=float(max(p@charge_dist)),
                energy_cutoff_error_upper=(normH*normH/delta if delta>0 else None),
                outside_weight_upper=(normH*normH/(delta*delta+normH*normH)if delta>0 else None))
def main():
    rows=[]
    for L in (4,6,8):
      for kappa,m in ((.125,0.),(.125,.5),(.5,.5),(1.,1.)):
        for cut in (8,16):rows.append(cycle(L,cut,kappa,1.,m))
        assert abs(rows[-1]['ground']-rows[-2]['ground'])<1e-7
        bound=rows[-2]['energy_cutoff_error_upper']
        assert bound is None or 0<=rows[-2]['ground']-rows[-1]['ground']+1e-10<=bound+1e-10
    out=dict(path_controls=path_test(),cycle_controls=rows,
             exact_cycle_map='y=x-L*k, matter hops y±1, magnetic flux hops y±L; electric potential κ[x(k−1)^2+(L−x)k²]',
             confinement='mean distance <=2t/κ for every time starting at static compensating charge on path; rank-one channel',
             scope='one uniform charge; spectator charges fixed; fixed spatial cycle; no Coulomb photon or chiral claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('path cases',len(out['path_controls']),'loop cases',len(rows),'last',rows[-1])
if __name__=='__main__':main()
