"""Fuel-free reciprocal gauge rail exchange and autonomous bright branch choice."""
import itertools,json,math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.sparse.csgraph import connected_components

def rail(n,q,c):
    values=[]
    for x in range(n):
        for w in range(q):
            e=[];a=w
            for i in range(n):
                a=(a-c*(int(i==x)-int(i==0)))%q;e.append(a)
            assert e[-1]==w
            assert all((e[i-1]-e[i]-c*(int(i==x)-int(i==0)))%q==0 for i in range(n))
            values.append((x,tuple(e)))
    return values

def build(n,q,m,first,U=.7):
    """Source rail charge -1 and target charges +1. All have static opposite source."""
    J=1/n
    r=[rail(n,q,-1)]+[rail(n,q,1)]*m
    states=list(itertools.product(*r))
    idx={s:i for i,s in enumerate(states)}
    ee=np.array([sum(sum(min(z,q-z)**2 for z in e) for x,e in s) for s in states])
    ii=list(range(len(states)));jj=ii.copy();a=list(U/2*ee)
    links=0
    for i,s in enumerate(states):
        x,e=s[0]
        if e[x]!=1:continue
        for k in range(m):
            y,f=s[k+1]
            if x!=y or f[y]!=0:continue
            w=(first[k] if x==0 else 1)*J*math.sqrt((x+1)*(n-x))
            if w==0:continue
            ee0=list(e);ff0=list(f);ee0[x]=0;ff0[x]=1
            u=list(s);u[0]=((x+1)%n,tuple(ee0));u[k+1]=((y+1)%n,tuple(ff0))
            b=idx[tuple(u)]
            assert ee[i]==ee[b]
            ii.extend([i,b]);jj.extend([b,i]);a.extend([w,w]);links+=1
    H=coo_matrix((a,(ii,jj)),shape=(len(states),)*2).tocsr()
    H.eliminate_zeros()
    A=H-H.multiply(coo_matrix((np.ones(len(states)),(np.arange(len(states)),np.arange(len(states)))),shape=H.shape).tocsr())
    A.eliminate_zeros()
    nc,labels=connected_components(A)
    def basis(w):return idx[tuple((0,(b,)*n) for b in w)]
    return H,A,states,labels,basis,links,ee

def branch(n,q,first):
    m=len(first)
    assert abs(np.linalg.norm(first)-1)<1e-12
    H,A,states,labels,basis,links,energy=build(n,q,m,first)
    ini=basis([1]+[0]*m)
    ids=np.flatnonzero(labels==labels[ini])
    assert len(ids)==1+n*sum(z!=0 for z in first)
    assert A[ids][:,ids].nnz==2*n*sum(z!=0 for z in first)
    p=np.zeros(len(ids),complex);p[list(ids).index(ini)]=1
    T=math.pi*n/2
    Hsub=H[ids][:,ids]
    a=expm_multiply(-1j*T*Hsub,p)
    b=expm_multiply(-2j*T*Hsub,p)
    ends=[]
    for k in range(m):
        w=[0]*(m+1);w[k+1]=1
        ii=basis(w)
        ends.append(a[list(ids).index(ii)] if ii in ids else 0.)
    phase=(-1j)**n*np.exp(-1j*T*.7/2*n)
    assert max(abs(np.array(ends)-phase*np.array(first)))<1e-10
    assert abs(abs(np.vdot(p,b))**2-1)<1e-10
    return dict(n=n,q=q,targets=m,first=first,gauss_dimension=len(states),
                exchange_edges=links,reachable=len(ids),time=T,
                output_probabilities=[float(abs(z)**2) for z in ends],
                target_amplitude_residual=float(max(abs(np.array(ends)-phase*np.array(first)))),
                exact_energy_difference=0,return_probability=float(abs(np.vdot(p,b))**2),
                other_probability=float(max(0,1-sum(abs(z)**2 for z in ends))))

