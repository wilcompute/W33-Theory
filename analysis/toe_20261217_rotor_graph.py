"""Three-phase kinetic metric, thermal curvature, rotor spectrum and defect graph."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize_scalar,brentq
from itertools import combinations,product
from collections import Counter

def rotor(k,g=1.):
    table={p:i for i,p in enumerate(product(range(-k,k+1),repeat=3))}
    r=[];c=[];w=[]
    for p,i in table.items():
        r.append(i);c.append(i);w.append((sum(x*x for x in p)+sum(p)**2/2)/2+54*g)
        for a in range(3):
            for b in range(-1,a):
                for sign in [1,-1]:
                    q=list(p)
                    q[a]+=sign
                    if b>=0:q[b]-=sign
                    if tuple(q) in table:
                        r.append(i);c.append(table[tuple(q)]);w.append((-6 if b<0 else -3)*g)
    H=coo_matrix((w,(r,c))).tocsr()
    assert (H-H.T).nnz==0
    e,U=eigsh(H,k=7,which='SA',tol=1e-11,v0=np.random.default_rng(5).normal(size=len(table)))
    ground=U[:,0]
    overlap=sum(ground[i]*ground[table[(x+1,y-1,z)]] for (x,y,z),i in table.items()
                if x<k and y>-k)
    return dict(cutoff=k,energies=e.tolist(),gaps=(e[1:4]-e[0]).tolist(),mean_sine_squared=(1-overlap)/2)

def graph():
    data=json.loads(Path(__file__).with_name('toe_20261217_thermal_roots.json').read_text())
    sets=[set(map(tuple,x)) for x in data['mapping'].values()]
    E=[(i,j) for i,j in combinations(range(40),2) if sets[i]&sets[j]]
    B=np.zeros((40,len(E)),int)
    for k,(i,j) in enumerate(E):B[i,k]=1;B[j,k]=-1
    L=B@B.T
    A=12*np.eye(40,dtype=int)-L
    assert np.array_equal(A@A,8*np.eye(40,dtype=int)-2*A+4)
    def ds(t):
        a,b=24*np.exp(-10*t),15*np.exp(-16*t)
        return 2*t*(10*a+16*b)/(1+a+b)
    peak=minimize_scalar(lambda t:-ds(t),bounds=(0.,2.),method='bounded',options={'xatol':1e-14}).x
    cross=[brentq(lambda t:ds(t)-3,a,b) for a,b in [(0,peak),(peak,2)]]
    # Inverse on the constant-free space is (14 I+A)/160.
    K=B.T@(14*np.eye(40,dtype=int)+A)@B
    assert np.array_equal(K@K,160*K)
    # Hessian of log tree count as a function of log conductances.
    H=160*np.diag(np.diag(K))-K*K
    values=np.linalg.eigvalsh(H)
    ints=np.rint(values).astype(int)
    print(peak,ds(peak),cross,Counter(np.round(values,5)))
    small,large=values[1],values[55]
    pair=[round(float(small+large)),round(float(small*large))]
    roots=[0,2656,3648,3776,3816,3840]
    I=np.eye(len(E),dtype=int)
    # Exact polynomial annihilation. Use Python integers past 64 bits.
    P=(H@H-pair[0]*H+pair[1]*I).astype(object)
    for v in roots:P=P@(H-v*I)
    assert not np.any(P)
    import sympy as s
    a=s.symbols('a')
    # Multiplicities from the first seven traces with the conjugates paired.
    S=[2,pair[0]]
    for i in range(2,7):S.append(pair[0]*S[-1]-pair[1]*S[-2])
    T=s.Matrix([[int(v)**i for v in roots]+[S[i]] for i in range(7)])
    traces=[240]
    P=H.astype(object)
    for i in range(1,7):
        traces.append(int(np.trace(P)))
        if i<6:P=P@H
    mult=list(map(int,T.inv()*s.Matrix(traces)))
    assert mult==[1,15,15,81,60,20,24]
    return dict(peak_t=peak,peak_dimension=ds(peak),crossings_three=cross,
                tree_hessian_scaled=dict(roots=roots,pair=pair,multiplicities=mult))
if __name__=='__main__':
    data=dict(graph=graph(),rotor=[rotor(k) for k in [4,6,8,10,12]])
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
