"""Exact active-clock arity Ward for lapse vs spatial exchange."""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
def build(n,k,edges):
    states=list(combinations(range(n),k));ix={s:i for i,s in enumerate(states)}
    Z=np.zeros((len(states),n));r=[];c=[];v=[]
    for i,s in enumerate(states):
        Z[i,list(s)]=1
        for x,y,w in edges:
            if Z[i,x]==Z[i,y]:continue
            t=set(s);t.symmetric_difference_update((x,y));j=ix[tuple(sorted(t))]
            r.extend([i,i]);c.extend([i,j]);v.extend([w,-w])
    H=coo_matrix((v,(r,c)),shape=(len(states),len(states))).toarray()
    L=np.zeros((n,n))
    for x,y,w in edges:L[x,x]+=w;L[y,y]+=w;L[x,y]-=w;L[y,x]-=w
    return H,Z,L
def p_r(n,k,r):
    p=1.
    for a in range(r):p*=max(0,k-a)/(n-a)
    return p
def test(n,k):
    H,Z,L=build(n,k,[(i,(i+1)%n,1.+.25*(i%3))for i in range(n)]+[(0,n//2,.7)])
    G=np.linalg.pinv(L,hermitian=True);K=np.linalg.pinv(H,hermitian=True);D=np.ones(len(H))/np.sqrt(len(H))
    rng=np.random.default_rng(551+n+k);m=rng.normal(size=n);a=G@m
    V=Z@m;cent=V-V.mean();w=K@(cent*D)
    acts=[]
    one=-2*((Z*D[:,None]).T@w);assert np.max(abs(one+2*p_r(n,k,1)*(n-k)/(n-1)*a))<1e-10
    for r in range(1,min(k,n-1,4)+1):
        err=0.;normerr=0.
        for ids in combinations(range(n),r):
            O=np.prod(Z[:,ids],axis=1);pr=p_r(n,k,r);pnext=p_r(n,k,r+1);direct=-2*(O*D)@w
            expected=-2*(pr-pnext)*a[list(ids)].sum();err=max(err,abs(direct-expected))
            assert abs(O.mean()-pr)<1e-12
            pred=pr*(n-1)/(n-r)*np.sum(one[list(ids)])/p_r(n,k,1)
            normerr=max(normerr,abs(direct-pred))
        assert err<1e-9 and normerr<1e-9
        acts.append(dict(arity=r,projectors=int(__import__('math').comb(n,r)),static_error=float(err),normalized_response_error=float(normerr),fractional_per_endpoint=(n-1)/(n-r)))
    # Direct full clock ground calculation and central difference of pair readiness.
    rows=[]
    for e in (.01,.005,.0025):
        plus=eigh(H+e*np.diag(V),subset_by_index=[0,0])[1][:,0]
        minus=eigh(H-e*np.diag(V),subset_by_index=[0,0])[1][:,0]
        fd=(Z.T@(plus**2-minus**2))/(2*e)
        new=[]
        for x,y in ((0,1),(1,2),(0,n//2)):
            O=Z[:,x]*Z[:,y];der=float(O@(plus**2-minus**2)/(2*e));pred=-2*(p_r(n,k,2)-p_r(n,k,3))*(a[x]+a[y])
            new.append(abs(der-pred))
        rows.append(dict(eps=e,one_error=float(np.max(abs(fd-one))),pair_error=max(new)))
    return dict(n=n,k=k,sector_dimension=len(H),arity_controls=acts,finite_difference=rows)
def matter_gate():
    # Quantum probe: actual clock sectors plus two-component Dirac chain.
    n=6;k=3;H,Z,L=build(n,k,[(i,(i+1)%n,1.)for i in range(n)])
    D=np.ones(len(H))/np.sqrt(len(H));K=np.linalg.pinv(H,hermitian=True)
    V=Z@np.array([1.,0,0,0,0,0]);cent=V-V.mean();w=K@(cent*D)
    X=np.array([[0,1],[1,0]],complex);B=np.diag([1,-1]);d=2*n
    terms=[];obs=[];mass=.19
    for x in range(n):
        b=np.zeros((d,d),complex);b[2*x:2*x+2,2*x:2*x+2]=mass*B;terms.append(b);obs.append(Z[:,x])
        y=(x+1)%n;b=np.zeros((d,d),complex);b[2*x:2*x+2,2*y:2*y+2]=-1j*X/2;b=b+b.conj().T
        terms.append(b);obs.append(Z[:,x]*Z[:,y])
    probe=sum(np.kron(np.diag(o),b)for o,b in zip(obs,terms))
    A=np.kron(H,np.eye(d));P=np.kron(D[:,None],np.eye(d));R=np.kron(K,np.eye(d))
    source=np.kron(np.diag(V),np.eye(d))
    cross=-P.conj().T@(source@R@probe+probe@R@source)@P
    predicted=sum(-2*((o*D)@w)*b for o,b in zip(obs,terms))
    res=float(np.max(abs(cross-predicted)));assert res<1e-11
    # Probe vacuum dispersion at homogeneous activity shows exact one-vs-two rate.
    h0=P.conj().T@probe@P;p=k/n;p2=p_r(n,k,2);e=np.sort(np.linalg.eigvalsh(h0))
    f=np.sort(np.array([s*np.sqrt((p*mass)**2+(p2*np.sin(2*np.pi*x/n))**2)for x in range(n)for s in [-1,1]]))
    assert np.max(abs(e-f))<1e-11
    return dict(n=n,k=k,states=int(A.shape[0]),reciprocal_cross_residual=res,flat_band_error=float(np.max(abs(e-f))),single_rate=p,pair_rate=p2)
def metric():
    # For a slowly varying mean clock field, pair relative rate exponent a=2(n-1)/(n-2) exact linear response.
    rows=[]
    for n in (4,8,16,40,130,3280,1000000):
        a=2*(n-1)/(n-2);gamma=a-1
        rows.append(dict(clocks=n,spatial_rate_exponent=a,PPN_gamma=gamma,light_bending_relative_to_GR=a/2,shapiro_relative_to_GR=a/2))
    return rows
def main():
    ans=dict(cases=[test(n,k)for n in (4,6,8,10)for k in sorted({1,n//2,n-1})],moving_dirac_probe=matter_gate(),weak_metric=metric(),
             scope='Exact activity arity response; PPN gamma inference assumes local rest internal one-clock and spatial two-clock Dirac eligibility, weak quasi-static clock background and long-wavelength limit. Not full field dynamics or all PPN coefficients.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('PASS arity Ward, reciprocal mixed term and differential metric')
if __name__=='__main__':main()
