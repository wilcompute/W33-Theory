#!/usr/bin/env python3
"""Tetrahedral clock gluing frustration; all graph energies in units g²."""
import json, itertools
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
import sympy as sp

G=sp.Matrix([[9,3,3],[3,9,3],[3,3,9]])
AA=[sp.Matrix(x) for x in [[[-2,-1,-1],[0,0,1],[0,1,0]],[[0,0,1],[-1,-2,-1],[1,0,0]],[[0,1,0],[1,0,0],[-1,-1,-2]]]]
I=sp.eye(3)
assert all(a.T*G==G*a for a in AA)
assert sum(AA,sp.zeros(3))==-2*I
H=sum(((sp.kronecker_product(a,I)-sp.kronecker_product(I,a))**2/6 for a in AA),sp.zeros(9))
x=sp.Symbol('x')
p=sp.factor(H.charpoly(x).as_expr())
assert p==sp.factor(x*(2*x-3)**2*(3*x-10)*(3*x-4)*(3*x-1)**2*(6*x-17)**2/11664)
g=np.array(G,float); ev,u=np.linalg.eigh(g); M=(u*np.sqrt(ev))@u.T; Mi=np.linalg.inv(M)
A=[M@np.array(a,float)@Mi for a in AA]; E=np.eye(3)
h=sum(np.linalg.matrix_power(np.kron(a,E)-np.kron(E,a),2)/6 for a in A)
phi=np.eye(3).reshape(-1)/np.sqrt(3); P=np.outer(phi,phi)
assert np.linalg.norm(h@phi)<1e-13
assert np.linalg.eigvalsh(h-(np.eye(9)-P)/3)[0]>-1e-13

def act(v,n,i,j,m):
    y=v.reshape((3,)*n); order=[i,j]+[k for k in range(n) if k not in (i,j)]
    return (m@y.transpose(order).reshape(9,-1)).reshape([3]*n).transpose(np.argsort(order)).ravel()

def solve(n,edges,weights=None):
    if weights is None: weights=np.ones(len(edges))
    weights=np.array(weights,float)
    def app(v): return sum((w*act(v,n,i,j,h) for (i,j),w in zip(edges,weights)),np.zeros_like(v))
    dim=3**n
    if dim<=243: 
        mat=np.column_stack([app(v) for v in np.eye(dim)])
        e,V=np.linalg.eigh(mat); e0=e[0]; psi=V[:,0]; gap=next((z-e0 for z in e if z-e0>1e-8),0)
    else:
        e,V=eigsh(LinearOperator((dim,dim),matvec=app,dtype=float),k=7,which='SA',v0=np.random.default_rng(101).normal(size=dim),tol=2e-11)
        order=np.argsort(e);e=e[order];V=V[:,order];e0=e[0];psi=V[:,0];gap=next((z-e0 for z in e if z-e0>1e-8),None)
    costs=np.array([psi@act(psi,n,i,j,h) for i,j in edges])
    fidelities=np.array([psi@act(psi,n,i,j,P) for i,j in edges])
    deg=np.zeros(n); localbounds=[]
    for i in range(n):
        w=np.array([w for (a,b),w in zip(edges,weights) if i in (a,b)])
        if len(w):
            S=(np.diag(w)*2+np.outer(np.sqrt(w),np.sqrt(w)))/3
            localbounds.append((w.sum()-np.linalg.eigvalsh(S)[-1])/3)
            deg[i]=len(w)
    bnd=max(sum(localbounds)/2,max(localbounds,default=0))
    assert e0>=bnd-1e-9
    assert np.all(costs>=((1-fidelities)/3)-1e-10)
    assert abs(e0-weights@costs)<1e-8
    return dict(nodes=n,edges=edges,weights=weights.tolist(),energy=float(e0),gap=gap,lower_bound=float(bnd),bare_exchange_energy=float(e0-4*sum(weights)/3),edge_costs=costs.tolist(),bell_fractions=fidelities.tolist(),residual=float(np.linalg.norm(app(psi)-e0*psi)))

