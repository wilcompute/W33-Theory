"""E8 dark-channel removal by a physical pair exchange, E6 charged fusion network."""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
from math import gcd,lcm,prod
from functools import reduce
import numpy as np
import sympy as sp
from toe_20261211_e6_projective_optimal_codes import cartan,orbit,tensor
from toe_20261211_block_filter import ensemble

def dark():
    # Rest irrep 1 or adj; in each chosen rest copy the total adjoint
    # occurs once. Site channel is identity or normalized adjoint Kraus map.
    # Check split Casimir exchange contraction directly for adjoint SU2.
    f=np.zeros((3,3,3))
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:f[i,j,k]=1;f[i,k,j]=-1
    L=1j*f/np.sqrt(2);I=np.eye(3);S=np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
    X=sum(np.kron(a,a) for a in L)
    def E(a,b):
        return sum(np.kron(x,y).conj().T@S@np.kron(x,y) for x in a for y in b)
    assert np.allclose(E([I],L),S@X)
    assert np.allclose(E(L,L),S@(X@X+X/2))
    C=cartan(8);rt=orbit(tuple(C[0]),C);adj=next(x for x in rt if min(x)>=0);W=Counter({x:1 for x in rt});W[(0,)*8]=8
    R3=tensor(tensor({adj:1},W,C),W,C);assert R3[(0,)*8]==1 and R3[adj]==5
    dims=[1,248,3875,27000,30380];cs=[F(1),F(1,2),F(1,5),F(-1,30),F(0)];sign=[1,-1,1,1,-1]
    chi=[s*(1+F(3,2)*c+c*c) for s,c in zip(sign,cs)]
    assert chi[-1]==-1 and len(set(map(abs,chi)))==5
    den=lcm(*(x.denominator for x in chi));g=reduce(gcd,[abs(int(x*den)) for x in chi]);unit=F(g,den);ks=[int(x/unit) for x in chi]
    rank=ensemble(ks);assert rank==75
    # Exact parity cascade: restrict U to sectors with same 2-adic valuation.
    # At every stage R is synthesized from the previous even-only generator.
    from math import pi
    I4=np.eye(4,dtype=complex);ZZ=np.diag([1,-1,-1,1]);XA=np.kron([[0,1],[1,0]],np.eye(2));B=(I4-1j*XA)/np.sqrt(2)
    layers=[];errors=[]
    for k in ks:
        U=lambda t: np.diag(np.exp(-1j*k*t*np.diag(ZZ)))
        V=I4.copy()
        for j in range(3):
            old=U
            R=old(pi/(2**(j+1)))@B@old(-pi/(2**(j+1)))@B.conj().T
            t=-pi/(8*2**j)
            O=old(t)@R@old(-t)@R.conj().T
            V=V@O
            U=lambda t,old=old,R=R:old(t/2)@R@old(t/2)@R.conj().T
        goal=np.diag(np.exp(-1j*pi/4*np.diag(ZZ)));ph=np.trace(goal.conj().T@V)/4
        err=np.linalg.norm(V-ph*goal);assert abs(abs(ph)-1)<1e-12 and err<1e-11
        errors.append(float(err))
    return dict(rest_singlet_multiplicity=1,rest_adjoint_multiplicity=5,channels=[dict(dim=d,c=str(c),swap=s,nonlocal_exchange_rate=str(x)) for d,c,s,x in zip(dims,cs,sign,chi)],
        integer_unit=str(unit),integer_coefficients=ks,ensemble_dimension=rank,parity_cascade_errors=errors,
        note='ZZ coefficient is chi/4; projected cross physical exchange, rest irreps protect encoded subspace; ideal sector maintenance required')

