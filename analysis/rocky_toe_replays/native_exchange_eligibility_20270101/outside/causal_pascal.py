"""Exact causal stabilizer-comb census (odd prime q), rank/memory recurrence."""
import itertools as it
from pathlib import Path
from fractions import Fraction
from collections import Counter
import numpy as np
import json

def rank(A,q):
    A=np.array(A,dtype=np.int64).copy()%q
    if not A.size:return 0
    A=A.reshape(A.shape[0],-1);r=0
    for j in range(A.shape[1]):
        loc=np.flatnonzero(A[r:,j])
        if not len(loc):continue
        i=r+loc[0];A[[r,i]]=A[[i,r]]
        A[r]=A[r]*pow(int(A[r,j]),-1,q)%q
        for i in range(A.shape[0]):
            if i!=r:A[i]=(A[i]-A[i,j]*A[r])%q
        r+=1
        if r==A.shape[0]:break
    return r

def symp(a,b,q):
    return (a[...,::2]*b[...,1::2]-a[...,1::2]*b[...,::2]).sum(axis=-1)%q

def points(d,q):
    return np.array(list(it.product(range(q),repeat=d)),dtype=np.int64).reshape(q**d,d)

def i_count(s,q):
    return q*(q*q-1) if s else q*q+q*(q*q-1)

def formula_memory(d,q):
    """Count extension graphs by (rank addition,e,c) with fixed past quotient dim d."""
    C=Counter({(0,0,0):1})
    C[(1,0,0)]=(q+1)*q*q
    C[(1,0,1)]=(q+1)*(q**d-1)*q*q
    I=i_count(1,q);I0=i_count(0,q)
    C[(2,0,0)]=I
    C[(2,0,1)]=(q**d-1)*(q+1)*I
    if d:
        C[(2,0,2)]=(q**d-1)*(q**(d-1)-q)*I
        C[(2,1,0)]=(q**d-1)*q**(d-1)*(I0+(q-2)*I)
    return Counter({k:v for k,v in C.items()if v})

def brute_memory(d,q):
    P=points(d,q);I=points(2,q);C=Counter({(0,0,0):1})
    for a in P:
        C[(1,0,int(bool(np.any(a))))] += (q+1)*len(I)
    for a in P:
        vals=symp(a,P,q)
        if np.any(a):
            span=np.any(np.all(P[:,None,:]==(np.arange(q)[:,None]*a)[None,:,:]%q,axis=-1),axis=1)
            j=np.where(span,1,2)
        else:j=np.where(np.any(P,axis=1),1,0)
        # Independently enumerate the input pair counts rather than substituting formula.
        B=symp(I[:,None,:],I[None,:,:],q)
        for t in range(q):
            count=int(np.count_nonzero(B==(-1-t)%q));e=int(t!=0)
            for r in range(3):
                C[(2,e,r-2*e)]+=int(np.count_nonzero((j==r)&(vals==t)))*count
    return Counter({k:v for k,v in C.items()if v})

def bidirectional_memory(d,u,q):
    """S_prev quotient uses first u coordinates for image of allowed past A-only subspace.
    Reverse causality iff K intersects that image trivially.
    """
    P=points(d,q);I=points(2,q);C=Counter({(0,0,0):1})
    Pq=P[:,u:]
    for a in P:
        j=int(bool(np.any(a)));jQ=int(bool(np.any(a[u:])))
        if j==jQ:C[(1,0,j)]+=(q+1)*len(I)
    B=symp(I[:,None,:],I[None,:,:],q)
    for a in P:
        vals=symp(a,P,q)
        def ranks(a,P):
            if np.any(a):
                span=np.any(np.all(P[:,None,:]==(np.arange(q)[:,None]*a)[None,:,:]%q,axis=-1),axis=1)
                return np.where(span,1,2)
            return np.where(np.any(P,axis=1),1,0)
        j=ranks(a,P);jQ=ranks(a[u:],Pq)
        for t in range(q):
            count=int(np.count_nonzero(B==(-1-t)%q));e=int(t!=0)
            for r in range(3):
                C[(2,e,r-2*e)]+=int(np.count_nonzero((j==r)&(j==jQ)&(vals==t)))*count
    return Counter({k:v for k,v in C.items()if v})

def two_bidirectional(q):
    # k=0: quotient contains symplectic past input plane.
    # k=1: output-only ray has entire quotient as input image,
    # correlated ray has isotropic input-image line.
    # k=2: no quotient.
    ds=[(0,4,2,1),(1,2,2,q+1),(1,2,1,(q+1)*(q*q-1)),(2,0,0,q*(q*q-1))]
    C=Counter();signed=Counter()
    for k,d,u,num in ds:
        for (r,e,c),v in bidirectional_memory(d,u,q).items():
            C[e,c]+=num*v;signed[e,c]+=num*v*q**(k+r)
    return [dict(e=e,c=c,supports=C[e,c],signed_projectors=signed[e,c])for e,c in sorted(C)]

