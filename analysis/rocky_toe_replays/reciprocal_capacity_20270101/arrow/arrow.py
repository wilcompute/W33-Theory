"""Autonomous gauge-copy cascade, Ferrers histories and free-fermion clock."""
import functools,itertools,json,math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm

def shapes(n,l):
    return [tuple(reversed(x)) for x in itertools.combinations_with_replacement(range(n+1),l)]

@functools.lru_cache(None)
def gaussian(n,l):
    if n==0 or l==0:return (1,)
    a=gaussian(n-1,l);b=gaussian(n,l-1)
    out=[0]*(n*l+1)
    for i,x in enumerate(a):out[i]+=x
    for i,x in enumerate(b):out[n+i]+=x
    return tuple(out)

def fields(n,shape,s):
    """Rows: (source, plus receiver, minus receiver); each ring=(x,field)."""
    out=[]
    for j in shape:
        pair=[(j%n,(0,)*j+(1,)*(n-j)),(0,(0,)*n),(0,(0,)*n)]
        pair[s]=(j%n,(1,)*j+(0,)*(n-j))
        out.append(tuple(pair))
    return tuple(out)

def gauss(n,q,state):
    for row in state:
        for r,(x,e) in enumerate(row):
            c=-1 if r==0 else 1
            assert all((e[i-1]-e[i]-c*(int(i==x)-int(i==0)))%q==0 for i in range(n))

def neighbors(n,l,state,seed,J):
    """Use only actual nearby electric-link eligibility, no hidden history indices."""
    for i in range(l):
        row=state[i]
        for s in (1,2):
            x,e=row[0];y,f=row[s]
            if x!=y:continue
            for d in (1,-1):
                link=x if d==1 else (x-1)%n
                # parent mark must already exist; child must not yet have it.
                parent=int(s==seed) if i==0 else state[i-1][s][1][link]
                child=0 if i==l-1 else state[i+1][s][1][link]
                if parent!=1 or child!=0:continue
                if (e[link],f[link])!=((1,0) if d==1 else (0,1)):continue
                ee=list(e);ff=list(f)
                ee[link],ff[link]=ff[link],ee[link]
                nxt=list(state);r=list(row)
                r[0]=((x+d)%n,tuple(ee));r[s]=((x+d)%n,tuple(ff));nxt[i]=tuple(r)
                # In fixed row i, physical longitudinal link determines weight.
                p=link+l-1-i;K=n+l
                w=J*math.sqrt((p+1)*(K-1-p))
                yield tuple(nxt),w

def verify_graph(n,l,q,seed=1):
    js=shapes(n,l);idx={v:i for i,v in enumerate(js)}
    shape_states=[fields(n,v,seed) for v in js]
    physidx={v:i for i,v in enumerate(shape_states)}
    assert len(physidx)==len(js)==math.comb(n+l,l)
    ii=[];jj=[];ww=[];K=n+l;J=1/(K-1)
    for i,(j,state) in enumerate(zip(js,shape_states)):
        gauss(n,q,state)
        # All rails across each row retain exactly N unit marks.
        assert all(sum(sum(e) for x,e in row)==n for row in state)
        actual={}
        for v,h in neighbors(n,l,state,seed,J):
            k=physidx[v];assert k not in actual
            assert sum(sum(sum(e) for x,e in row) for row in v)==n*l
            actual[k]=h
            ii.append(i);jj.append(k);ww.append(h)
        expected={}
        for r in range(l):
            for d in (1,-1):
                k=list(j);k[r]+=d;k=tuple(k)
                if k not in idx:continue
                p=min(j[r],k[r])+l-1-r
                expected[idx[k]]=J*math.sqrt((p+1)*(K-1-p))
        assert actual==expected
    A=coo_matrix((ww,(ii,jj)),shape=(len(js),len(js))).tocsr()
    assert not (A-A.T).nnz
    rank=np.array([sum(j) for j in js])
    assert tuple(np.bincount(rank,minlength=n*l+1))==gaussian(n,l)
    return A,js,rank,idx

def histories(n,l,js,idx):
    # Exact integer shortest histories in every Ferrers shape.
    count={}
    for j in sorted(js,key=sum):
        r=sum(j)
        h=1
        for i,a in enumerate(j):
            for v in range(a):
                h*=a-v+sum(1 for b in j[i+1:] if b>v)
        val=math.factorial(r)//h
        assert math.factorial(r)%h==0
        computed=1 if r==0 else 0
        if r:
            for i in range(l):
                k=list(j);k[i]-=1
                computed+=count.get(tuple(k),0)
        assert computed==val
        count[j]=val
    rows=[]
    for i in range(1,l+1):
        for a in range(1,n+1):
            j=(a,)*i+(0,)*(l-i)
            m=i*a
            f=math.factorial(m)*math.prod(math.factorial(r) for r in range(i))//math.prod(math.factorial(a+r) for r in range(i))
            assert count[j]==f
            if i==2:assert f==math.comb(2*a,a)//(a+1)
            assert min(sum(k) for k in js if k[i-1]>=a)==m
            # Exact leading amplitude |A(t)|/t^m calculated in log space.
            J=1/(n+l-1)
            logc=(math.log(f)-math.lgamma(m+1)+sum(math.log(J)+.5*(math.log(v+l-u)+math.log(n+u-v)) for u in range(i) for v in range(a)))
            rows.append(dict(row=i,link=a-1,first_amplitude_power=m,first_probability_power=2*m,shortest_histories=str(f),log_leading_probability_coefficient=2*logc))
    return dict(checked_shapes=len(js),all_complete_histories=str(count[(n,)*l]),local_onsets=rows)