# Exact weighted monogamy operator norm: overlaps of Bell isometries have norm 1/3.
# Uniform star saturation follows from a trial vector sum_i V_i |0...0>.
star=[]
for n in range(3,9):
    es=[(0,i) for i in range(1,n)]
    def m(v):return sum((act(v,n,i,j,P) for i,j in es),np.zeros_like(v))
    trial=np.zeros(3**n)
    for i in range(1,n):
        t=np.zeros((3,)*n)
        for a in range(3):
            z=[0]*n;z[0]=z[i]=a;t[tuple(z)]=1/np.sqrt(3)
        trial+=t.ravel()
    trial/=np.linalg.norm(trial)
    eig=1+(n-2)/3
    assert np.linalg.norm(m(trial)-eig*trial)<1e-12
    z=solve(n,es)
    z['exact_bell_norm']=eig
    star.append(z)

graphs=[]
for n in (3,4,5,6,8):
    graphs.append(solve(n,[(i,(i+1)%n) for i in range(n)]))
graphs.append(solve(4,list(itertools.combinations(range(4),2))))
graphs.append(solve(8,[(i,j) for i in range(8) for j in range(i+1,8) if (i^j) in (1,2,4)]))
# A new weak edge attached to a perfect pair: first derivative is compression
# of the new edge in the old Bell ground-space. Trace over central yields exact.
S=sum((a*a for a in AA),sp.zeros(3))
weak=sp.Rational(1,6)*(sp.Rational(10,3)*I+S)
weak_eigs=weak.eigenvals()
assert weak_eigs=={sp.Rational(17,9):1,sp.Rational(25,18):2}
sweep=[]
for w in (1e-4,1e-3,.01,.05,.2,.5,1,2,5):
    z=solve(3,[(0,1),(0,2)],[1,w]);z['cost_per_weak_weight']=z['energy']/w;sweep.append(z)
# Exact determinant of the branch relative to the isolated matched pair,
# with scalar contact energy retained. All matrices are rational in pairing basis.
w,z=sp.symbols("w z")
T=[[sp.kronecker_product(a,I,I),sp.kronecker_product(I,a,I),sp.kronecker_product(I,I,a)] for a in AA]
H0=sum(((a-b)**2/6 for a,b,c in T),sp.zeros(27))
D=sum(((a-c)**2/6 for a,b,c in T),sp.zeros(27))-sp.Rational(4,3)*sp.eye(27)
cp=((H0+D).inv()*D).charpoly(z).as_expr()
det=sp.factor((w-1)**27*cp.subs(z,-1/(w-1)))
poly=sp.Poly(det,w).clear_denoms()[1]
intervals=poly.intervals(eps=sp.Rational(1,10**12))
positives=[(float(a),float(b),int(m)) for (a,b),m in intervals if a>0]
threshold=sum(positives[0][:2])/2
assert .02<threshold<.023
from scipy.optimize import minimize_scalar, brentq
def delta(w):
    return solve(3,[(0,1),(0,2)],[1,w])["bare_exchange_energy"]+4/3
cross=brentq(delta,.005,.05,xtol=1e-13)
assert abs(cross-threshold)<1e-11
peak=minimize_scalar(lambda t:-delta(t),bounds=(1e-7,threshold),method="bounded",options={"xatol":1e-12})
barrier=dict(determinant=str(det),positive_root_intervals=positives,threshold=cross,barrier_weight=peak.x,barrier_height=-peak.fun,weak_slope=str(sp.Rational(25,18)-sp.Rational(4,3)))
out=dict(barrier=barrier,pair_charpoly=str(p),star=star,graphs=graphs,weak_compression_spectrum={str(k):v for k,v in weak_eigs.items()},weak_sweep=sweep)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(stars=[(a['nodes'],a['energy'],a['lower_bound']) for a in star],graphs=[(a['nodes'],len(a['edges']),a['energy'],a['lower_bound']) for a in graphs],weak=out['weak_compression_spectrum'],barrier=barrier,first=sweep[0]),indent=2))
