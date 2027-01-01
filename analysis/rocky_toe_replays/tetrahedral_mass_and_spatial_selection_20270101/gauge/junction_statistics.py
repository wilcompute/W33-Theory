"""Fermionic exchange frustration on Gauss stars and actual light sectors.
No fitted couplings: every retained transition is a spin-half link flip.
"""
from pathlib import Path
import itertools as it, math,json
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from light_link import setup

def hop(n,u,v): # create at u, annihilate at v
    assert (n>>v)&1 and not((n>>u)&1)
    s=(-1)**((n&((1<<v)-1)).bit_count())
    n^=1<<v
    s*=(-1)**((n&((1<<u)-1)).bit_count())
    return n^(1<<u),s

def star(d,k):
    # vertex zero is the center. Variable leaf n_i=1-E_i (E bits).
    states=[sum(1<<j for j in S)for S in it.combinations(range(d+1),k)]
    index={n:i for i,n in enumerate(states)}
    H=np.zeros((len(states),len(states)),dtype=np.int64)
    for j,n in enumerate(states):
        for i in range(1,d+1):
            if ((n>>i)&1)==(n&1):continue
            u,v=(0,i)if(n>>i)&1 else(i,0)
            m,s=hop(n,u,v);H[index[m],j]=-s
    assert np.array_equal(H,H.T)
    # Signed contraction by (1,...,1) is simplicial boundary.
    # Build the two incidence blocks independently and compare.
    high=[sum(1<<j for j in S)for S in it.combinations(range(1,d+1),k)]
    low=[1+sum(1<<j for j in S)for S in it.combinations(range(1,d+1),k-1)]
    C=np.zeros((len(low),len(high)),dtype=int);il={n:i for i,n in enumerate(low)}
    for j,n in enumerate(high):
        S=[i for i in range(1,d+1)if(n>>i)&1]
        for r,i in enumerate(S):C[il[(n^(1<<i))|1],j]=(-1)**r
    assert np.array_equal(H[np.ix_([index[i]for i in low],[index[i]for i in high])],-C)
    assert np.array_equal(H@H@H,d*H)
    rank=math.comb(d-1,k-1);zero=len(states)-2*rank
    assert np.trace(H@H)==2*d*rank
    ev=np.linalg.eigvalsh(H)
    pred=[-math.sqrt(d)]*rank+[0.]*zero+[math.sqrt(d)]*rank
    assert np.max(np.abs(ev-np.array(pred)))<1e-9
    B=-abs(H)
    eb=np.linalg.eigvalsh(B)
    # Unsigned incidence of k vs k-1 subsets is biregular. Full analytic
    # spectrum, from Boolean inclusion (Johnson) operator decomposition.
    bp=[];cut=min(k-1,d-k)
    for j in range(cut+1):
        s=math.sqrt((k-j)*(d-k+1-j))
        mult=math.comb(d,j)-(math.comb(d,j-1)if j else 0)
        bp.extend([-s]*mult+[s]*mult)
    bp.extend([0.]*(len(states)-len(bp)))
    assert np.max(np.abs(eb-np.sort(bp)))<1e-9
    # First trace difference is at length six. Exact local exchanges:
    # choose 3 of d leaves and k-2 fixed occupied outside those leaves.
    motifs=6*math.comb(d,3)*math.comb(d-3,k-2)if d>=3 and 2<=k<=d-1 else 0
    dif=[]
    for n in (2,4,6):
        dif.append(int(np.trace(np.linalg.matrix_power(B,n))-np.trace(np.linalg.matrix_power(H,n))))
    assert dif==[0,0,4*motifs]
    return dict(spokes=d,light_charge=k,states=len(states),fermion_pair_each=rank,fermion_zero=zero,
                fermion_ground_over_t=-math.sqrt(d),hardcore_boson_ground_over_t=-math.sqrt(k*(d-k+1)),
                configuration_star_motifs=motifs,trace_difference_2_4_6=dif)

def graph_edges(shape):
    coords=list(it.product(*(range(n)for n in shape)));ix={v:i for i,v in enumerate(coords)}
    edges=[];inc=[[]for _ in coords]
    for u,p in enumerate(coords):
        for a in range(3):
            q=tuple(x+int(i==a)for i,x in enumerate(p))
            if q in ix:
                v=ix[q];e=len(edges);edges.append((u,v));inc[u].append((v,e,0));inc[v].append((u,e,1))
    return coords,edges,inc

