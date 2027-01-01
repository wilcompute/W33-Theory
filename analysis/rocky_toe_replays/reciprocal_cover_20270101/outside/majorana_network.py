"""Exact Clifford-algebra transport of the Cayley cell uniform Majorana.
Replay: python majorana_network.py > majorana_network.json
Imports same-directory cayley_winding.py for the native signed Cayley forms.
"""
from collections import defaultdict
import itertools as it
from fractions import Fraction
import json
import numpy as np
from cayley_winding import forms

def gp_sign(a,b):
    # Reorder sorted Clifford monomials gamma_a gamma_b; gamma_i^2=1.
    n=0
    while a:
        i=(a&-a).bit_length()-1;a&=a-1
        n+=(b&((1<<i)-1)).bit_count()
    return (-1)**n

def product(A,B):
    out=defaultdict(complex)
    for a,u in A.items():
        for b,v in B.items():out[a^b]+=gp_sign(a,b)*u*v
    return {a:u for a,u in out.items()if u}

def add(*A):
    out=defaultdict(complex)
    for B in A:
        for a,u in B.items():out[a]+=u
    return {a:u for a,u in out.items()if u}

def scale(c,A):return {a:c*u for a,u in A.items()if c*u}

def comm(A,B):
    # Even monomials on disjoint supports commute; skip exact zero terms.
    out=defaultdict(complex)
    for a,u in A.items():
        for b,v in B.items():
            if (a.bit_count()*b.bit_count()-(a&b).bit_count())%2:
                out[a^b]+=2*gp_sign(a,b)*u*v
    return {a:u for a,u in out.items()if u}

def N(u):return {1<<(8*u+i):1 for i in range(8)}

def native_block(u,A,B):
    return {sum(1<<(8*u+i)for i in S):v for D in (A,B)for S,v in D.items()}

def bilinears(u,v,T):
    assert u<v
    return {(1<<(8*u+i))|(1<<(8*v+j)):1j*int(T[i,j])
            for i,j in it.product(range(8),repeat=2)if T[i,j]}

def networks():
    A,B,*_=forms()
    graphs={
      'ring8':(8,[(u,u+1,1)for u in range(7)]+[(0,7,-1)]),
      'all6':(6,[(u,v,1+((u+v)%3))for u,v in it.combinations(range(6),2)]),
      'cube8':(8,[(u,v,1)for u,v in it.combinations(range(8),2)if (u^v).bit_count()==1]),
      'chain11':(11,[(u,u+1,1 if u%2==0 else 3)for u in range(10)])}
    rows=[]
    for key,(n,edges)in graphs.items():
        H=add(*(native_block(u,A,B)for u in range(n)),*(bilinears(u,v,t*np.eye(8,dtype=int))for u,v,t in edges))
        Hzero8=add(*(scale(1j*t,product(N(u),N(v)))for u,v,t in edges))
        Hrest8=add(scale(8,H),scale(-1,Hzero8))
        for u in range(n):
            assert not comm(Hrest8,N(u))
            rhs=add(*(scale(2*t,N(b)) if a==u else scale(-2*t,N(a))if b==u else {}
                      for a,b,t in edges))
            assert scale(1j,comm(H,N(u)))==rhs
        # Extra exact commuting partition, and canonical CAR of uniform modes.
        assert not comm(Hzero8,Hrest8)
        for u,v in it.product(range(n),repeat=2):
            assert add(product(N(u),N(v)),product(N(v),N(u)))==({0:16}if u==v else {})
        rows.append(dict(graph=key,blocks=n,majoranas=8*n,bonds=len(edges),
                         full_H_terms=len(H),environment_H_terms=len(Hrest8),
                         exact_zero_operator_evolution_checks=n,exact_uniform_CAR_pairs=n*n))
    # All positive or signed integer coupling matrices preserve exact zero channel iff row/column sums constant.
    rng=np.random.default_rng(7301);controls=[]
    for k in range(64):
        if k<16:T=np.eye(8,dtype=int)*(k+1)
        elif k<32:
            T=np.zeros((8,8),dtype=int)
            for j in range(3):T[np.arange(8),rng.permutation(8)]+=j+1
        else:T=rng.integers(-3,4,size=(8,8))
        H=bilinears(0,1,T)
        rowsum=T.sum(axis=1);colsum=T.sum(axis=0)
        preserves=len(set(rowsum))==len(set(colsum))==1
        # Heisenberg derivative coefficients on opposite eight chart directions.
        D0=scale(1j,comm(H,N(0)));D1=scale(1j,comm(H,N(1)))
        c0=np.array([int(D0.get(1<<(8+i),0).real)for i in range(8)])
        c1=np.array([int(D1.get(1<<i,0).real)for i in range(8)])
        assert np.array_equal(c0,2*colsum) and np.array_equal(c1,-2*rowsum)
        assert (len(set(c0))==len(set(c1))==1)==preserves
        leak0_num=int(8*(c0@c0)-c0.sum()**2)
        leak1_num=int(8*(c1@c1)-c1.sum()**2)
        assert (leak0_num==leak1_num==0)==preserves
        # derivative of normalized zeta: squared norm of transverse operator = numerator /64
        controls.append(dict(k=k,preserves=preserves,
                             leak_sq0=str(Fraction(leak0_num,64)),leak_sq1=str(Fraction(leak1_num,64))))
    assert sum(r['preserves']for r in controls)==32
    # Dimerized odd chain provides an exact localized extra zero mode, while the uniform ring has nodes 0,pi.
    odd=[]
    for m in [1,2,4,8,16,32]:
        n=2*m+1
        T=np.zeros((n,n),dtype=int)
        for u in range(n-1):T[u,u+1]=1 if u%2==0 else 3;T[u+1,u]=-T[u,u+1]
        vec=[Fraction(1,3**r)if i%2==0 else Fraction(0)for i in range(n)for r in [i//2]]
        assert all(sum(Fraction(int(T[i,j]))*vec[j]for j in range(n))==0 for i in range(n))
        norm=sum(v*v for v in vec)
        odd.append(dict(blocks=n,endpoint_weight=str(1/norm),last_relative_amplitude=str(vec[-1])))
    return dict(graph_controls=rows,arbitrary_edge_coupling_controls=controls,
                exact_channel_selection='all row sums and column sums equal one scalar',
                uniform_chain_dispersion='signed omega(k)=4 t sin(k), nodes 0 and pi',
                dimer_control=odd)
if __name__=='__main__':print(json.dumps(networks(),indent=2))
