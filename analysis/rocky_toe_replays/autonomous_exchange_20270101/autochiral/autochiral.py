"""Static compact reciprocal mode: electric records schedule charge routing."""
import json, math, itertools
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.sparse.csgraph import connected_components

def fields(n,q,x,w):
    # rho=mobile positive at x, static negative at zero.
    e=[];a=w
    for i in range(n):
        a=(a-int(i==x)+int(i==0))%q;e.append(a)
    assert e[-1]==w
    assert all((e[(i-1)%n]-e[i]-int(i==x)+int(i==0))%q==0 for i in range(n))
    return tuple(e)

def row(n,q,s,U,fuel,gap=0.,J0=1.):
    J=J0/n
    m=2**n if fuel else 1
    states=[(x,fields(n,q,x,w),f) for x in range(n) for w in range(q) for f in range(m)]
    index={v:i for i,v in enumerate(states)}
    energy=np.array([U/2*sum(min(z,q-z)**2 for z in e)+gap*f.bit_count() for x,e,f in states])
    ii=[];jj=[];a=[];maxcomm=0.;checked=0
    for i,(x,e,f) in enumerate(states):
        l=(x if s==1 else x-1)%n
        if e[l] or (fuel and not(f>>l&1)):continue
        t=list(e);t[l]=s%q
        xf=(x+s)%n;ff=f^(1<<l) if fuel else f
        b=index[xf,tuple(t),ff]
        j=(s*x)%n;v=J*math.sqrt((j+1)*(n-j))
        ii.extend((i,b));jj.extend((b,i));a.extend((v,v))
        maxcomm=max(maxcomm,abs((energy[i]-energy[b])*v))
        checked+=1
    A=coo_matrix((a,(ii,jj)),shape=(len(states),)*2).tocsr()
    H=A+diags(energy)
    ini=index[0,(0,)*n,m-1]
    nc,labels=connected_components(A)
    ids=np.flatnonzero(labels==labels[ini]);assert len(ids)==n+1
    assert A[ids][:,ids].nnz==2*n
    path=[]
    for j in range(n+1):
        e=[0]*n;f=m-1
        for z in range(j):
            l=(z if s==1 else -z-1)%n
            e[l]=s%q
            if fuel:f^=1<<l
        path.append(index[(s*j)%n,tuple(e),f])
    assert len(set(path))==n+1 and set(path)==set(ids)
    delta=U/2-(gap if fuel else 0.)
    assert np.max(abs(energy[path]-(energy[ini]+delta*np.arange(n+1))))<1e-10
    assert np.max(abs(A[path][:,path].diagonal(1)-J*np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))))<1e-10
    omega=math.hypot(2*J,delta);time=math.pi/omega
    psi=np.zeros(n+1,complex);psi[0]=1
    sub=H[path][:,path]
    evolved=expm_multiply((-1j*time)*sub,psi)
    returned=expm_multiply((-2j*time)*sub,psi)
    p=4*J**2/omega**2
    probs=np.array([math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)])
    err=max(abs(abs(evolved)**2-probs))
    assert err<2e-10
    assert abs(abs(returned[0])**2-1)<2e-10
    if fuel and gap==U/2:assert maxcomm<1e-12
    desc=dict(n=n,q=q,s=s,U=U,fuel=fuel,gap=gap,dimension=len(states),tested_hops=checked,reachable=n+1,components=nc,maximum_edge=float(max(a)),energy_commutator=maxcomm,time=time,endpoint=float(abs(evolved[-1])**2),expected=float(p**n),all_prob_residual=float(err),return_probability=float(abs(returned[0])**2))
    vect={states[i]:v for i,v in zip(path,evolved)}
    return desc,vect

def ptr(v):
    # trace out matter position only, retaining electric record and optional local fuel
    labels=sorted({(e,f) for x,e,f in v})
    M=np.zeros((len(labels),len(labels)),complex)
    for x in {x for x,e,f in v}:
        a=np.array([v.get((x,e,f),0) for e,f in labels])
        M+=np.outer(a,a.conj())
    return labels,M

