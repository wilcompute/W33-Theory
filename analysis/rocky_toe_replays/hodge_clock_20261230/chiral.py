#!/usr/bin/env python3
"""Exact integer inertia certificate for a local weak-doublet mirror atom.
Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py."""
import json, itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from collections import Counter

def local_atom():
    eps=np.array([[0,1],[-1,0]],dtype=np.int64); M=np.kron(eps,eps)
    # The numerator is 3 times the crossing-normalized coefficient.
    T=np.empty((4,4,4,4),dtype=np.int64)
    for u,v,w,z in itertools.product(range(4),repeat=4):
        T[u,v,w,z]=M[u,v]*M[w,z]+M[u,w]*M[v,z]+M[v,w]*M[u,z]
    assert all(np.array_equal(T,T.transpose(*p,3)) for p in itertools.permutations(range(3)))
    # Each infinitesimal sl2 generator of both spin and weak acts trivially.
    sym_tests=0
    for a in (np.array([[0,1],[0,0]],int),np.array([[0,0],[1,0]],int),np.diag([1,-1])):
        for g in (np.kron(a,np.eye(2,dtype=int)),np.kron(np.eye(2,dtype=int),a)):
            out=np.zeros_like(T)
            for k in range(4):
                out+=np.moveaxis(np.tensordot(g,T,axes=(1,k)),0,k)
            assert not np.any(out); sym_tests+=1
    u=eps.reshape(4)
    assert np.einsum('abcd,a,b,c,d',T,u,u,u,u)==12
    # Normalizing each u by sqrt(2) and dividing T by 3 yields amplitude one.
    N=2**16;states=np.arange(N,dtype=np.int64)
    par=np.fromiter(((-1)**i.bit_count() for i in range(N)),np.int64,N)
    rr=[];cc=[];vv=[]
    for modes_u in itertools.product(range(4),repeat=4):
        v=int(T[modes_u])
        if not v:continue
        modes=[4*i+x for i,x in enumerate(modes_u)]
        mask=sum(1<<i for i in modes);x=states[(states&mask)==0]
        dest=x.copy();sign=np.ones(len(x),np.int64)
        for i in modes[::-1]:
            sign*=par[dest&((1<<i)-1)]; dest|=1<<i
        rr.extend(dest);cc.extend(x);vv.extend(v*sign)
    A=sp.coo_matrix((vv,(rr,cc)),shape=(N,N)).tocsr()
    # Basis states q = 6Y; exactly preserve q and parity.
    q=np.fromiter((sum(((i>>(4*j))&15).bit_count()*v for j,v in enumerate((1,1,1,-3))) for i in range(N)),int,N)
    assert np.all(q[rr]==q[cc]) and np.all(par[rr]==par[cc])
    K=-(A+A.T)  # H=K/3.
    B,lab=connected_components(K,directed=False)
    sizes=np.bincount(lab);order=np.argsort(lab);cuts=np.cumsum(sizes)[:-1]
    total=np.zeros(2,int);margin=[10**100,10**100];energies=[];ground=None;maxint=0
    for ix in np.split(order,cuts):
        a=K[ix][:,ix].toarray().astype(np.int64)
        es,V=np.linalg.eigh(a/3);energies.extend(es[:2]); Q=np.rint(2**20*V).astype(np.int64)
        for j,(mul,shift) in enumerate([(1,15),(5,87)]):
            b=mul*a+shift*np.eye(len(ix),dtype=np.int64)
            # Prove intermediate int64 matrix operations cannot overflow.
            n=len(ix);qm=int(np.max(np.abs(Q)));bm=int(np.max(np.abs(b)))
            assert n*qm*bm<2**62
            bq=b@Q
            bound=n*qm*int(np.max(np.abs(bq)))
            assert bound<2**62
            S=Q.T@bq
            assert n*int(np.max(np.abs(S)))<2**62
            diag=np.diag(S);off=np.abs(S).sum(axis=1)-np.abs(diag)
            mar=int(np.min(np.abs(diag)-off)); assert mar>0
            margin[j]=min(margin[j],mar);total[j]+=np.sum(diag<0)
            maxint=max(maxint,bound,n*int(np.max(np.abs(S))))
        if ground is None or es[0]<ground[0]:ground=(float(es[0]),ix,V[:,0])
    assert np.all(total==1)
    energies=sorted(energies)
    Eg,ix,v=ground
    assert np.all(q[ix]==0) and np.all(par[ix]==1)
    occupations=np.array([float(np.sum(abs(v[(ix>>k)&1==1])**2)) for k in range(16)])
    assert np.max(abs(occupations-.5))<1e-13
    # In a two-cell comparison, normalized c†|g> transfers with amplitude
    # <g|c c†|g> = 1−<n>; Q_edge does not alter this one-excitation matrix element.
    return dict(terms=int(np.count_nonzero(T)),states=N,nonzero_matrix_entries=int(K.nnz),
      components=int(B),max_component=int(max(sizes)),spin_weak_generator_tests=sym_tests,
      exact_integer_inertia_counts=total.tolist(),minimum_exact_dominance_margins=margin,
      max_arithmetic_bound=maxint,certified_gap_lower_bound=.8,
      ground=Eg,first_excited=float(energies[1]),gap=float(energies[1]-Eg),
      ground_component_size=len(ix),ground_charge=0,ground_parity=1,
      occupations=occupations.tolist(),one_excitation_hopping_matrix_element_magnitude=.5,
      crossing_amplitude=1)

def layer_overlap():
    table=[]
    r=.5
    for L,V in itertools.product((4,8,16,32),(40,364,3280)):
        f=r**np.arange(L,dtype=float);f/=np.linalg.norm(f)
        front=f[0];rear=f[-1]
        direct=V*(front/np.sqrt(V))**4
        ratios=[V*(front/np.sqrt(V))**(4-k)*(rear/np.sqrt(V))**k/direct for k in range(5)]
        assert np.max(np.abs(np.array(ratios)-r**((L-1)*np.arange(5))))<1e-14
        assert abs(direct-front**4/V)<1e-14
        table.append(dict(layers=L,volume=V,quartic_projection=direct,pair_projection=front**2,
             one_remote_ratio=ratios[1],four_remote_ratio=ratios[4]))
    return table

def pair_and_graph():
    g2=1.;g4=1.;J=.9;t=.001
    # Four independent BCS pairs after orthogonal rotation M: each energies −g2,0,0,+g2.
    es=np.array([sum(e) for e in itertools.product((-g2,0,0,g2),repeat=4)])
    assert len(es)==256 and sum(es==-4*g2)==1
    graph=[]
    for d in (2,4,6,8,12):
        lower=min(min(.8*g4,g2)-24*d*t,J)
        graph.append(dict(degree=d,hop=t,link_gap=J,certified_gap=lower))
    return dict(pair_gap=float(np.sort(es)[1]-np.sort(es)[0]),pair_ground=float(min(es)),bounded_degree_graph=graph)

if __name__=='__main__':
    print(json.dumps(dict(local_atom=local_atom(),projection=layer_overlap(),pair_graph=pair_and_graph()),indent=2))