def causal_rows(q,n):
    # rank-indexed supports by depth; phase factor q^rank applied after.
    rows=[[1]]
    for j in range(n):
        old=rows[-1];a=[0]*(2*(j+1)+1)
        for k,c in enumerate(old):
            D=4*j-2*k+2
            a[k]+=c
            a[k+1]+=c*(q+1)*q**D
            a[k+2]+=c*(q**D-1)*q**(D-1)
        rows.append(a)
        assert a[-1]==(q*(q*q-1))**(j+1)
    return rows

def all_isotropic(q,n,k):
    out=Fraction(1)
    for i in range(k):out*=Fraction(q**(4*n-i)-q**i,q**k-q**i)
    assert out.denominator==1
    return out.numerator

def rref_planes(n,q):
    for p in it.combinations(range(n),2):
        variables=[(i,j)for i in range(2)for j in range(p[i]+1,n)if j not in p]
        for values in it.product(range(q),repeat=len(variables)):
            M=np.zeros((2,n),dtype=int)
            for i,j in enumerate(p):M[i,j]=1
            for (i,j),v in zip(variables,values):M[i,j]=v
            yield M

def one_slot_actual(q):
    # direct projective ray + RREF-plane enumeration on W(3,q).
    P=points(4,q);rays=[v for v in P if np.any(v) and v[np.flatnonzero(v)[0]]==1]
    planes=[M for M in rref_planes(4,q)if symp(M[0],M[1],q)==0]
    causal_points=[v for v in rays if np.any(v[2:])]
    causal_planes=[M for M in planes if rank(M[:,2:],q)==2]
    return {'rays':len(rays),'lagrangian_lines':len(planes),'causal_rays':len(causal_points),'causal_lines':len(causal_planes)}

def two_memory(q):
    prev=causal_rows(q,1)[1];out=Counter();signed=Counter();by_rank=Counter()
    for k,num in enumerate(prev):
        d=4-2*k
        expected=formula_memory(d,q)
        actual=brute_memory(d,q)
        assert expected==actual,(q,d,expected,actual)
        for (r,e,c),v in expected.items():
            out[e,c]+=num*v
            signed[e,c]+=num*v*q**(k+r)
            by_rank[k+r]+=num*v
    row=causal_rows(q,2)[2]
    assert [by_rank[k]for k in range(5)]==row
    assert out[(0,0)]==sum(prev)**2
    return [dict(e=e,c=c,min_retained_dimension=q**(e+c),supports=out[e,c],signed_projectors=signed[e,c])for e,c in sorted(out)]

def test_bounds(q,rows):
    for n,a in enumerate(rows):
        for k,x in enumerate(a):
            exponent=4*n*k-2*k*k-2*(k%2)
            assert x>=q**exponent
            assert x<=q**(exponent+4*n)*3**n
        assert all(a[k]<=all_isotropic(q,n,k) for k in range(len(a)))

# exact Gram checks on actual Weyl matrices for representatives of all memory types
def weyl(v,q=3):
    omega=np.exp(2j*np.pi/q); X=np.roll(np.eye(q,dtype=complex),1,axis=0);Z=np.diag(omega**np.arange(q))
    W=np.array([[1]],complex)
    for x,z in np.array(v).reshape(-1,2):
        W=np.kron(W,omega**(pow(2,-1,q)*int(x)*int(z)%q)*np.linalg.matrix_power(X,int(x))@np.linalg.matrix_power(Z,int(z)))
    return W

def partial(rho,keep,n,q=3):
    keep=sorted(keep);other=[i for i in range(n) if i not in keep];order=keep+other
    a=q**len(keep);b=q**len(other)
    M=rho.reshape([q]*(2*n)).transpose(order+[i+n for i in order]).reshape(a,b,a,b)
    return np.trace(M,axis1=1,axis2=3)

def entropy(rho,q=3):
    e=np.linalg.eigvalsh(rho);e=e[e>1e-10]
    return float(-sum(e*np.log(e))/np.log(q))

