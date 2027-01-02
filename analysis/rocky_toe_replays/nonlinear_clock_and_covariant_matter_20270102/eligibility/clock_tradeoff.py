"""Arrangement-graph comparison and local rank-preserving exchange controls."""
import itertools as it, json, math, pathlib
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

def local_graph(n):
    triples=list(it.permutations(range(n),3)); ix={v:i for i,v in enumerate(triples)}
    x=[];y=[]; internal_edges=[]; loads={}
    for k,v in enumerate(triples):
        for i in range(3):
            for c in set(range(n))-set(v):
                w=list(v);w[i]=c; x.append(k);y.append(ix[tuple(w)])
        for i,j in it.combinations(range(3),2):
            w=list(v);w[i],w[j]=w[j],w[i];internal_edges.append((k,ix[tuple(w)]))
            for c in set(range(n))-set(v):
                w=list(v)
                for pos,val in ((i,c),(j,v[i]),(i,v[j])):
                    prev=ix[tuple(w)];w[pos]=val;new=ix[tuple(w)]
                    loads[prev,new]=loads.get((prev,new),0)+1
                assert w[i]==v[j] and w[j]==v[i]
    assert max(loads.values())<=6
    A=coo_matrix((np.ones(len(x)),(x,y)),shape=(len(ix),)*2).tocsr()
    B=coo_matrix((np.ones(len(internal_edges)),tuple(zip(*internal_edges))),shape=A.shape).tocsr()
    L=diags(np.asarray(A.sum(1)).ravel())-A
    Lfull=L+diags(np.asarray(B.sum(1)).ravel())-B
    def gap(L):
        if L.shape[0]<10: return float(np.linalg.eigvalsh(L.toarray())[1])
        return float(sorted(eigsh(L,k=3,which='SM',return_eigenvectors=False))[1])
    g,gf=gap(L),gap(Lfull)
    bound=n/(1+18/(n-3))
    assert abs(gf-n)<1e-7 and g>=bound-1e-8
    return {'N':n,'vertices':len(ix),'external_gap':g,'full_gap':gf,'gap_bound':bound,'max_directed_edge_path_load':max(loads.values()),'path_count':sum(loads.values())//3}

def tag_control(n):
    perms=list(it.permutations(range(n)));ix={v:i for i,v in enumerate(perms)}
    # Path edges (local nearest-neighbor transpositions)
    x=[];y=[]
    for k,v in enumerate(perms):
        for i in range(n-1):
            w=list(v); w[i],w[i+1]=w[i+1],w[i]
            x.append(k); y.append(ix[tuple(w)])
    L=diags(np.full(len(ix),float(n-1)))-coo_matrix((np.ones(len(x)),(x,y)),shape=(len(ix),)*2).tocsr()
    G=diags([1.]+[2.]*(n-2)+[1.])-diags([np.ones(n-1)]*2,[-1,1])
    # The tag embedding is exact for every basis vector, not just matching spectra.
    T=coo_matrix((np.ones(len(ix)),(np.arange(len(ix)),[v.index(0) for v in perms])),shape=(len(ix),n)).tocsr()
    assert (L@T-T@G).nnz==0
    gp=float(sorted(eigsh(L,k=2,which='SM',return_eigenvectors=False))[1])
    gg=2*(1-math.cos(math.pi/n))
    assert abs(gp-gg)<1e-8
    return {'N':n,'permutation_states':len(ix),'exact_tag_identities':len(ix)*n,'gap':gp,'analytic':gg}

def vacancy_mediator():
    # local token positions a,b,0 (0=vacancy), with vacancies moving along a triangle
    configs=list(it.permutations([0,1,2])); ix={v:i for i,v in enumerate(configs)}
    adj=np.zeros((6,6))
    for k,v in enumerate(configs):
        z=v.index(0)
        for j in range(3):
            if j==z:continue
            w=list(v);w[z],w[j]=w[j],w[z];adj[k,ix[tuple(w)]]=1
    assert np.all(adj.sum(1)==2)
    assert np.max(np.abs(adj-adj.T))==0
    assert all(sorted(v)==[0,1,2] for v in configs)
    results=[]
    for t in [.05,.1,.2,1.]:
        for D in [0.,1.,10.,100.]:
            H=t*(2*np.eye(6)-adj)+D*np.diag([v[2]!=0 for v in configs])
            E,V=np.linalg.eigh(H)
            eplus=(D+3*t-math.sqrt((D-t)**2+8*t*t))/2
            eminus=(D+5*t-math.sqrt((D+t)**2+8*t*t))/2
            assert abs(E[0]-eplus)<2e-12 and abs(E[1]-eminus)<2e-12
            p_buffer=float(sum(abs(V[k,0])**2 for k,v in enumerate(configs) if v[2]!=0))
            results.append({'hop':t,'buffer_penalty':D,'gap':float(E[1]-E[0]),'analytic':eminus-eplus,'leading_gap':4*t**3/D**2 if D else None,'buffer_weight':p_buffer})
    return results

def main():
    out={'vacancy_mediator':vacancy_mediator(),'arrangement_graph':[local_graph(n) for n in [6,9,12,18,24]],'tag_path':[tag_control(n) for n in [3,6,7]],'uniform_defect_density':[{'N':n,'mean':(1-3/n)**(n//3),'asymptotic':math.exp(-1)} for n in [6,12,30,99,999,9999]],'rescaling_examples':[{'alpha':alpha,'N':n,'second_order_gap':3*(.05*n**(-alpha))**2*(n-3),'rank_density_error_bound':min(1,math.sqrt(18/(.05*n**(-alpha)*n/(1+18/(n-3)))))} for alpha in [0,.5,.75,1] for n in [30,300,30000,3000000]]}
    # independent uniform triples average at N6
    ts=list(it.permutations(range(6),3));d=sum(6-len(set(a+b)) for a,b in it.product(ts,repeat=2))/len(ts)**2/6
    assert abs(d-.25)<1e-14
    out['enumerated_mean_N6']=d
    pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