def simulate(n,l,q):
    A,js,ranks,idx=verify_graph(n,l,q,1)
    B,_,_,_=verify_graph(n,l,q,2)
    assert not (A-B).nnz
    D=len(js);K=n+l;J=1/(K-1);T=math.pi/(2*J)
    v=np.zeros(D,complex);v[idx[(0,)*l]]=1.
    filled=idx[(n,)*l]
    ts=np.linspace(0,2*T,13)
    states=expm_multiply(-1j*A,v,start=0,stop=2*T,num=len(ts))
    max_rank=0.;max_slater=0.;max_local=0.;max_odd=0.
    p=np.diag(J*np.sqrt(np.arange(1,K)*np.arange(K-1,0,-1)),1);p=p+p.T
    for ti,t in enumerate(ts):
        P=abs(states[ti])**2;actual=np.bincount(ranks,P,minlength=n*l+1)
        z=np.sin(J*t)**2;theory=np.array([math.comb(n*l,k)*z**k*(1-z)**(n*l-k) for k in range(n*l+1)])
        max_rank=max(max_rank,float(max(abs(actual-theory))))
        W=expm(-1j*t*p)[:,:l]
        F=W@W.conj().T
        # Direct wedge amplitudes for every small configuration, deterministic subset for large.
        isamp=np.unique(np.linspace(0,D-1,min(D,128),dtype=int))
        for i in isamp:
            x=sorted(j+l-1-k for k,j in enumerate(js[i]))
            a=np.linalg.det(W[x,:])
            max_slater=max(max_slater,float(abs(a-states[ti,i])))
        for m in range(1,l+1):
            # j_m=N iff top m one-particle orbitals are occupied.
            a=sum(P[i] for i,j in enumerate(js) if j[m-1]==n)
            b=np.linalg.det(F[K-m:,K-m:]).real
            max_local=max(max_local,float(abs(a-b)))
    # Return and completed-copy amplitudes, independent of supplied common E_T phase.
    err=float(abs(states[6,filled]-(-1j)**(n*l)))
    ret=float(abs(states[-1,idx[(0,)*l]]-(-1)**(n*l)))
    assert max(max_rank,max_slater,max_local,err,ret)<2e-9
    z=0.99
    width=math.acos(z**(1/(2*n*l)))/J
    return dict(histories=histories(n,l,js,idx),n=n,l=l,q=q,dimension=D,directed_exchange_count=int(A.nnz)*2,N_times_L=n*l,
                physical_Gauss_config_checks=2*D*3*l*n,
                T=T,max_binomial_residual=max_rank,max_slater_residual=max_slater,
                maximal_copy_completion_residual=max_local,endpoint_amplitude_residual=err,return_amplitude_residual=ret,
                exact_gaussian_polynomial=list(gaussian(n,l)),complete_99_probability_halfwidth=width,
                relative_complete_99_probability_halfwidth=width/T,
                mean_progress_at_half_T=float(np.dot(ranks,abs(states[3])**2)),
                std_progress_at_half_T=float(np.sqrt(np.dot((ranks-n*l/2)**2,abs(states[3])**2))),
                max_physical_pair_hop=float(max(A.data,default=0.)))

def main():
    rows=[]
    for n,l in [(3,1),(3,2),(3,3),(4,2),(4,3),(5,4),(6,4),(8,5),(8,6),(10,6),(12,5)]:
        for q in ([2,3,5] if n*l<=24 else [2,3]):
            rows.append(simulate(n,l,q))
    # Six-record local distinguishability/redundancy bound in a binary fixed-energy winding sector.
    # Complementary patterns attain the maximal Hamming distance.
    caps=[]
    for R in range(2,15):
        for M in range(R+1):
            words=[sum(1<<i for i in s) for s in itertools.combinations(range(R),M)]
            a=words[0]
            d=max((a^b).bit_count() for b in words)
            assert d==2*min(M,R-M)
            caps.append(dict(R=R,M=M,basis_size=len(words),max_perfect_single_rail_records=d))
    return dict(rows=rows,redundancy=caps)
if __name__=='__main__':print(json.dumps(main(),indent=2))