def matrices():
    q=3;e=np.eye(8,dtype=int);rep={
      (0,0):[e[0]+e[2], e[1]-e[3], e[4]+e[6],e[5]-e[7]],
      (0,1):[e[1]+e[7]],
      (0,2):[e[1]+e[4]+e[6],e[3]+e[5]-e[7]],
      (1,0):[e[0]+e[6],e[1]-e[7]],
    }
    rows=[]
    for (eb,cb),G in rep.items():
        G=np.array(G)%q;k=len(G)
        assert rank(G,q)==k
        assert not np.any(symp(G[:,None,:],G[None,:,:],q))
        V=points(k,q)@G%q
        rho=sum((weyl(v,q)for v in V))/q**4
        assert np.max(abs(rho-rho.conj().T))<1e-12
        ev=np.linalg.eigvalsh(rho)
        assert ev.min()>-1e-12
        assert np.max(abs(ev[ev>1e-10]-q**(k-4)))<1e-12
        past=partial(rho,[0,1],4);future=partial(rho,[2,3],4)
        assert np.max(abs(partial(rho,[0,1,2],4)-np.kron(past,np.eye(q)/q)))<1e-12
        assert np.max(abs(partial(past,[0],2)-np.eye(q)/q))<1e-12
        assert np.max(abs(partial(rho,[0,2],4)-np.eye(q*q)/(q*q)))<1e-12
        mi=entropy(past)+entropy(future)-entropy(rho)
        pt=rho.reshape([q]*8).transpose(4,5,2,3,0,1,6,7).reshape(q**4,q**4)
        negativity=np.sum(abs(np.linalg.eigvalsh(pt)))
        assert abs(mi-2*eb-cb)<1e-10
        assert abs(negativity-q**eb)<1e-10
        rows.append(dict(e=eb,c=cb,rank=k,stabilizer=G.tolist(),mutual_information_trits=mi,partial_transpose_trace_norm=float(negativity),min_eigenvalue=float(ev[0])))
    # Transpose temporal ordering; use a CNOT in the impossible backward direction,
    # quantum channel valid globally but violates the earlier marginal.
    # more straightforward SWAP: two cross-slot Bell pairs, forward and backward.
    G=np.array([e[0]+e[6],e[1]-e[7],e[4]+e[2],e[5]-e[3]])%q
    rho=sum((weyl(v,q)for v in points(4,q)@G%q))/q**4
    assert np.max(abs(partial(rho,[0,2],4)-np.eye(q*q)/(q*q)))<1e-12
    bad=partial(rho,[0,1,2],4)-np.kron(partial(rho,[0,1],4),np.eye(q)/q)
    distance=float(np.sum(abs(np.linalg.eigvalsh(bad)))/2)
    assert abs(distance-(1-1/q**2))<1e-12
    # A highly entangled but two-way non-signalling memory process.
    G=np.array([e[2]+e[6],e[3]-e[7]])%q
    rho=sum((weyl(v,q)for v in points(2,q)@G%q))/q**4
    assert np.max(abs(partial(rho,[0,1,2],4)-np.kron(partial(rho,[0,1],4),np.eye(q)/q)))<1e-12
    # Trace early output B1 -> I_A1 tensor future state.
    revres=np.max(abs(partial(rho,[0,2,3],4)-np.kron(np.eye(q)/q,partial(rho,[2,3],4))))
    assert revres<1e-12
    pt=rho.reshape([q]*8).transpose(4,5,2,3,0,1,6,7).reshape(q**4,q**4)
    assert abs(np.sum(abs(np.linalg.eigvalsh(pt)))-q)<1e-12
    return rows, distance, float(revres)

def main():
    data={}
    for q in [3,5,7]:
        rows=causal_rows(q,12);test_bounds(q,rows)
        a=one_slot_actual(q);assert a['causal_rays']==rows[1][1]and a['causal_lines']==rows[1][2]
        b=two_memory(q)
        data[str(q)]={'one_slot_geometry':a,'two_slot_memory':b,'both_causal_orders':two_bidirectional(q),'rank_rows_depth_0_to_12':rows,
          'signed_counts':[sum(x*q**k for k,x in enumerate(a))for a in rows],
          'max_rank_count':rows[-1][-1],'all_isotropic_rank_rows_depth_0_to_12':[[all_isotropic(q,n,k)for k in range(2*n+1)]for n in range(13)]}
    # All-depth q=3 large recurrence without floating arithmetic.
    rows=causal_rows(3,100);test_bounds(3,rows)
    summary=[]
    for n in [10,20,40,60,100]:
        a=rows[n];mx=max(a);k=a.index(mx);tot=sum(a)
        from math import log
        summary.append(dict(depth=n,modal_rank=k,rank_ratio=k/n,log3_support_count_over_n_squared=log(tot,3)/n**2,prob_rank_within_ceil_sqrt_n=float(Fraction(sum(x for k,x in enumerate(a) if abs(k-n)<=int(np.ceil(np.sqrt(n)))),tot))))
    reps,distance,nonsig=matrices()
    out={'prime_censuses':data,'depth_controls':summary,'native_81D_Choi_controls':reps,'backward_SWAP_causality_trace_distance':distance,'nonsignalling_EPR_reverse_causality_residual':nonsig,
         'conditions':'normalized stabilizer-projector Choi states, fixed input-output order; no externally retained free classical seed; odd prime q'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('W33',data['3']['one_slot_geometry'],'two-slot',data['3']['two_slot_memory'])
    print('both orders',data['3']['both_causal_orders']); print('depth',summary[-1],'backward SWAP failure',distance)

if __name__=='__main__':main()
