"""Exact modular electric phases on periodic compact U(1) link rotors."""
import numpy as np
def shift_line(U,axis):
    return np.roll(U,-1,axis=axis)-U
def form(E,axis):
    # Numerators of H_E= g^2/2 * form for D=3.
    return int(np.sum(E*E)+sum(np.sum(shift_line(shift_line(E[...,j],axis),axis)**2)
                              for j in range(3) if j!=axis))
def plaquette(n,a,b,base):
    e=np.zeros((n,n,n,3),dtype=np.int64)
    za=list(base); za[a]+=1; zb=list(base); zb[b]+=1
    e[(*base,a)]+=1; e[(*(k%n for k in za),b)]+=1
    e[(*(k%n for k in zb),a)]-=1; e[(*base,b)]-=1
    return e
def div(E):
    return sum(E[...,j]-np.roll(E[...,j],1,axis=j) for j in range(3))
def energy_coefficient(n):
    from collections import Counter
    from itertools import product,combinations
    chars=Counter(); norms={}
    def put(v, weight):
        v=v.ravel()
        j=np.flatnonzero(v)
        # cos identifies s and -s.
        sg=int(np.sign(v[j[0]]))
        k=tuple((int(i),sg*int(v[i])) for i in j)
        assert k
        chars[k]+=weight
        norms[k]=int(v@v)
    for base in product(range(n),repeat=3):
        for a,b in combinations(range(3),2):
            p=plaquette(n,a,b,base)
            put(p,3)
            for ax in (a,b):
                put(shift_line(shift_line(p,ax),ax),1)
    assert len(chars)==9*n**3
    assert Counter((chars[k],norms[k]) for k in chars)=={(3,4):3*n**3,(1,32):6*n**3}
    return sum(w*w*norms[k] for k,w in chars.items())//(2*n**3)

def main():
    n=5; rng=np.random.default_rng(37)
    r=0; fail=set()
    for _ in range(256):
        a,b,c=rng.permutation(3); root=rng.integers(0,n,3)
        s=plaquette(n,a,b,root); assert not div(s).any()
        # E physical too: not just cancellation on unconstrained electric configurations.
        E=sum(int(rng.integers(-5,6))*plaquette(n,a,j,rng.integers(0,n,3)) for j in [b,c])
        assert not div(E).any()
        for p in (1,2,3,5,17,257):
            for ax in range(3):
                base=form(E,ax)
                assert (form(E+p*s,ax)-base)%(2*p)==0
                r+=1
                if (form(E+s,ax)-base)%(2*p):fail.add(p)
    assert fail=={2,3,5,17,257}
    for n in (5,6,7):
        assert energy_coefficient(n)==150
        print(f'L={n}: exact electric flux variance per site = 150 (ticks*delta/g^2)^2')
    print(f'{r} exact phase commutations, fundamental plaquette fails individual electric stages at p={sorted(fail)}')
if __name__=='__main__':main()