def cubic(shape):
    H,P,configs,occs,j0,faces,static,meta=setup(shape)
    H=H.astype(np.int64);B=-abs(H)
    coords,edges,inc=graph_edges(shape)
    assert len(edges)==meta['links']
    motifs=0;per_state=Counter();per_vertex=[0]*len(coords);witness=None
    idx={s:i for i,s in enumerate(configs)}
    for s,n in zip(configs,occs):
        c=0;n=int(n)
        for u,I in enumerate(inc):
            good=[(v,e,rev)for v,e,rev in I if((n>>v)&1)+(((s>>e)&1)^rev)==1]
            for J in it.combinations(good,3):
                if ((n>>u)&1)+sum((n>>v)&1 for v,e,rev in J)==2:
                    c+=1;per_vertex[u]+=1
                    if witness is None:
                        # Construct one of the two six-hop loops directly.
                        local=dict((v,e)for v,e,r in J)
                        leafs=tuple(local)
                        path=[s];signs=[]
                        def extend(ss,nn,last):
                            if len(signs)==6:return ss==s and nn==n
                            for v,e,r in J:
                                st=ss^(1<<e)
                                if len(signs)<5 and st in path:continue
                                if len(signs)==5 and st!=s:continue
                                if st not in idx:continue
                                val=int(H[idx[st],idx[ss]])
                                if not val:continue
                                path.append(st);signs.append(val)
                                if extend(st,int(occs[idx[st]]),e):return True
                                signs.pop();path.pop()
                            return False
                        assert extend(s,n,None) and math.prod(signs)==-1
                        witness=dict(center=u,leaves=leafs,link_ids=tuple(local.values()),
                                     gauge_states=path,occupations=[int(occs[idx[ss]])for ss in path],hop_signs=signs)
        motifs+=c;per_state[c]+=1
    assert motifs%6==0
    # Exact sign-balance test: solve s_i s_j=-H_ij over +/-1.
    signs=np.zeros(len(configs),dtype=int);signs[0]=1;Q=[0];conflict=False
    while Q:
        i=Q.pop()
        for j,e in zip(H.indices[H.indptr[i]:H.indptr[i+1]],H.data[H.indptr[i]:H.indptr[i+1]]):
            desired=-int(e)*signs[i]
            if signs[j]==0:signs[j]=desired;Q.append(j)
            elif signs[j]!=desired:conflict=True
    assert np.count_nonzero(signs)==len(configs)
    assert conflict==bool(motifs) # these tested cubic sectors
    if not conflict:
        C=H.multiply(signs[:,None]).multiply(signs[None,:])
        assert (C-B).nnz==0
    # Tr H^(2m)=||H^m||_F^2, evaluated over exact sparse integers.
    A1,H1=B,H;trace=[]
    for n in range(1,4):
        if n>1:A1=A1@B;H1=H1@H
        a=int(A1.multiply(A1).sum());h=int(H1.multiply(H1).sum())
        trace.append(dict(order=2*n,boson=a,fermion=h,difference=a-h))
    assert [x['difference']for x in trace]==[0,0,4*motifs]
    v=np.sin(np.arange(H.shape[0])*.293+.23)
    ef=float(eigsh(H.astype(float),k=1,which='SA',v0=v,return_eigenvectors=False,tol=1e-11)[0])
    eb=float(eigsh(B.astype(float),k=1,which='SA',v0=v,return_eigenvectors=False,tol=1e-11)[0])
    assert ef>=eb-1e-8 and meta['kinetic_components']==1
    if motifs:assert ef>eb+1e-8
    print('box',shape,'motifs',motifs,'energy difference',ef-eb,flush=True)
    return dict(shape=shape,states=len(configs),physical_hops=H.nnz,active_three_spoke_motifs=motifs,
                negative_six_cycles=motifs//6,negative_oriented_six_walks=2*motifs,
                trace_census=trace,motifs_by_configuration={str(k):v for k,v in sorted(per_state.items())},
                motifs_by_vertex=per_vertex,negative_exchange_witness=witness,stoquastic_by_configuration_rephasing=not conflict,
                fermion_ground_over_t=ef,hardcore_boson_ground_over_t=eb,
                strict_statistics_energy_cost_over_t=ef-eb)

def main():
    rows=[star(d,k)for d in range(2,9)for k in range(1,d+1)]
    data=dict(scope='exact leading native light-carrier spin-1/2 Gauss hopping, not full native mixed higher orders',
              star=rows,cubic=[cubic(s)for s in ((2,2,2),(3,2,2))])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS',len(rows),'stars,',[(x['states'],x['negative_six_cycles'],x['strict_statistics_energy_cost_over_t'])for x in data['cubic']])
if __name__=='__main__':main()