def test(n,q,U,fuel,gap):
    a,v=row(n,q,1,U,fuel,gap);b,w=row(n,q,-1,U,fuel,gap)
    overlap=sum(np.conj(z)*w.get(k,0) for k,z in v.items())
    x,M=ptr(v);y,N=ptr(w);labels=sorted(set(x+y));ix=[labels.index(i) for i in x];iy=[labels.index(i) for i in y]
    D=np.zeros((len(labels),)*2,complex)
    D[np.ix_(ix,ix)]+=M;D[np.ix_(iy,iy)]-=N
    tr=float(sum(abs(np.linalg.eigvalsh(D)))/2)
    if a['endpoint']>1-1e-8:
        assert abs(tr-(0 if q==2 else 1))<1e-8
        assert abs(abs(overlap)-(1 if q==2 else 0))<1e-8
    assert tr+1e-10>=abs(a['endpoint'])*(q!=2) # measure full oriented field
    return dict(plus=a,minus=b,orientation_coherence=float(abs(overlap)),record_trace_distance=tr)

def physical_control():
    pauli=[np.eye(2),np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]
    def kron(a):
        v=np.array([[1.]])
        for b in a:v=np.kron(v,b)
        return v
    V=sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*kron([pauli[x] for x in p]) for p in itertools.permutations(range(4)))
    B=V/(8*np.sqrt(3))
    P=(np.linalg.matrix_power(B,2)+B)/2;Q=(B@B-B)/2
    E=P+Q
    assert all(np.max(abs(m))<1e-12 for m in [P@P-P,Q@Q-Q,P@Q,E@E-E])
    assert round(np.trace(P).real)==round(np.trace(Q).real)==1
    def perm(q):
        M=np.zeros((16,16))
        for i in range(16):
            b=[i>>(3-j)&1 for j in range(4)];k=sum(b[q[j]]<<(3-j) for j in range(4));M[k,i]=1
        return M
    R=perm([1,0,2,3])
    assert np.max(abs(R@P@R-Q))<1e-12
    # Exact physical control acts on protected singlet; arbitrary spatial reflection swaps branches.
    n=4;q=3;m=2**n;U=.5
    v=[(x,fields(n,q,x,w),f) for x in range(n) for w in range(q) for f in range(m)]
    idx={a:i for i,a in enumerate(v)};r=[]
    for x,e,f in v:
        ef=tuple(-e[(-l-1)%n]%q for l in range(n));ff=sum(((f>>((-l-1)%n))&1)<<l for l in range(n))
        r.append(idx[(-x)%n,ef,ff])
    assert all(r[r[i]]==i for i in range(len(v)))
    def mat(s):
        H=np.zeros((len(v),len(v)))
        for i,(x,e,f) in enumerate(v):
            H[i,i]=U/2*(sum(min(z,q-z)**2 for z in e)+f.bit_count())
            l=(x if s==1 else x-1)%n
            if e[l]==0 and f>>l&1:
                t=list(e);t[l]=s%q;b=idx[(x+s)%n,tuple(t),f^(1<<l)]
                j=s*x%n;h=math.sqrt((j+1)*(n-j))/n
                H[i,b]=H[b,i]=h
        return H
    A=mat(1);D=mat(-1)
    res=np.max(abs(A[np.ix_(r,r)]-D));assert res<1e-12
    return dict(physical_orientation_rank=[round(np.trace(P).real),round(np.trace(Q).real)],physical_code_rank=round(np.trace(E).real),reflection_residual=float(res),orientation_reflection_residual=float(np.max(abs(R@P@R-Q))),gauge_matter_fuel_reflection_dimension=len(v))

def main():
    rows=[]
    for n in [3,4,6,8,10]:
        for q in [2,3,5]:
            for U,fuel,gap in [(0.,False,0.),(.5,False,0.),(.5,True,.25),(.5,True,.22)]:
                rows.append(test(n,q,U,fuel,gap))
    scaling=[]
    for n in [4,8,16,32,64,128,256,512]:
        for U in [.5,.05,1/n**1.5,1/n**2]:
            J=1/n
            scaling.append([n,U,float(math.exp(-n*math.log1p((U/(4*J))**2)))])
    return dict(rows=rows,scaling=scaling,physical=physical_control())
if __name__=='__main__':print(json.dumps(main(),indent=2))
