"""Exact second-order frame interaction induced by full matched CAR hop, with Gauss flux."""
import itertools as it,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import hadamard
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import eigsh
from cayley_u1 import matrices
from orbit import ext,lie,cd

def main():
    _,H,num,_,_=matrices()
    A=hadamard(8)/np.sqrt(8)
    blocks=[]
    for k in range(7):
        rows=list(it.combinations(range(8),k)); masks=[sum(1<<(7-i)for i in s)for s in rows]
        C=ext(A,k); h=C.T@H[np.ix_(masks,masks)]@C
        assert cd(h,np.rint(h.real))<1e-10
        blocks.append(np.rint(h.real).astype(int))
    L=blocks[3];row3=list(it.combinations(range(8),3))
    v0,U=np.linalg.eigh(L);phi=U[:,0]
    assert abs(v0[0]+24)<1e-10 and v0[1]>-24
    # Calculate the exact local addition/removal shell on every orbital.
    env=np.array([np.linalg.norm(phi[[i for i,s in enumerate(row3) if j in s]])**2 for j in range(8)])
    assert cd(env,np.array([0]+[3/7]*7))<1e-12
    for typ in (1,-1):
        k=3+typ;rows=list(it.combinations(range(8),k));lookup={s:i for i,s in enumerate(rows)}
        for j in range(8):
            out=np.zeros(len(rows))
            for m,s in enumerate(row3):
                if (j in s)==(typ==1):continue
                t=tuple(sorted(s+(j,)))if typ==1 else tuple(x for x in s if x!=j)
                out[lookup[t]]=(-1)**sum(x<j for x in s)*phi[m]
            # destinations can have multiple contributions only if distinct source maps
            gap=(0 if j==0 else 12) if typ==1 else 16
            assert cd((blocks[k]+24*np.eye(len(rows)))@out,gap*out)<1e-10
    # Full two cell, Q=6, Gauss field E=Q_L-3, no cutoff. Use local rotated
    # basis to keep onsite blocks fixed; hopping T=U_left^dag U_right.
    states=sorted(sum(1<<(15-i)for i in s)for s in it.combinations(range(16),6))
    lookup={s:i for i,s in enumerate(states)};n=len(states);assert n==8008
    orbitals=[list(it.combinations(range(8),k))for k in range(7)]
    occ=[{sum(1<<(7-i)for i in s):j for j,s in enumerate(r)} for r in orbitals]
    masks=[list(o)for o in occ]
    lr=[];lc=[];ld=[];fields=[];v=[]
    for col,s in enumerate(states):
        a,b=s>>8,s&255;ka=a.bit_count();kb=b.bit_count();fields.append(ka-3)
        for side,k,x in ((0,ka,a),(1,kb,b)):
            h=blocks[k][:,occ[k][x]]
            for j in np.flatnonzero(h):
                z=(masks[k][j]<<8)|b if side==0 else (a<<8)|masks[k][j]
                lr.append(lookup[z]);lc.append(col);ld.append(h[j])
        v.append(phi[occ[3][a]]*phi[occ[3][b]] if ka==kb==3 else 0.)
    Hloc=coo_matrix((ld,(lr,lc)),shape=(n,n)).tocsr()+48*eye(n,format='csr')
    v=np.array(v);fields=np.array(fields)
    assert cd(Hloc@v,0)<1e-10 and abs(v@v-1)<1e-12
    def hop(s,i,j):
        bi,bj=1<<(15-i),1<<(15-j)
        if s&bi or not s&bj:return None
        sign=(-1)**(s>>(16-j)).bit_count();s^=bj
        sign*=(-1)**(s>>(16-i)).bit_count()
        return s|bi,sign
    results=[];shells=[]
    for x in (0.,.25,.5,.75,1.):
        T=np.eye(8);c=np.sqrt(x);r=np.sqrt(1-x);T[:2,:2]=[[c,-r],[r,c]]
        hr=[];hc=[];hd=[]
        for col,s in enumerate(states):
            for i,j in zip(*np.nonzero(T)):
                for a,b,de in ((i,j+8,1),(j+8,i,-1)):
                    y=hop(s,a,b)
                    if y is None:continue
                    target,sign=y;row=lookup[target]
                    assert fields[row]==fields[col]+de
                    hr.append(row);hc.append(col);hd.append(sign*T[i,j])
        Hhop=coo_matrix((hd,(hr,hc)),shape=(n,n)).tocsr()
        assert (Hhop-Hhop.T).nnz==0
        W=Hhop@v; W16=(28*W-Hloc@W)/12;W28=W-W16
        assert cd(Hloc@W16,16*W16)<1e-10 and cd(Hloc@W28,28*W28)<1e-10
        a=2*(3/7)*(1-x);b=2*(12/49)*(6+x)
        assert abs(W16@W16-a)<1e-11 and abs(W28@W28-b)<1e-11
        assert cd(fields**2*W,W)<1e-11
        shells.append({'overlap_squared':x,'shell16':float(W16@W16),'shell28':float(W28@W28)})
        for kap,t in it.product((0.,1.,4.),(.025,.05,.1,.2)):
            shift=diags(kap*fields**2,format='csr')
            # unique zero vacuum, nonnegative excited onsite+electric.
            h=Hloc+shift-t*Hhop
            rng=np.random.default_rng(2027)
            e=eigsh(h,k=1,which='SA',tol=1e-11,v0=v+.02*rng.normal(size=n))[0][0]
            pred=-a/(16+kap)-b/(28+kap)
            results.append({'x':x,'kappa':kap,'t':t,'exact_ground':float(e),'second_order':pred,'scaled_error':float(e/t**2-pred)})
    slopes=[]
    for kap in (0,1,4):
        slope=2*(F(3,7)/F(16+kap)-F(12,49)/F(28+kap))
        assert slope>0
        slopes.append({'kappa':kap,'slope':str(slope),'float':float(slope)})
        for t in (.025,.05,.1,.2):
            a=[r['exact_ground']for r in results if r['kappa']==kap and r['t']==t]
            assert all(ee>e for e,ee in zip(a,a[1:]))
    out={'physical_states':n,'orientation_shells':shells,'positive_energy_slope':slopes,'full_ground_controls':results}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',n,'states',len(results),'controls; slopes',slopes)
if __name__=='__main__':main()
