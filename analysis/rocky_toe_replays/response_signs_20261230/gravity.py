#!/usr/bin/env python3
"""Compact static Regge second-order scale obstruction. Python 3 + NumPy."""
import itertools
import json
import numpy as np

PAIRS=list(itertools.combinations(range(4),2))

def angles(l):
    """Internal dihedral angles; lengths in 01,02,03,12,13,23 order."""
    a={p:l[:,i]**2 for i,p in enumerate(PAIRS)}
    g=lambda i,j:a[min(i,j),max(i,j)]
    out=[]
    for i,j in PAIRS:
        k,m=[x for x in range(4) if x not in (i,j)]
        ej=g(i,j)
        dk=(g(i,k)+ej-g(j,k))/2
        dm=(g(i,m)+ej-g(j,m))/2
        km=(g(i,k)+g(i,m)-g(k,m))/2
        c=(km-dk*dm/ej)/np.sqrt((g(i,k)-dk**2/ej)*(g(i,m)-dm**2/ej))
        out.append(np.arccos(c))
    return np.stack(out,axis=1)

def mesh(n,A):
    # periodic Freudenthal cubes, each divided into six ordered tetrahedra
    P=np.array(list(np.ndindex(n,n,n)),dtype=int)
    def idx(q):return np.ravel_multi_index(tuple(q%n),(n,n,n))
    T=[]
    for p in P:
        for perm in itertools.permutations(range(3)):
            chain=[p.copy()]
            for j in perm:chain.append(chain[-1]+np.eye(3,dtype=int)[j])
            T.append(sorted(idx(q) for q in chain))
    T=np.array(T)
    E=np.unique(np.concatenate([T[:,[a,b]] for a,b in PAIRS]),axis=0)
    key=E[:,0]*len(P)+E[:,1]
    ie=np.stack([np.searchsorted(key,T[:,a]*len(P)+T[:,b]) for a,b in PAIRS],axis=1)
    d=P[E[:,1]]-P[E[:,0]]
    d=(d-n*np.round(d/n))@A
    l0=np.linalg.norm(d,axis=1)
    return P,T,E,ie,d,l0

def run(n, A, seed):
    P,T,E,ie,d,l0=mesh(n,A)
    V,ne=len(P),len(E)
    I=np.arange(ne)
    W=np.zeros((V,ne))
    W[E[:,0],I]=l0/2; W[E[:,1],I]=l0/2
    def eps(l):
        return 2*np.pi-np.bincount(ie.ravel(),angles(l[ie]).ravel(),minlength=ne)
    def scal(l):
        e=eps(l); v=np.zeros(V)
        np.add.at(v,E[:,0],l*e/2)
        np.add.at(v,E[:,1],l*e/2)
        return v
    flat=np.max(np.abs(eps(l0)))
    Q=np.zeros((ne,ne))
    for j in range(6):
        z=np.zeros((1,6),complex); z[0,j]=1.e-30j
        D=-angles(l0[ie]+z).imag/1.e-30
        for i in range(6):
            np.add.at(Q,(ie[:,i],ie[:,j]),D[:,i])
    H=W@Q@W.T
    rng=np.random.default_rng(seed)
    u=rng.normal(size=V); u-=u.mean();u/=np.max(np.abs(u))
    # arbitrary infinitesimal periodic vertex reembedding, a genuine edge-Hessian kernel vector
    v=rng.normal(size=(V,3))*.2
    z=np.sum(d*(v[E[:,1]]-v[E[:,0]]),axis=1)/l0
    # constant scale null direction also allowed
    z+=.1*l0
    x=-W.T@u+z
    # c=8*pi*G=1 units.
    m=W@Q@x
    C=-float(u@m)/2
    assert C>0
    # fixed arbitrary second-order increments cannot remove the obstruction
    y=rng.normal(size=ne)*.2*l0
    v2=rng.normal(size=V)*.2
    checks=dict(flat=float(flat),Q_symmetry=float(np.max(np.abs(Q-Q.T))),
        Q_kernel=float(np.max(np.abs(Q@z))),first_length_equation=float(np.max(np.abs(Q@x+Q@W.T@u))),
        source_sum=float(m.sum()),curvature_hessian_identity=float(abs(x@Q@x/2-C)),
        H_min_eigenvalue=float(np.linalg.eigvalsh(H)[0]))
    assert max(abs(checks[k]) for k in ('flat','Q_symmetry','Q_kernel','first_length_equation','source_sum','curvature_hessian_identity'))<1e-9
    result=dict(n=n,vertices=V,edges=ne,tetrahedra=len(T),C=C,checks=checks,rows=[])
    for t in (1e-2,3e-3,1e-3,3e-4):
        # second-order freedom in both lapse and geometry
        l=l0+t*x+t*t*y; N=1+t*u+t*t*v2
        K=scal(l); S=K.sum()
        # exactly reconstructed masses M(l_trial)=K(l_trial); freeze at trial to test stress-free scale variation
        # uniform degree -1 matter compensator has total proper energy Ct^2 (uniform at the trial)
        radiation=np.full(V,C*t*t/V)
        exact_scale=np.max(np.abs(scal(1.07*l)-1.07*K))
        assert exact_scale<1e-10
        result['rows'].append(dict(t=t,curvature_total_over_Ct2=float(S/(C*t*t)),
            dust_scale_residual_over_Ct2=float((N@K)/(C*t*t)),
            radiation_scale_residual_over_Ct2=float((N@(K+radiation))/(C*t*t)),
            first_constraint_residual=float(np.max(np.abs(K-t*m))),
            scale_identity_error=float(exact_scale)))
    last=result['rows'][-1]
    assert abs(last['curvature_total_over_Ct2']-1)<.003
    assert abs(last['dust_scale_residual_over_Ct2']+1)<.003
    assert abs(last['radiation_scale_residual_over_Ct2'])<.003
    return result

def main():
    geometries=[]
    cases=[(3,np.eye(3),33),(4,np.eye(3),44),(3,np.array([[1.,.17,.04],[.09,1.15,.12],[0.,.1,.91]]),333),(4,np.diag([1.1,.9,1.03]),444)]
    for n,A,seed in cases:
        geometries.append(run(n,A,seed))
    return dict(description='Compact static scale obstruction; arbitrary second-order trial increments and infinitesimal vertex displacement tested.',geometries=geometries,
        total_meshes=len(geometries),total_trials=sum(len(x['rows']) for x in geometries))
if __name__=='__main__':
    print(json.dumps(main(),indent=2))
