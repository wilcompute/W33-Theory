"""Native Cayley matter generates both electric and magnetic energy on spin quantum links."""
from fractions import Fraction as F
from pathlib import Path
import itertools as it,json,math
import numpy as np
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import eigsh
from native_basis import native,subsets

def hop(s,i,j,n=14):
    bi=1<<i;bj=1<<j
    if not(s&bj)or s&bi:return None
    sign=(-1)**((s&(bj-1)).bit_count());s^=bj
    sign*=(-1)**((s&(bi-1)).bit_count())
    return s|bi,sign

def build():
    hs,_,_,phi,_=native()
    states=sorted(sum(1<<i for i in s)for s in subsets(14,6));idx={s:i for i,s in enumerate(states)}
    n=len(states);assert n==3003
    mask_by_q=[[sum(1<<i for i in s)for s in subsets(7,q)]for q in range(8)]
    inds=[{s:i for i,s in enumerate(row)}for row in mask_by_q]
    E=np.array([(s&127).bit_count()-3 for s in states],int)
    l=[];v=[]
    for k,s in enumerate(states):
        a,b=s&127,s>>7
        for x,kq in ((a,0),(b,1)):
            q=x.bit_count()
            for j in np.flatnonzero(hs[q][:,inds[q][x]]):
                ss=mask_by_q[q][j]
                dst=ss|(b<<7)if kq==0 else a|(ss<<7)
                l.append((idx[dst],k,int(hs[q][j,inds[q][x]])))
        for i in range(7):
            for x,y,de in ((i,7+i,1),(7+i,i,-1)):
                z=hop(s,x,y)
                if z is None:continue
                dst,sign=z;j=idx[dst];assert E[j]==E[k]+de
                v.append((j,k,sign))
    def sparse(v):
        r,c,d=zip(*v);return coo_matrix((d,(r,c)),shape=(n,n)).tocsr()
    H=sparse(l);V=sparse(v)
    assert (H-H.T).nnz==0 and (V-V.T).nnz==0
    p=np.array([phi[inds[3][s&127]]*phi[inds[3][s>>7]] if E[i]==0 else 0 for i,s in enumerate(states)],float)/28
    assert np.linalg.norm(H@p)<1e-10 and abs(p@p-1)<1e-12
    return H,V,E,p,len(v)

def full_controls():
    H,V,E,p,checks=build()
    out=[]
    for S in (F(1,2),F(1),F(3,2),F(2),F(4),F(8)):
        D=S+F(1,2); kappa=F(6,49)/D**2
        for e0 in (F(-S+i)for i in range(2*S.numerator//S.denominator+1)):
            # only E0>=0 due endpoint reflection symmetry .
            if e0<0:continue
            ids=np.flatnonzero(np.abs(E+float(e0))<=float(S))
            Hs=H[np.ix_(ids,ids)].astype(float);Vs=V[np.ix_(ids,ids)].tocoo()
            e=E[ids]+float(e0)
            src=e[Vs.col];dst=e[Vs.row]
            low=np.minimum(src,dst)
            amps=np.sqrt(float(S*(S+1))-low*(low+1))/float(D)
            Vs.data=Vs.data*amps
            Vs=Vs.tocsr();assert np.max(np.abs((Vs-Vs.T).data),initial=0)<1e-14
            v0=p[ids]
            a=float((Vs@v0)@(Vs@v0))
            pred=-F(6,49)*(S*(S+1)-e0*e0)/D**2
            assert abs(a+28*float(pred))<1e-11
            assert np.linalg.norm(Hs@Vs@v0-28*Vs@v0)<1e-10
            row=dict(spin=str(S),flux=str(e0),states=len(ids),second_order=str(pred),hop_shell_norm=a)
            for t in (.025,.05,.1,.2):
                h=Hs-t*Vs
                val,vec=eigsh(h,k=1,which='SA',v0=v0+1e-5*np.sin(np.arange(len(ids))+.6),tol=1e-11)
                err=abs(val[0]/t**2-float(pred))
                if t<=.05:assert err<4e-5
                row[str(t)]={'ground':float(val[0]),'coefficient':float(val[0]/t**2),'second_order_error':float(err),'vacuum_probability':float((vec[:,0]@v0)**2)}
            out.append(row)
    return checks,out

def link_operators():
    out=[]
    for S in (F(1,2),F(1),F(3,2),F(2),F(4),F(8),F(16),F(64)):
        D=S+F(1,2);M=2*S.numerator//S.denominator+1
        m=np.arange(M)-float(S)
        E=np.diag(m); U=np.diag(np.sqrt(float(S*(S+1))-m[:-1]*(m[:-1]+1))/float(D),-1)
        assert np.max(np.abs(E@U-U@E-U))<1e-13
        assert np.max(np.abs(U@U.T+U.T@U-2*(float(S*(S+1))*np.eye(M)-E**2)/float(D**2)))<1e-13
        assert np.max(np.abs(U@U.T-U.T@U-2*E/float(D**2)))<1e-13
        k=F(6,49)/D**2;K=F(33,235298)
        row=dict(spin=str(S),dimension=M,kappa_per_t_squared=str(k),K_per_t_fourth=str(K),ratio_prefactor=str(k/K),commutator_norm=float(np.linalg.norm(U@U.T-U.T@U,2)))
        for t in (.05,.1,.2,1.):
            # Do not assert Gaussian pole validity at these ratios.
            row[str(t)]=dict(electric_to_magnetic=float(k/K)/t**2,
                    formal_gaussian_speed=math.sqrt(2*float(k*K))*t**3,
                    carrier_speed=2*t,
                    speed_ratio=math.sqrt(2*float(k*K))*t**2/2)
        out.append(row)
    return out

def main():
    checks,controls=full_controls()
    result=dict(no_bare_electric_or_magnetic=True,second_order='-(3/49)t^2(UU†+U†U)',electric_coeff='6t^2/[49(S+1/2)^2]',ring_offdiagonal_coeff='33t^4/470596',exact_Gauss_hop_checks=checks,full_two_cell_controls=controls,spin_scaling=link_operators())
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print('PASS',checks,'Gauss checks',len(controls)*4,'two-site spectra')
if __name__=='__main__':main()
