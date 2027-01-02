"""Separate virtual charge weight from low neutral ring response in the bare Hamiltonian."""
from cluster import finite_graph,native_graph,squares
from itertools import product
from pathlib import Path
import numpy as np,json
from scipy.linalg import eigh
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh

def sparse_low(H,k):
    if H.shape[0] <= 300:
        e,V=eigh(H.toarray(),subset_by_index=(0,k-1),driver='evr')
    else:
        rng=np.random.default_rng(1811)
        e,V=eigsh(H,k=k,which='SA',tol=1e-13,ncv=max(4*k+1,40),v0=rng.normal(size=H.shape[0]))
    idx=np.argsort(e);e=e[idx];V=V[:,idx]
    resid=np.linalg.norm(H@V-V*e[None,:],axis=0).max()
    assert resid<2e-9
    return e,V,float(resid)

def case(name,edges,k,V):
    states,A,P,Q,cost=finite_graph(edges,k,V);S=len(states);np0=len(P);M=len(edges)
    D=np.zeros(S);D[Q]=cost
    neutral=[states[i]for i in P];C=np.zeros((np0,np0))
    for i,m in enumerate(neutral):
        for j,n in enumerate(neutral):
            if (m^n).bit_count()==4:C[i,j]=-2.5
    E4,u=eigh(C);g=u[:,0];assert E4[1]-E4[0]>1e-4
    cy=squares(edges,V);f=np.zeros(M)
    for i,j in enumerate(cy[0]):f[j]=(-1)**i
    # Exact transverse divergence-free edge weight on a contractible square.
    deg=np.zeros(V)
    for x,(a,b) in zip(f,edges):deg[a]+=x;deg[b]-=x
    assert not np.any(deg)
    o=np.array([sum(c*((m>>i&1)-.5)for i,c in enumerate(f))for m in states])
    Op=np.diag(o[P]);f2=float(f@f)
    vg=Op@g;low0=float(vg@(C@vg-E4[0]*vg));assert low0>0
    rows=[]
    for t in (.1,.05,.025,.0125):
        H=diags(D)-t*A
        ev,v,resid=sparse_low(H,np0+1);gap=ev[-1]-ev[0];e=ev[:-1];W=v[:,:-1];g0=W[:,0];assert gap>1.5
        # Exact finite lower spectral block, canonical direct rotation from original neutral basis.
        U,sv,Vh=np.linalg.svd(W[P,:],full_matrices=False)
        W0=W@(Vh.T@U.T);assert np.linalg.norm(W0.T@W0-np.eye(np0))<1e-7
        Oeff=W0.T@(o[:,None]*W0);o2_err=float(np.linalg.norm(Oeff-(1-t*t/2)*Op,ord=2)/t**2)
        # High and low weights by orthogonal spectral splitting; high exact via complementary quadratic form.
        v0=o*g0;v0-=g0*(g0@v0);a=W.T@v0
        lowvar=float(a@a);low1=float((a*a)@(e-e[0]))
        hi=v0-W@a;hivar=float(hi@hi);hi1=float(hi@(H@hi-e[0]*hi))
        total1=float(v0@(H@v0-e[0]*v0));assert abs(total1-low1-hi1)<1e-9
        # F-sum of the full model, independently from link flip matrix elements.
        r,c=A.nonzero();keep=r<c;fs=t*np.sum(g0[r[keep]]*g0[c[keep]]*(o[r[keep]]-o[c[keep]])**2)
        assert abs(fs-total1)<1e-9
        # Remove common energy shift, compare actual low spectrum/residue.
        scaled=(e-e[0])/t**4;expected=E4-E4[0];maxerr=float(np.max(np.abs(scaled-expected)))
        h1rat=hi1/(t*t*f2/2);hvrat=hivar/(t*t*f2/4)
        lr=low1/(t**4*low0)
        assert abs(h1rat-1)<.2 and abs(hvrat-1)<.25 and abs(lr-1)<.3
        rows.append(dict(t=t,upper_sector_gap=float(gap),max_ritz_residual=resid,neutral_ground_probability=float(g0[P]@g0[P]),low_variance=lowvar,high_variance=hivar,total_m1=total1,low_m1=low1,high_m1=hi1,high_mean=hi1/hivar,high_m1_ratio=h1rat,high_variance_ratio=hvrat,low_m1_ratio=lr,dressed_o2_error=o2_err,low_spectrum_error=maxerr))
    for field in ('low_spectrum_error','dressed_o2_error'):
        assert rows[-1][field]<rows[0][field]
    return dict(graph=name,states=S,neutral_states=np0,probe_norm_squared=f2,exact_high_variance_coefficient=f2/4,exact_high_m1_coefficient=f2/2,ring_low_m1_coefficient=low0,rows=rows)

def fourier():
    rows=[]
    for L in (5,6,8,12):
        sites,ed=native_graph((L,)*3);N=len(sites);cy=squares(ed,2*N)
        offsets=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)])
        for qidx in (0,1,2):
            k=2*np.pi*qidx/L
            for transverse in (1,2):
                f=np.array([offsets[j,transverse]*np.exp(1j*k*(x[0]+offsets[j,0]/2))/np.sqrt(N)for x in sites for j in range(7)])
                square_delta=np.array([sum((-1)**i*f[j]for i,j in enumerate(l))for l in cy])
                weight=float(np.sum(np.abs(square_delta)**2));target=8*np.sin(k/2)**2
                assert abs(weight-target)<1e-10
                assert abs(np.vdot(f,f).real-2)<1e-11
                rows.append(dict(L=L,qidx=qidx,transverse=transverse,sum_square_delta_squared=weight,prediction=float(target),low_m1_bound_coefficient=1.25*weight,high_m1_coefficient=1.0))
    return rows

def main():
    graphs=[('K22',list(product(range(2),range(2,4))),1,4),('K33',list(product(range(3),range(3,6))),1,6),('cube',[(u,u^(1<<i))for u in range(8)if u.bit_count()%2==0 for i in range(3)],1,8),('K44',list(product(range(4),range(4,8))),3,8)]
    obj={'finite_spectra':[case(*g)for g in graphs],'native_fourier':fourier()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    for g in obj['finite_spectra']:print(g['graph'],g['rows'][-1])
    print('native Fourier controls',len(obj['native_fourier']))
if __name__=='__main__':main()
