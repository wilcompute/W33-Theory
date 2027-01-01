"""Mixed heavy/light fourth-order terms in full native spin-half two-cell system."""
from pathlib import Path
import json
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg,LinearOperator
from native_basis import native,subsets

def hop(s,i,j):
    if not (s>>j)&1 or (s>>i)&1:return None
    sign=(-1)**((s&((1<<j)-1)).bit_count());s^=1<<j
    sign*=(-1)**((s&((1<<i)-1)).bit_count())
    return s|(1<<i),sign

def build(allowed):
    _,H,_,phi,_=native()
    left_counts=(3,4) if allowed else (4,5)
    states=sorted(sum(1<<i for i in s) for s in subsets(16,7) if ((0 in s)+(8 in s))==1 and sum(i<8 for i in s) in left_counts)
    idx={s:i for i,s in enumerate(states)};dim=len(states);assert dim==(3920 if allowed else 2842)
    masks=[[sum(1<<i for i in s)for s in subsets(8,q)]for q in range(9)];ind=[{s:i for i,s in enumerate(a)}for a in masks]
    E=np.array([(s&255).bit_count()-sum(left_counts)/2 for s in states])
    LOC=[];HV=[];LV=[]
    for j,s in enumerate(states):
        a,b=s&255,s>>8
        for x,k in ((a,0),(b,1)):
            q=x.bit_count()
            for i in np.flatnonzero(H[q][:,ind[q][x]]):
                p=masks[q][i];dst=(p|(b<<8))if k==0 else (a|(p<<8))
                assert dst in idx
                LOC.append((idx[dst],j,int(H[q][i,ind[q][x]])))
        for i in range(8):
            for a0,b0,d in ((i,8+i,1),(8+i,i,-1)):
                y=hop(s,a0,b0)
                if y is None:continue
                dst,sign=y
                if dst not in idx:
                    assert abs(E[j]+d)>.5;continue
                k=idx[dst];assert E[k]==E[j]+d
                (LV if i==0 else HV).append((k,j,sign))
    def sparse(t):
        r,c,d=zip(*t);return coo_matrix((d,(r,c)),shape=(dim,dim)).tocsr()
    H,T,L=sparse(LOC),sparse(HV),sparse(LV)
    for M in (H,T,L):assert not (M-M.T).nnz
    tr=[sum(1<<(i+1)for i in s)for s in subsets(7,3)];phiind={s:phi[i]for i,s in enumerate(tr)}
    g=np.zeros(dim)
    for i,s in enumerate(states):
        a,b=s&255,s>>8
        if not (a&1):continue # uniform reference particle on left
        ap,bp=a&254,b&254
        if ap in phiind and bp in phiind:g[i]=phiind[ap]*phiind[bp]/28
    assert abs(g@g-1)<1e-12 and np.linalg.norm(H@g)<1e-12
    return H,T,L,g,states

def run(allowed):
    H,T,L,g,states=build(allowed)
    A=F(28);w=F(12,7);rows=[]
    assert abs(np.linalg.norm(T@g)**2-float(w))<1e-10
    assert abs(np.linalg.norm(L@g)**2-int(allowed))<1e-10
    for delta in map(F,(1,7,28,56)):
        M=H+diags(np.array([(s>>8)&1 for s in states])*float(delta))
        assert np.linalg.norm(M@g)<1e-12
        assert np.linalg.norm(M@(T@g)-float(A)*(T@g))<1e-10
        assert np.linalg.norm(M@(L@g)-float(delta)*(L@g))<1e-10
        op=LinearOperator(M.shape,matvec=lambda x:M@x+g*(g@x))
        def e4(s,z):
            V=s*T+z*L;u=s*(T@g)/float(A)+z*(L@g)/float(delta)
            v=V@u;v-=g*(g@v)
            q,info=cg(op,v,rtol=1e-11,atol=1e-13);assert info==0
            return -v@q+(u@u)*(g@(V@u))
        actual=e4(1,1)-e4(0,1)-e4(1,0)
        expected=w*(1/(delta*A*A)+1/(delta*delta*A)-1/(delta*delta*(delta+A))) if allowed else -w/(A*A*(delta+A))
        err=abs(actual-float(expected));assert err<1e-10
        rows.append(dict(delta_over_J=str(delta),exact_rational=str(expected),numerical_full_native_resolvent=float(actual),error=float(err)))
    return dict(initial_light_allowed=allowed,states=len(states),controls=rows)

if __name__=='__main__':
    r=dict(scope='Mixed t_H²t_L² same-link fourth-order diagonal coefficient for gapped reference matter occupancy, full native heavy Cayley parent; separate species occupancy preserved.',cases=[run(a)for a in (True,False)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS mixed heavy/light fourth order',[(c['states'],max(t['error']for t in c['controls']))for c in r['cases']])
