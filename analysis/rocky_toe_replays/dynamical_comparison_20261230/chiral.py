#!/usr/bin/env python3
"""Pati–Salam completion of the exact quartet, and genuine bare-hop susceptibility."""
import json,itertools,math,numpy as np,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from collections import defaultdict

eps=np.array([[0,1],[-1,0]],np.int64); M=np.kron(eps,eps)
def sign(a):return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
def mapmode(a,u):
    s,f=divmod(u,2)
    if a==3:return (14 if f==0 else 12)+s
    return 2*a+s+6*f

def quartet():
    terms={}; right=defaultdict(int)
    for u in itertools.product(range(4),repeat=4):
        a,b,c,d=u;v=int(M[a,b]*M[c,d]+M[a,c]*M[b,d]+M[a,d]*M[b,c])
        if v:
            terms[tuple(4*i+x for i,x in enumerate(u))]=v
            mapped=tuple(mapmode(i,x) for i,x in enumerate(u))
            right[tuple(sorted(mapped))]+=v*sign(mapped)
    return terms,dict(right)

def right_monomials(pair):
    D=defaultdict(int)
    for colors in itertools.permutations(range(3)):
      sg=sign(colors)
      for u,v,w,z in itertools.product(range(2),repeat=4):
        x=int(eps[u,w]*eps[v,z]+eps[v,w]*eps[u,z])
        if pair==0:m=(2*colors[0]+u,2*colors[1]+v,6+2*colors[2]+w,12+z)
        else:m=(6+2*colors[0]+u,6+2*colors[1]+v,2*colors[2]+w,14+z)
        D[tuple(sorted(m))]+=x*sg*sign(m)
    assert all(v%2==0 for v in D.values())
    return {k:v//2 for k,v in D.items() if v}

N=2**16;states=np.arange(N,dtype=np.int64)
par=np.fromiter(((-1)**i.bit_count() for i in range(N)),np.int64,N)
def sparseA(terms):
    rr=[];cc=[];vv=[]
    for modes,v in terms.items():
        mask=sum(1<<i for i in modes); x=states[(states&mask)==0]; dest=x.copy();sg=np.ones(len(x),np.int64)
        for i in modes[::-1]:
            sg*=par[dest&((1<<i)-1)];dest|=1<<i
        rr.extend(dest);cc.extend(x);vv.extend(v*sg)
    return sp.coo_matrix((vv,(rr,cc)),shape=(N,N)).tocsr()


def run():
    from collections import deque
    from scipy.sparse.linalg import eigsh, spsolve
    T,_=quartet()
    A=sparseA(T); K=-(A+A.T); H=K/3.
    nb,lab=connected_components(K,directed=False);order=np.argsort(lab);cuts=np.cumsum(np.bincount(lab))[:-1]
    ground=(100,None,None)
    for ix in np.split(order,cuts):
        e,V=np.linalg.eigh(H[ix][:,ix].toarray())
        if e[0]<ground[0]:ground=(e[0],ix,V[:,0])
    Eg,ix,v=ground
    modes=max(T,key=lambda m:abs(T[m]))
    # exact CAR transition adjacency for four probes attached to selected quartet.
    terms=[(sum(1<<i for i in m),m,-c/3) for m,c in T.items()]
    def hops(x):
        for mask,m,c in terms:
            if x&mask==0 or x&mask==mask:
                y=x;sg=1
                for i in reversed(m):
                    sg*=(-1)**((y&((1<<i)-1)).bit_count());y^=1<<i
                # four operators reversal has even parity
                yield y,sg*c,0
        for j,i in enumerate(modes):
            k=16+j
            if (x>>i ^ x>>k)&1:
                sg=(-1)**((x&(((1<<k)-1)^((1<<(i+1))-1))).bit_count())
                yield x^(1<<i)^(1<<k),sg,1
    roots=[int(a)+(p<<16) for p in range(16) for a in ix]
    seen=set(roots);todo=list(roots)
    while todo:
        x=todo.pop()
        for y,sg,h in hops(x):
            if y not in seen:seen.add(y);todo.append(y)
    nodes=sorted(seen); nn=len(nodes);print('dimension',nn, 'modes',modes, 'grounddim',len(ix),flush=True)
    pos={x:i for i,x in enumerate(nodes)}
    rows=[[],[]];cols=[[],[]]; vals=[[],[]]
    for i,x in enumerate(nodes):
        for y,s,t in hops(x):
            rows[t].append(pos[y]);cols[t].append(i);vals[t].append(s)
    A,B=[sp.coo_matrix((vals[t],(rows[t],cols[t])),shape=(nn,nn)).tocsr() for t in range(2)]
    assert (A-A.T).nnz==0 and (B-B.T).nnz==0
    _,labs=connected_components(A+B,directed=False)
    blocks=[np.flatnonzero(labs==z) for z in np.unique(labs)]
    print('blocks',list(map(len,blocks)),flush=True)

    G=np.zeros((nn,16))
    for p in range(16):
        G[[pos[int(a)+(p<<16)] for a in ix],p]=v
    _,la=connected_components(A,directed=False)
    eigblocks=[]
    for l in np.unique(la):
        bi=np.flatnonzero(la==l);es,vs=np.linalg.eigh(A[bi][:,bi].toarray())
        d=es-Eg
        rec=np.divide(1,d,out=np.zeros_like(d),where=abs(d)>1e-8)
        eigblocks.append((bi,vs,rec))
    def R(z):
        out=np.zeros_like(z)
        for bi,vs,r in eigblocks:out[bi]=vs@(r[:,None]*(vs.T@z[bi]))
        return out
    X=R(B@G); K=R(B@X)
    H2=-(B@G).T@X; H3=X.T@(B@X)
    H4=-X.T@(B@K) -.5*(H2@(X.T@X)+(X.T@X)@H2)
    e4=np.linalg.eigvalsh(H4); assert np.max(abs(H2-np.eye(16)*H2[0,0]))<1e-10
    assert np.max(abs(H3))<1e-10
    print('H2',H2[0,0],'H4 spectrum relative', e4-e4[0], 'quartet',H4[0,15],flush=True)
    out={'modes':list(modes),'reachable_dimension':nn,'partition_sizes':list(map(len,blocks)),
      'H2_scalar':float(H2[0,0]),'H2_residual':float(np.max(abs(H2-np.eye(16)*H2[0,0]))),
      'H3_residual':float(np.max(abs(H3))), 'H4':H4.tolist(), 'H4_relative_spectrum':(e4-e4[0]).tolist(),'scans':[]}
    for t in (.025,.05,.075,.09):
        eig=[]
        for bi in blocks:
            h=A[bi][:,bi]+t*B[bi][:,bi]
            es,vs=eigsh(h,k=min(3,len(bi)-1),which='SA',tol=1e-12,v0=np.linspace(1,2,len(bi)))
            for j in range(len(es)): eig.append((es[j],bi,vs[:,j]))
        eig.sort(key=lambda z:z[0])
        row={'t':t,'relative_16_lowest':[(z[0]-eig[0][0])/t**4 for z in eig[:16]],'global_gap':eig[1][0]-eig[0][0],
        'outside_component_gap_lower':.8-8*t}

        # Map one creation and complementary triple annihilation into full reachable graph.
        def sparse_apply(g,ops):
            res=np.zeros(nn)
            for i,x in enumerate(nodes):
                if abs(g[i])<1e-18:continue
                y=x;sg=1
                for d,plus in ops[::-1]:
                    if ((y>>d)&1)==plus: break
                    sg*=(-1)**((y&((1<<d)-1)).bit_count());y^=1<<d
                else:
                    if y in pos:res[pos[y]]+=sg*g[i]
            return res
        eg,bi,vg=eig[0];g=np.zeros(nn);g[bi]=vg
        operators=[[(16,True)],[(17,False),(18,False),(19,False)]]
        W=np.column_stack([sparse_apply(g,ops) for ops in operators])
        pole=[]
        for ev,b,vv in eig[1:16]:
            q=vv@W[b]
            if np.linalg.norm(q)>1e-8:pole.append({'frequency':ev-eg,'weights':(q*q).tolist(),'cross':float(q[0]*q[1])})
        assert pole
        row['elementary_composite_positive_frequency_poles']=pole
        row['probe_operator_norms']=np.diag(W.T@W).tolist()
        out['scans'].append(row)
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()
