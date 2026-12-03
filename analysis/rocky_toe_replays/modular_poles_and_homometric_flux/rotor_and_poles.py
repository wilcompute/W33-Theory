#!/usr/bin/env python3
"""Exact stencils, finite-plaquette dynamics, and a supplied harmonic pole control."""
import math
import numpy as np

def ring(S, K, cyclic=False):
    n = 2*S+1
    e = np.arange(-S,S+1)
    R = np.diag(np.ones(n-1),-1)
    if cyclic:
        R[0,-1] = 1
    H = 2*np.diag(e*e) - K/2*(R+R.T)
    B = (R-R.T)/(2j)
    E,U = np.linalg.eigh(H)
    w = np.abs(U.T @ B @ U[:,0])**2
    ix = np.where(w>1e-12)[0][0]
    corr = np.dot(w,np.exp(-1j*(E-E[0])*.7))
    return E[ix]-E[0], w[ix], corr

def exact_wrap_test():
    # Oriented plaquette signs +,+,-,- on bottom,right,top,left.
    sign = (1,1,-1,-1)
    # Four CCW links oriented consistently with the coordinate axes.
    incidence = ((1,0,0,1),(-1,1,0,0),(0,-1,-1,0),(0,0,1,-1))
    # Bottom 00->10, right 10->11, top 01->11, left 00->01.
    div = lambda z: tuple(sum(x*y for x,y in zip(a,z)) for a in incidence)
    from itertools import product
    leaks=hard=0
    for z in product(range(-1,2),repeat=4):
        if any(q%3 for q in div(z)):
            continue
        for d in (-1,1):
            zz=tuple(x+d*y for x,y in zip(z,sign))
            cyc=tuple((x+1)%3-1 for x in zz)
            assert all((a-b)%3==0 for a,b in zip(div(cyc),div(z)))
            if max(map(abs,zz))<=1:
                assert div(zz)==div(z)
                hard+=1
            if div(cyc)!=div(z):
                leaks+=1
    # An isolated open plaquette has no integer-neutral leakage from the
    # neutral cycle basis, because wraps happen in synchrony. An external
    # integer-neutral current through the bottom link breaks this synchrony.
    z=(1,0,0,0)
    one_wrap=tuple((x+y+1)%3-1 for x,y in zip(z,sign))
    charge=tuple(a-b for a,b in zip(div(one_wrap),div(z)))
    assert charge==(-3,3,0,0)
    print("isolated Z3-neutral transitions: hard",hard,"cyclic integer leaks",leaks)
    print("one wrap, external return path keeps initial integer charge zero; delta Q",charge)

def harmonic(L=256):
    # B_z = d_x A_y-d_y A_x, plaquette-centred difference phases cancel here.
    p = 2*np.pi*np.fft.fftfreq(L)
    s = 2*np.sin(p/2)
    sq=s*s
    S2=sq[:,None,None]+sq[None,:,None]+sq[None,None,:]
    np.sqrt(S2,out=S2)
    S2[0,0,0]=np.inf
    C=(sq[:,None,None]+sq[None,:,None])/(2*S2)
    axis = np.fft.ifft(C.mean(axis=(1,2))).real
    print("harmonic Bz along x, target r^4*C ->", -1/math.pi**2)
    for r in (4,8,16,24,32):
        print(r, "%.9f"%axis[r], "%.8f"%(r**4*axis[r]))
    assert abs(16**4*axis[16]+1/math.pi**2)<.002
    # Low-q stable electric-then-magnetic split step dt=.2, c=1.
    print("L  axial omega/q  diagonal omega/q  axial weight/q")
    for l in (8,16,32,64,128,256,512):
        q=2*np.pi/l
        ax=2*np.sin(q/2)
        diag=np.sqrt(3)*ax
        Om=lambda w: 2*np.arcsin(.2*w/2)/.2
        print(l, Om(ax)/q, Om(diag)/(math.sqrt(3)*q), ax/(2*q))
    assert .2*np.sqrt(12)<2

if __name__=='__main__':
    exact_wrap_test()
    for mode,S in (("clock",1),("hard",1),("hard",2),("hard",3),("hard",4),("hard",12)):
        print(mode,S, ring(S,2,mode=="clock"))
    assert abs(ring(4,2)[2]-ring(12,2)[2])<1e-8
    harmonic()

def mixed_stabilizer_replay(L=5,J=.25,a=.4):
    """Sparse syndromes of Z_e and Z_e^2, and a mixed magnetic probe."""
    from itertools import product, combinations
    sites=list(product(range(L),repeat=3))
    step=lambda x,i: tuple((u+(j==i))%L for j,u in enumerate(x))
    C={(x,i):[] for x in sites for i in range(3)}
    G={(x,i):((x,1),(step(x,i),-1)) for x in sites for i in range(3)}
    for x in sites:
        for i,j in combinations(range(3),2):
            p=(x,i,j)
            b=[((x,i),1),((step(x,i),j),1),((step(x,j),i),-1),((x,j),-1)]
            for e,sign in b:
                C[e].append((p,sign))
            balance={}
            for e,sign in b:
                for v,vs in G[e]:
                    balance[v]=balance.get(v,0)+vs*sign
            assert all(x==0 for x in balance.values())
    syndromes={tuple(sorted((p,(sign*k)%3) for p,sign in s)) for s in C.values() for k in (1,2)}
    assert len(syndromes)==6*L**3
    assert all(len(s)==4 for s in syndromes)
    coeff=np.fft.fft(np.array([-1,0,1]))/3
    assert np.allclose(abs(coeff)**2,[0,1/3,1/3])
    q=2*np.pi/512
    sh=2*np.sin(q/2)
    print("mixed probe: exactly orthogonal clock one-link syndromes",len(syndromes))
    print("mixed probe: photon pole",sh,"weight",sh/2,
          "clock pole",12*J,"weight",a*a*(2/3)*sh**2)
    print("clock contact support r=0,+/-x,+/-y; r=0 added weight",8*a*a/3)

if __name__=='__main__':
    mixed_stabilizer_replay()