def swap(n,q):
    H,A,states,labels,basis,links,energy=build(n,q,1,[1.0])
    ids=[basis(w) for w in itertools.product([0,1],repeat=2)]
    p=np.zeros((len(states),4),complex)
    p[ids,np.arange(4)]=1
    T=math.pi*n/2
    a=expm_multiply(-1j*T*H,p)
    expected=np.zeros((len(states),4),complex)
    for k,(x,y) in enumerate(itertools.product([0,1],repeat=2)):
        phase=np.exp(-1j*T*.7/2*n*(x+y))
        if x!=y:phase*=(-1j)**n
        expected[basis((y,x)),k]=phase
    res=float(np.max(abs(a-expected)))
    assert res<1e-10
    # Strip known background dynamical phase by going into H_E interaction picture.
    ae=a*np.exp(1j*T*.7/2*energy)[:,None]
    mat=ae[ids,:]
    check=np.zeros((4,4),complex)
    for i,(x,y) in enumerate(itertools.product([0,1],repeat=2)):
        check[2*y+x,i]=1 if x==y else (-1j)**n
    assert np.max(abs(mat-check))<1e-10
    return dict(n=n,q=q,gauss_dimension=len(states),exchange_edges=links,residual=res,
                interaction_picture_phase=[float(((-1j)**n).real),float(((-1j)**n).imag)],
                exact_SWAP=n%4==0)

def capacity():
    out=[]
    # all legal one-mark swaps on a source-target connected path generate all C(R,M) configurations;
    # adjacent rail swaps have independent phase-free realization for N divisible by four.
    for R in range(2,13):
        for M in range(R+1):
            src=(1<<M)-1;seen={src};todo=[src]
            while todo:
                a=todo.pop()
                for i in range(R-1):
                    if (a>>i&1)!=(a>>(i+1)&1):
                        b=a^(3<<i)
                        if b not in seen:seen.add(b);todo.append(b)
            assert len(seen)==math.comb(R,M)
            out.append(dict(R=R,M=M,states=len(seen),bits=math.log2(len(seen))))
    return out

def reflection():
    n=4;q=2
    H,A,states,labels,basis,links,energy=build(n,q,2,[1/math.sqrt(2)]*2)
    idx={s:i for i,s in enumerate(states)}
    perm=[idx[(s[0],s[2],s[1])] for s in states]
    diff=H[perm][:,perm]-H
    maxres=float(max(abs(diff.data),default=0.))
    assert maxres<1e-12
    ini=basis([1,0,0]);assert perm[ini]==ini
    p=np.zeros(len(states),complex);p[ini]=1.
    T=math.pi*n/2
    # A/B electric-energy difference is odd; zero at every tested time.
    f=np.array([sum(min(z,q-z)**2 for z in a[1])-sum(min(z,q-z)**2 for z in b[1]) for c,a,b in states])
    z=expm_multiply(-1j*H,p,start=0.,stop=T,num=41,endpoint=True)
    maxodd=float(max(abs(np.sum(abs(z)**2*f[None,:],axis=1))))
    maxeven=float(max(np.linalg.norm(z-z[:,perm],axis=1)))
    assert maxodd<1e-10 and maxeven<1e-10
    return dict(dimension=len(states),swap_covariance_residual=maxres,odd_expectation_residual=maxodd,symmetric_state_residual=maxeven,time_samples=41)

def main():
    b=[]
    for n in [3,4,6,8]:
        for q in [2,3,5]:
            for first in [[1.],[1/math.sqrt(2)]*2,[.6,.8],[1.,0.],[0.,1.]]:
                b.append(branch(n,q,first))
    s=[swap(n,q) for n in [3,4,5,6,8,12] for q in [2,3,5]]
    return dict(branch=b,swap=s,capacity=capacity(),reflection=reflection())
if __name__=='__main__':print(json.dumps(main(),indent=2))
