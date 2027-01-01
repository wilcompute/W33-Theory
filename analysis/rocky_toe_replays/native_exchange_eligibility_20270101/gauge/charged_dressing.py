"""Actual two-cell one-light-carrier exact Gauss sector and mixed third order."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from native_basis import native,subsets
from quantum_link import hop

def build():
    _,H,_,phi,_=native()
    # Uniform mode indices 0,8, exact N0_total=1; total Q=7.
    # E=Q_L−7/2 ∈ ±1/2 imposes neutral background b=(3,4)
    # with external boundary flux -1/2 at the reference E=-1/2.
    states=sorted(sum(1<<i for i in s) for s in subsets(16,7) if ((0 in s)+(8 in s))==1 and sum(i<8 for i in s) in (3,4))
    idx={s:i for i,s in enumerate(states)};dim=len(states);assert dim==3920
    masks=[[sum(1<<i for i in s)for s in subsets(8,q)]for q in range(9)];ind=[{s:i for i,s in enumerate(a)}for a in masks]
    Fld=np.array([(s&255).bit_count()-3.5 for s in states])
    L=[];HV=[];LV=[]
    for j,s in enumerate(states):
        a,b=s&255,s>>8
        for x,k in ((a,0),(b,1)):
            q=x.bit_count()
            for i in np.flatnonzero(H[q][:,ind[q][x]]):
                p=masks[q][i];dst=(p|(b<<8))if k==0 else (a|(p<<8))
                assert dst in idx
                L.append((idx[dst],j,int(H[q][i,ind[q][x]])))
        for i in range(8):
            for a0,b0,d in ((i,8+i,1),(8+i,i,-1)):
                y=hop(s,a0,b0,n=16)
                if y is None:continue
                dst,sign=y
                if dst not in idx:
                    assert abs(Fld[j]+d)>0.5;continue
                k=idx[dst];assert Fld[k]==Fld[j]+d
                (LV if i==0 else HV).append((k,j,sign))
    def A(t):
        r,c,d=zip(*t);return coo_matrix((d,(r,c)),shape=(dim,dim)).tocsr()
    Hloc,VH,VL=A(L),A(HV),A(LV)
    for M in (Hloc,VH,VL):assert (M-M.T).nnz==0
    # Construct actual product of native env3 and carrier on left/right.
    tr=[sum(1<<(i+1)for i in s)for s in subsets(7,3)];phiind={s:phi[i]for i,s in enumerate(tr)}
    low=np.zeros((dim,2))
    for i,s in enumerate(states):
        a,b=s&255,s>>8
        ap,bp=a&254,b&254
        if ap not in phiind or bp not in phiind:continue
        col=0 if a&1 else 1
        low[i,col]=phiind[ap]*phiind[bp]/28
    assert np.max(np.abs(low.T@low-np.eye(2)))<1e-12 and np.max(np.abs(Hloc@low))<1e-12
    T=low.T@(VL@low);assert np.array_equal(np.rint(T).astype(int),np.array([[0,round(T[0,1])],[round(T[1,0]),0]])) and np.max(np.abs(T@T-np.eye(2)))<1e-12
    QV=VH@low
    assert np.max(np.abs(low.T@QV))<1e-12
    assert np.max(np.abs(Hloc@QV-28*QV))<1e-10
    assert np.max(np.abs(QV.T@QV-(12/7)*np.eye(2)))<1e-12
    assert np.max(np.abs(VL@QV))<1e-12 # blocked by saturated link 
    assert np.max(np.abs(VL@low-low@T))<1e-12
    out=[]
    # Full two lowest states; first correction to splitting is +3/1372 in t^3.
    coeff=F(3,1372)
    rng=np.random.default_rng(314159)
    for t in (.025,.05,.1,.2,.4,.8):
        HH=Hloc-t*(VH+VL)
        ev,U=eigsh(HH,k=2,which='SA',tol=1e-12,v0=rng.normal(size=dim));ev=np.sort(ev)
        half=(ev[1]-ev[0])/2
        c=(t-half)/t**3
        if t<=.05:assert abs(c-float(coeff))<3e-7
        out.append(dict(t=t,lowest_pair=ev.tolist(),half_splitting=float(half),cubic_coefficient=float(c),mean_energy_over_t_squared=float(ev.mean()/t**2),low_weight=float(np.linalg.norm(low.T@U,'fro')**2/2)))
    out=dict(physical_states=dim,heavy_Gauss_hops=len(HV),uniform_Gauss_hops=len(LV),
        virtual_gap=28,one_dir_weight='12/7',second_order='-3/49 t^2 I',
        third_order_internal_light_hop_zero=True,renormalized_light_hopping='t(1−3t²/1372)+O(t^5)',controls=out)
    return out
if __name__=='__main__':
    out=build();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',out['physical_states'],'states, third order virtual-light blocking')
