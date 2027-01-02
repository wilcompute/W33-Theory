"""Native-gap compensation of spin-half paired star, exact CAR/Gauss."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def setup(z,b,n):
    # central low mode0, leaf i paired positive/negative modes 1+2i,2+2i.
    plus=int(z/2+n-b);ref_E=np.array([.5]*plus+[-.5]*(z-plus))
    dplus,dminus=(14,14)if b==.5 else ((16,12)if b==0 else (12,16))
    # Enforce exact leaf Gauss with fixed boundary offsets. All references each have one leaf carrier.
    states=[]
    for s in range(1<<(2*z+1)):
        if s.bit_count()!=z+n:continue
        E=np.array([ref_E[i]+1-((s>>(2*i+1))&3).bit_count()for i in range(z)])
        if max(abs(E))<=.5 and abs(E.sum()-((s&1)-b))<1e-12:states.append(s)
    idx={s:i for i,s in enumerate(states)}
    ref=n+sum(1<<(2*i+2)for i in range(z));assert ref in idx
    rows=[];cols=[];vals=[];gaps=[]
    for j,s in enumerate(states):
        gaps.append(sum(dplus*(s>>(2*i+1)&1)+dminus*(1-(s>>(2*i+2)&1))for i in range(z)))
        for k in range(1,2*z+1):
            for a,b0 in ((0,k),(k,0)):
                if (s>>a&1) or not(s>>b0&1):continue
                sign=(-1)**((s&((1<<b0)-1)).bit_count());ss=s^(1<<b0)
                sign*=(-1)**((ss&((1<<a)-1)).bit_count());ss^=1<<a
                if ss in idx:rows.append(idx[ss]);cols.append(j);vals.append(-sign)
    H=coo_matrix((vals,(rows,cols)),shape=(len(states),len(states))).tocsr()
    assert not(H-H.T).nnz and gaps.count(0)==1
    return H,np.array(gaps),idx[ref],dplus,dminus

def series(T,gaps,ref,nmax):
    # Exact rational Rayleigh-Schrodinger coefficients in intermediate normalization.
    n=len(gaps);coo=T.tocoo();adj=[[]for _ in range(n)]
    for i,j,v in zip(coo.row,coo.col,coo.data):adj[j].append((i,int(v)))
    trees=[{ref:F(1)}];es=[F(0)]
    def hop(v):
        u={}
        for j,x in v.items():
            for i,w in adj[j]:u[i]=u.get(i,F(0))+w*x
        return {i:x for i,x in u.items()if x}
    for k in range(1,nmax+1):
        v=hop(trees[-1]);ek=v.pop(ref,F(0));es.append(ek)
        for r in range(1,k):
            if not es[r]:continue
            for i,x in trees[k-r].items():
                if i!=ref:v[i]=v.get(i,F(0))-es[r]*x
        trees.append({i:-x/int(gaps[i])for i,x in v.items()if x})
    return es

def run(b,n):
    T,gaps,ref,dp,dm=setup(6,b,n)
    k=3+b if n==0 else 4-b;d=dm if n==0 else dp
    c2=-F(k,d);c4=F(k*k,d**3)-F(k*(7-k),d*d*(dp+dm))
    es=series(T,gaps,ref,12);assert es[2]==c2==-F(1,4) and es[4]==c4==F(1,448)
    rows=[]
    for t in (.1,.25,.5,1.,2.,4.):
        A=diags(gaps,dtype=float)+t*T
        e=float(eigsh(A,k=1,which='SA',tol=1e-12,v0=np.ones(len(gaps)),return_eigenvectors=False)[0])
        u=sum(float(es[i])*t**i for i in range(len(es)))
        rows.append(dict(t_over_J=t,E_over_J=e,series12_over_J=u,error=abs(e-u)))
    return dict(b=b,n=n,states=len(gaps),active=k,particle_gap_over_J=dp,hole_gap_over_J=dm,series=[str(e)for e in es],controls=rows)

if __name__=='__main__':
    r=[run(b,n)for b,n in it.product((0,1),repeat=2)]
    assert r[0]['series']==r[3]['series'] and r[1]['series']==r[2]['series']
    diff=[str(F(a)-F(b))for a,b in zip(r[0]['series'],r[1]['series'])]
    odd=[]
    for n in (0,1):
        T,gaps,ref,dp,dm=setup(7,.5,n)
        es=series(T,gaps,ref,12)
        k=4;assert es[2]==-F(4,14)
        energies=[]
        for t in (.1,.25,.5,1.,2.):
            A=diags(gaps,dtype=float)+t*T
            e=float(eigsh(A,k=1,which='SA',tol=1e-12,v0=np.ones(len(gaps)),return_eigenvectors=False)[0]);energies.append(e)
        odd.append(dict(z=7,b=.5,n=n,states=len(gaps),series=[str(e)for e in es],energies=energies))
    assert odd[0]['series']==odd[1]['series'] and max(abs(a-b)for a,b in zip(odd[0]['energies'],odd[1]['energies']))<1e-10
    out=dict(scope='Actual finite spin-half paired mediator star, independently fixed boundary references; local gap ratio tested, not full lattice',cases=r,occupation_difference_coefficients=diff,odd_degree_half_background=odd)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS native-gap balance',[(x['b'],x['n'],x['states'],x['series'][2:9])for x in r],diff)
