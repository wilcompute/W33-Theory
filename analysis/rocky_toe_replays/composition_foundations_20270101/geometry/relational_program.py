"""Matching program state overlap and graph-dependent unitary capacity."""
import numpy as np,itertools as it,math,json
from pathlib import Path
def matchings(V):
    if not V:yield ();return
    u=V[0]
    for j in range(1,len(V)):
        v=V[j]
        for m in matchings(V[1:j]+V[j+1:]):
            yield ((u,v),)+m

def loop_count(N,A,B):
    parent=list(range(N))
    def find(u):
        while parent[u]!=u:u=parent[u]
        return u
    for u,v in A+B:parent[find(u)]=find(v)
    return len({find(u) for u in range(N)})

def program_state(N,d,A):
    v=np.zeros(d**N)
    # All amplitudes positive; vertices sharing a matching edge carry same symbol.
    for lab in it.product(range(d),repeat=N//2):
        word=[0]*N
        for x,(i,j) in zip(lab,A):word[i]=word[j]=x
        v[np.ravel_multi_index(tuple(word),(d,)*N)]=d**(-N/4)
    return v

def partner(N,A):
    p=np.zeros(N,int)
    for i,j in A:p[i]=j;p[j]=i
    return p

def run():
    rows=[]
    for N,d in [(4,2),(6,2),(8,2),(4,3),(6,3)]:
        A=list(matchings(tuple(range(N))));V=np.array([program_state(N,d,a) for a in A])
        G=V@V.T;err=0.;maxover=0.;checks=0;rewires=0
        for i,j in it.combinations(range(len(A)),2):
            c=loop_count(N,A[i],A[j]);expected=d**(c-N/2)
            err=max(err,abs(G[i,j]-expected));maxover=max(maxover,G[i,j]);checks+=1
            # for any distinct graphs choose a one-hot input whose partner differs.
            Pi=partner(N,A[i]);Pj=partner(N,A[j]);idx=np.flatnonzero(Pi!=Pj)
            assert len(idx)>0
            assert np.dot(np.eye(N)[Pi[idx[0]]],np.eye(N)[Pj[idx[0]]])==0
            if c==N//2-1:rewires+=1
        assert err<1e-12
        rank=int(np.linalg.matrix_rank(G,tol=1e-9))
        # Exact count (N-1)!! independent of local dimension
        count=math.prod(range(1,N,2));assert count==len(A)
        rows.append(dict(ports=N,dimension=d,matchings=count,overlap_checks=checks,local_rewires=rewires,maximum_distinct_overlap=float(maxover),max_overlap_error=err,gram_rank_numeric=rank,
                         minimum_approximate_max_output_trace_error=(1-math.sqrt(1-1/d**2))/2))
    crows=[]
    for N in (4,8,16,32,64,128,256,1024):
        bits=sum(math.log2(i) for i in range(1,N,2))
        crows.append(dict(ports=N,orthogonal_program_bits=bits,bits_per_port=bits/N,ceil_global_qubits=math.ceil(bits)))
    return dict(exact_matching_overlap_controls=rows,orthogonal_labeled_matching_program_capacity=crows)

if __name__=='__main__':
    out=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',sum(r['overlap_checks'] for r in out['exact_matching_overlap_controls']))
