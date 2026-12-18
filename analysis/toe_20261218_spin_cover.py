"""Spin(5) lift of the permutation action on the five-dimensional Petersen module."""
import numpy as np,json
from pathlib import Path
from itertools import combinations
from collections import deque,Counter
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=1j*np.array([[0,-1],[1,0]]);Z=np.diag([1,-1])
g=np.array([np.kron(a,b) for a,b in [(X,I),(Y,I),(Z,X),(Z,Y),(Z,Z)]])
J=g[1]@g[3]
eye=np.eye(4)
assert np.allclose(J@J.conj(),-eye) and np.allclose(J@g.conj(),g@J)
P=list(combinations(range(5),2))
H=np.array([[9 if a==b else -3 if set(a)&set(b) else 3 for b in P] for a in P])
V=np.linalg.eigh(H)[1][:,-5:]
def rep(p):
    r=[P.index(tuple(sorted((p[i],p[j])))) for i,j in P]
    return V[r].T@V
def mul(p,q):return tuple(p[i] for i in q)
def gen(i):
    p=list(range(5))
    p[i:i+2]=p[i+1],p[i]
    A=rep(p)
    d,B=np.linalg.eigh(A)
    assert np.allclose(d,[-1,-1,1,1,1])
    a,b=np.einsum('ij,ikl->jkl',B[:,:2],g)
    return tuple(p),a@b
G=[gen(i) for i in range(4)]
for i,(p,a) in enumerate(G):
    assert np.allclose(a@a,-eye)
    for j,(q,b) in enumerate(G):
        if abs(i-j)>1:assert np.allclose(a@b,-b@a)
M={tuple(range(5)):eye}
todo=deque(M)
while todo:
    p=todo.popleft()
    for q,b in G:
        t=mul(p,q)
        c=M[p]@b
        if t not in M:
            M[t]=c
            todo.append(t)
        else:assert min(np.linalg.norm(M[t]-c),np.linalg.norm(M[t]+c))<1e-10
assert len(M)==120
for p,S in M.items():
    assert np.allclose(S@g@S.conj().T,np.einsum('ij,ikl->jkl',rep(p),g))
    assert np.allclose(S@J,J@S.conj())
A=np.array(list(M.values()))
def chars(R):
    x=np.trace(R,axis1=1,axis2=2)
    chi2=np.trace(R@R,axis1=1,axis2=2)
    return [float(np.mean(abs(a)**2)) for a in [x,(x*x-chi2)/2,(x*x+chi2)/2]]
print(chars(A))
assert np.allclose(chars(A)[0],1)
# Edge lifts require a choice of signs. Test interference of different central fluxes.
edges=json.loads(Path(__file__).with_name('toe_20261218_schlafli_transport.json').read_text())['links']
def spectrum(seed):
    T=np.zeros((108,108),complex)
    rng=np.random.default_rng(seed)
    for i,j,p in edges:
        if i<j:
            S=M[tuple(p)]*(rng.choice([-1,1]) if seed else 1)
            T[4*j:4*j+4,4*i:4*i+4]=S
    K=T+T.conj().T
    U=np.kron(np.eye(27),J)
    assert np.allclose(K@U,U@K.conj())
    eig=np.linalg.eigvalsh(K)
    assert np.allclose(eig[::2],eig[1::2])
    return dict(seed=seed,ground=-eig[-1],gap=eig[-1]-eig[-3],energies=(-eig[::-2]).round(9).tolist())
rows=[spectrum(k) for k in range(10)]
print([(r['ground'],r['gap']) for r in rows[:3]])
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(order=2*len(M),character_norms=chars(A),generators=[(p,S.real.tolist(),S.imag.tolist()) for p,S in G],trials=rows),indent=2)+'\n')
