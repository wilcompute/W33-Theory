"""Sparse certificates for the Albert norm and its symmetry gap. Run from this directory."""
from exceptional_actions import *
from collections import Counter,defaultdict
def actions():
    for row in json.load(open('jordan_verify.json')):
        m=np.array(row['signed_permutations'])
        yield np.sign(m)[:,:,None]*np.eye(27,dtype=int)[abs(m)-1]
def product():
    B=np.zeros((27,3,3,8),int)
    for i in range(3):B[i,i,i,0]=1
    for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
        for l in range(8):
            B[3+8*k+l,i,j,l]=1
            B[3+8*k+l,j,i,l]=1 if l==0 else -1
    E=np.eye(8,dtype=int)
    P=np.array([[octmul(a,b) for b in E] for a in E])
    Q=np.einsum('aiju,bjkv,uvt->abikt',B,B,P,optimize=True)
    Y=B.reshape(27,-1)
    J=((Q+Q.swapaxes(0,1)).reshape(-1,72)@Y.T//(Y*Y).sum(1)).reshape(27,27,27)
    N={(0,1,2):1}
    for d in range(3):
        for i in range(19-8*d,27-8*d):N[d,i,i]=-1
    for a,b,c in zip(*P.nonzero()):N[3+int(a),11+int(c),19+int(b)]=2*int(P[a,b,c])
    return J,N
def rank(rows,p=1009):
    base={}
    for row in rows:
        r={k:int(v)%p for k,v in row.items() if v%p}
        while r:
            j=min(r)
            if j not in base:
                t=pow(r[j],-1,p);base[j]={k:v*t%p for k,v in r.items()};break
            t=r[j]
            for k,v in base[j].items():
                a=(r.get(k,0)-t*v)%p
                if a:r[k]=a
                else:r.pop(k,None)
    return len(base)
def deriv(N):
    # coefficient constraints on an arbitrary row generator x -> xA
    eq=defaultdict(Counter)
    for m,v in N.items():
        for i,j in enumerate(m):
            for k in range(27):
                key=tuple(sorted(m[:i]+(k,)+m[i+1:]))
                eq[key][27*k+j]+=v
    return eq
def generators(J):
    return [J[0]-J[1],J[1]-J[2],*J[3:]]
def sparse(A):return {int(i):int(A.flat[i]) for i in np.flatnonzero(A)}
def cubic_eq(A,mons):
    rows=defaultdict(Counter)
    for k,m in enumerate(mons):
        for i,j in enumerate(m):
            for a in np.flatnonzero(A[:,j]):
                rows[tuple(sorted(m[:i]+(int(a),)+m[i+1:]))][k]+=int(A[a,j])
    return rows.values()
def main():
    J,N=product();eq=deriv(N);L=generators(J)
    D=[a@b-b@a for a,b in itertools.combinations(L,2)]
    assert rank(eq.values())==729-78 and rank(map(sparse,D))==52 and rank(map(sparse,L+D))==78
    for A in L+D:
        v=A.ravel()
        assert all(sum(v[i]*c for i,c in row.items())==0 for row in eq.values())
    # First two diagonal equations discard all monomials of nonzero weight.
    mons=list(itertools.combinations_with_replacement(range(27),3))
    zero=[m for m in mons if all(sum(A[j,j] for j in m)==0 for A in L[:2])]
    assert set(N)<=set(zero)
    r=rank(row for A in L[2:] for row in cubic_eq(A,zero))
    assert r==len(zero)-1
    out=[]
    for G in actions():
        tr=lambda g:g.trace(axis1=1,axis2=2)
        t=tr(G);u=tr(G@G);v=tr(G@G@G)
        counts=[int(sum(x)//64) for x in [t,(t*t+u)//2,(t**3+3*t*u+2*v)//6]]
        grades=G[[32,35]].diagonal(axis1=1,axis2=2).T
        labels=[''.join('+' if i==1 else '-' for i in x) for x in grades]
        blocks=Counter()
        for m in N:
            assert np.all(grades[list(m)].prod(0)==1)
            blocks[' '.join(sorted(labels[i] for i in m))]+=1
        for M in G:
            perm=abs(M).argmax(1);sig=M.sum(1)
            for m,c in N.items():assert N[tuple(sorted(perm[list(m)]))]==c*sig[list(m)].prod()
        # Rank of invariance constraints on the Lie algebra via averaged conjugation.
        avg=lambda A:(G.transpose(0,2,1)@A@G).sum(0)
        out.append(dict(invariants=counts,grades=Counter(labels),blocks=blocks,
            centralizer_f4=rank(sparse(avg(A)) for A in D),centralizer_e6=rank(sparse(avg(A)) for A in D+L)))
    return dict(norm_terms=len(N),zero_weights=len(zero),constraint_rank=r,lie_dimension=78,actions=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
