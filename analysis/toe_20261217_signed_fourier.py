"""Signed memory action, central Fourier channels and cubic transfer."""
import json
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
import numpy as np

def read(s):return json.loads(Path(__file__).with_name(s+'.json').read_text())
def run():
    d=read('toe_20261216_cubic_memory')
    H=list(map(tuple,read('toe_20261216_hexagon_memory')['heisenberg']))
    T={tuple(i for i in t if i!=27):s for t,s in zip(d['blocks'],d['signs']) if 27 in t}
    assert len(T)==45
    mul=lambda p,q:tuple(p[i] for i in q)
    I=tuple(range(28))
    def pow3(p,i):return [I,p,mul(p,p)][i%3]
    X=next(p for p in H if p!=I)
    X,Z=next((p,q) for p,q in product(H,H) if mul(p,q)!=mul(q,p))
    C=mul(mul(Z,X),pow3(mul(X,Z),-1))
    coords={mul(mul(pow3(X,a),pow3(Z,b)),pow3(C,c))[0]:(a,b,c) for a,b,c in product(range(3),repeat=3)}
    assert len(coords)==27
    def act(p,t):return tuple(sorted(p[i] for i in t))
    sym={t:int(np.prod([T[act(p,t)] for p in H])) for t in T}
    piv={}
    for t in T:
        v=sum(1<<i for i in t)
        y=int(sym[t]!=T[t])
        while v:
            k=v.bit_length()-1
            if k not in piv:piv[k]=(v,y);break
            a,b=piv[k]
            v^=a
            y^=b
        assert v or not y
    gauge=0
    for k,(v,y) in sorted(piv.items()):gauge|=(y^((v&gauge).bit_count()%2))<<k
    signs=[(-1)**(gauge>>i&1) for i in range(27)]
    assert all(T[t]*int(np.prod([signs[i] for i in t]))==sym[t] for t in T)
    for p in H:
        assert all(sym[act(p,t)]==sym[t] for t in T)
    # U[row,site] = sign * omega^e / 3 for k=1,2.
    # k=0 uses the nine characters, with normalization 1/sqrt(27).
    expo=defaultdict(list)
    for i,(a,b,c) in coords.items():
        for u,v in product(range(3),repeat=2):expo[i].append((3*u+v,(u*a+v*b)%3))
        for k in [1,2]:
            for j in range(3):expo[i].append((9*k+3*j+(a+j)%3,k*(c+b*j)%3))
    omega=np.exp(2j*np.pi/3)
    U=np.zeros((27,27),complex)
    for i,rows in expo.items():
        for r,e in rows:U[r,i]=signs[i]*omega**e/np.sqrt(27 if r<9 else 9)
    assert np.allclose(U.conj().T@U,np.eye(27))
    for p in H:
        a,b,c=coords[p[0]]
        rep=np.zeros_like(U)
        for u,v in product(range(3),repeat=2):rep[3*u+v,3*u+v]=omega**(u*a+v*b)
        for j,k,u in product(range(3),[1,2],range(3)):
            rep[9*k+3*j+(a+u)%3,9*k+3*j+u]=omega**(k*(c+b*u))
        phases=np.array([signs[i]*signs[p[i]] for i in range(27)])
        assert np.allclose(U[:,p[:27]]*phases,rep@U)
    # Expand N(U^* y) with exact integer pairs, denominators per row.
    poly=defaultdict(lambda:[0,0,0])
    for t,s in sym.items():
        for terms in product(*(expo[i] for i in t)):
            m=tuple(sorted(x for x,y in terms))
            poly[m][-sum(y for x,y in terms)%3]+=s
    exact={m:(a-c,b-c) for m,(a,b,c) in poly.items() if a!=c or b!=c}
    hist=Counter(''.join(str(i//9) for i in m) for m in exact)
    print(gauge,len(piv),hist,Counter(sym.values()))
    print([(m,v) for m,v in exact.items() if m[0]//9==1 and m[2]//9==1][:18])
    assert all(sum(i//9 for i in m)%3==0 for m in exact)
    # Normalize the neutral character sector as a Weyl matrix.
    def matrices(y):
        A=np.zeros((3,3),complex)
        for u,v,r in product(range(3),repeat=3):
            A[(r+v)%3,r]+=omega**(u*(v-r))*y[3*u+v]/np.sqrt(3)
        return A,-y[9:18].reshape(3,3).T,y[18:].reshape(3,3)[[0,2,1]]
    from itertools import combinations,permutations
    expected={}
    def put(m,a,e=0):
        expected[tuple(sorted(m))]=[(a,0),(0,a),(-a,-a)][e%3]
    for i in range(9):put([i]*3,27)
    for a,b,c in combinations(range(9),3):
        if (a+b+c)%3==0 and (a//3+b//3+c//3)%3==0:put([a,b,c],-81)
    for p in permutations(range(3)):
        neg=sum(p[i]>p[j] for i,j in combinations(range(3),2))
        for base in (9,18):put([base+3*i+p[i] for i in range(3)],-27*(-1)**neg)
    for u,v,j,r in product(range(3),repeat=4):
        put([3*u+v,9+3*j+r,18+3*((-j)%3)+(r+v)%3],27,u*(v-r))
    assert expected==exact
    cols=[]
    for y in np.eye(27):
        cols.append(np.concatenate([M.ravel() for M in matrices(y)]))
    T0=np.array(cols).T@U
    assert np.allclose(T0.conj().T@T0,np.eye(27))
    def rho(a,b,c,k):
        return np.roll(np.diag(omega**(k*(c+b*np.arange(3)))),a,axis=0)
    def action(L):
        from scipy.linalg import block_diag
        return block_diag(*(np.kron(L[i],L[(i+1)%3].conj()) for i in range(3)))
    for x in np.random.default_rng(41).normal(size=(10,27)):
        A,B,C0=matrices(U@x)
        assert np.allclose(sum(s*np.prod(x[list(t)]) for t,s in T.items()),
                           sum(np.linalg.det(z) for z in (A,B,C0))-np.trace(A@B@C0))
    ops={}
    for p in H:
        a,b,c=coords[p[0]]
        R=rho(a,b,c,1)
        addr=action([R,R,np.eye(3)])
        assert np.allclose(T0[:,p[:27]]*[signs[i]*signs[p[i]] for i in range(27)],addr@T0)
        ops[p]=T0.conj().T@action([R,np.eye(3),R.conj()])@T0
    assert np.allclose(ops[C],omega*np.eye(27))
    assert all(np.allclose(ops[mul(p,q)],ops[p]@ops[q]) for p,q in product(H,H))
    return dict(X=X,Z=Z,C=C,operator_products=729,gauge=gauge,coords=coords,hist=dict(hist),
                coefficients={','.join(map(str,m)):v for m,v in sorted(exact.items())})
if __name__=='__main__':
    data=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
