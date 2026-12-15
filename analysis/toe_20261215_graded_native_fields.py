"""Gauge-dressed CAR on actual octagon with a charge reservoir at root;
ternary Gauss admits odd triple creators in closed neutral sector.
"""
import numpy as np,json,itertools as it
from scipy.sparse import coo_matrix,eye,csr_matrix,diags
from toe_20261215_depth_and_exchange import graph
def main():
 E,M,adj,L=graph()
 def dfs(p):
    if len(p)==8:return p if any(b==p[0] for b,i in adj[p[-1]]) else None
    for b,i in adj[p[-1]]:
        if b not in p:
            q=dfs(p+[b])
            if q:return q
 cyc=dfs([0]);bg=sum(1<<i for i,v in enumerate(cyc) if v>=40)
 N=3;states=[]
 for n in range(256):
    charge=-(n.bit_count()-bg.bit_count())%N
    for f in range(N):
        z=f;es=[]
        for i in range(8):
            z=(z-((n>>i&1)-(bg>>i&1))-(charge if i==0 else 0))%N;es.append(z)
        assert z==f;states.append((n,charge,tuple(es)))
 ids={s:i for i,s in enumerate(states)};D=len(ids);I=eye(D,dtype=np.int64,format='csr')
 def create(v,fermion=True,alternate=False):
    us=[];vs=[];vals=[]
    for i,(n,r,es) in enumerate(states):
        if n>>v&1:continue
        e=list(es)
        if alternate:
            for j in range(v,8):e[j]=(e[j]-1)%N
        else:
            for j in range(v):e[j]=(e[j]+1)%N
        j=ids[n|(1<<v),(r-1)%N,tuple(e)]
        us.append(j);vs.append(i);vals.append((-1)**((n&((1<<v)-1)).bit_count()) if fermion else 1)
    return coo_matrix((vals,(us,vs)),shape=(D,D),dtype=np.int64).tocsr()
 def clean(X):X.eliminate_zeros();return X
 def eq(X,Y):return clean(X-Y).nnz==0
 W=coo_matrix((np.ones(D,dtype=int),([ids[n,r,tuple((x+1)%N for x in e)] for n,r,e in states],np.arange(D))),shape=(D,D)).tocsr()
 C=[create(v) for v in range(8)];B=[create(v,False) for v in range(8)]
 for v in range(8):
    assert eq(create(v,alternate=True),W.T@C[v])
    assert eq(C[v]@W,W@C[v])
 car=0;hc=0
 for u,v in it.product(range(8),repeat=2):
    assert eq(C[u]@C[v]+C[v]@C[u],csr_matrix((D,D),dtype=int))
    assert eq(C[u].T@C[v]+C[v]@C[u].T,I if u==v else csr_matrix((D,D),dtype=int));car+=2
    if u!=v:
        assert eq(B[u]@B[v],B[v]@B[u]) and clean(B[u]@B[v]+B[v]@B[u]).nnz>0;hc+=1
 # Full gauge-dressed number-conserving u(8) matrix-unit Lie algebra.
 J={(u,v):C[u]@C[v].T for u,v in it.product(range(8),repeat=2)};br=0
 Z=csr_matrix((D,D),dtype=int)
 for u,v,a,b in it.product(range(8),repeat=4):
    pred=(J[u,b] if v==a else Z)-(J[a,v] if b==u else Z)
    assert eq(J[u,v]@J[a,b]-J[a,b]@J[u,v],pred);br+=1
 # Closed mod-3 sector; triple of creators is neutral and odd, unlike integer U(1).
 Q=diags([int(r==0) for n,r,e in states],dtype=np.int64,format='csr')
 parity=diags([(-1)**n.bit_count() for n,r,e in states],dtype=np.int64,format='csr')
 assert clean(Q@C[0]@Q).nnz==0
 triple=C[0]@C[2]@C[4];alt=C[1]@C[3]@C[5]
 tripleQ=Q@triple@Q;assert tripleQ.nnz>0 and eq(parity@tripleQ,-tripleQ@parity)
 assert eq(Q@triple@alt@Q,-Q@alt@triple@Q)
 assert (Q@triple@alt@Q).nnz>0
 # A gauge-invariant odd operator is not an allowed parity-even observable;
 # Gauss law alone does not impose parity superselection.
 return {'octagon':cyc,'root_reservoir_physical_dim':D,'closed_Z3_dim':int(Q.diagonal().sum()),'CAR_identities':car,'hardcore_commuting_distinct_pairs':hc,'u8_bracket_identities':br,'alternate_path_equals_W_inverse':True,'closed_single_creator_nonzero_entries':int((Q@C[0]@Q).nnz),'closed_triple_creator_nonzero_entries':int(tripleQ.nnz),'closed_disjoint_triple_product_nonzero_entries':int((Q@triple@alt@Q).nnz),'closed_triple_is_odd':True,'closed_disjoint_triples_anticommute':True,'scope':'supplied fermionic algebra and compact Z3 Gauss with root reservoir; odd triple neutral only modulo 3, not integer U(1). No selection of CAR by gauge flux.'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