def gauge():
    C=cartan(6);z=(0,)*6;w=(1,0,0,0,0,0);W=Counter({a:1 for a in orbit(w,C)});bar=next(a for a in orbit(tuple(-x for x in w),C) if min(a)>=0)
    roots=orbit(tuple(C[0]),C);ad=next(a for a in roots if min(a)>=0);A=Counter({a:1 for a in roots});A[z]=6
    reps=[z,w,bar,ad];weights=[{z:1},W,Counter({tuple(-x for x in a):m for a,m in W.items()}),A];dual=[0,2,1,3];names=['1','27','27bar','78']
    from functools import lru_cache
    @lru_cache(None)
    def inv(t):
        a={z:1}
        for i in t:a=tensor(a,weights[i],C)
        return a.get(z,0)
    def sing(t):return inv(tuple(sorted(t)))
    T=np.array([[[sing((dual[i],j,k)) for k in range(4)] for j in range(4)] for i in range(4)])
    assert T[0,1,2]==1 and T[1,2,2]==1
    # Full 4-valent vertex table, not just center conservation.
    bundles=list(product(range(4),repeat=2));M=[]
    for q in range(4):
        M.append(np.array([[sing((dual[a],dual[b],c,d,q)) for c,d in bundles] for a,b in bundles],dtype=object))
    neutral=np.array([[int((sum([i==1 for i in (c,d)])-sum([i==2 for i in (c,d)])-sum([i==1 for i in (a,b)])+sum([i==2 for i in (a,b)]))%3==0) for c,d in bundles] for a,b in bundles])
    assert not np.any(np.array(M[0],int)*(1-neutral))
    dims=[dict(L=L,pure_gauge=int(np.trace(np.linalg.matrix_power(M[0],L))),charged_pair=int(np.trace(M[1]@np.linalg.matrix_power(M[0],L-2)@M[2]))) for L in range(2,7)]
    # Normalize electric energies to C27, use integer units of 1/13.
    e=[0,13,13,18];cost=[e[a]+e[b] for a,b in bundles]
    def solve(L,r,mu=None):
        best=10**9
        for start in range(16):
            dp={start:0}
            for i in range(L):
                q=1 if i==0 else 2 if i==r else 0;nxt={}
                for a,v in dp.items():
                    for b in range(16):
                        if i==L-1 and b!=start:continue
                        # with dynamical matter, choose 0,27,bar27 independently at each vertex
                        opts=[0] if mu is None else [0,1,2]
                        for m in opts:
                            legs=(dual[bundles[a][0]],dual[bundles[a][1]],*bundles[b],q,m)
                            if not sing(legs):continue
                            val=v+cost[b]+(0 if m==0 else mu)
                            nxt[b]=min(nxt.get(b,10**9),val)
                dp=nxt
            best=min(best,dp.get(start,10**9))
        return best
    count=0
    # cache all local admissibility before DP; many 6-factor decompositions expensive,
    # but no more than 84 multisets. For nonzero matter+source, use pair fusion matching.
    rows=[]
    for L in (3,4,5,6,8,10):
        for r in range(1,L//2+1):
            v=solve(L,r);assert v==13*r
            for m in (7,13,26):
                a=solve(L,r,m);assert a==min(v,2*m);count+=1
            rows.append(dict(L=L,r=r,electric_units=v))
    # single-link circle pure gauge character multiplication, projected 4-rep truncation
    N=np.array([[tensor({r:1},W,C).get(s,0) for r in reps] for s in reps],int)
    assert np.array_equal(N,[[0,0,1,0],[1,0,0,1],[0,1,0,0],[0,0,1,0]])
    spectra=[]
    for L in (3,6,12):
        H=L*np.diag(np.array(e)/13)-(N+N.T)/2
        spectra.append(dict(L=L,energies=np.linalg.eigvalsh(H).tolist()))
    return dict(reps=names,trivalent_tensor=T.tolist(),four_valent_nonzero=int(np.count_nonzero(M[0])),center_allowed=int(neutral.sum()),max_singlet_multiplicity=int(np.max(M[0])),
        dimensions=dims,static_checks=count,static_rows=rows,center_string='min(r,L-r) C27; dynamical screening min(r,L-r,2m/C27)',wilson_fundamental_matrix=N.tolist(),pure_ring_spectrum=spectra)
def meson():
    # One distinguishable 27 and 27bar particle, one nonwinding string
    # on an open chain. Normalized open Wilson line maps exactly to next
    # string under covariant matter hopping by matrix multiplication.
    # Coincident endpoint state is on-site singlet. Infinite-chain CM
    # Fourier transform yields a relative-coordinate discrete Stark problem.
    from scipy.linalg import eigh_tridiagonal
    from math import cos,pi
    rows=[];ell=np.arange(-24,25)
    for t in (.025,.05,.1,.2):
        energies=[]
        for k in np.linspace(0,pi,9):
            h=-2*t*cos(k/2)
            ev=eigh_tridiagonal(abs(ell).astype(float),np.full(len(ell)-1,h),select='i',select_range=(0,0),eigvals_only=True)[0]
            pred=-4*t*t*(1+cos(k));energies.append(dict(momentum=float(k),energy=float(ev),second_order=pred))
        band=energies[-1]['energy']-energies[0]['energy']
        assert abs(band-8*t*t)<160*t**4
        rows.append(dict(hopping=t,bandwidth=band,predicted_bandwidth=8*t*t,dispersion=energies))
    return dict(string_tension=1,relative_coordinate_cutoff=24,meson_effective_hopping='2 t^2 / sigma',scan=rows,
        caveat='one pair, no winding or pair creation; exact Wilson-line hopping on open chain, infinite-chain relative-coordinate cutoff for spectrum')
if __name__=='__main__':
    import json
    print(json.dumps(dict(dark=dark(),gauge=gauge(),meson=meson()),indent=2,default=int))
