"""Finite cyclic, invertible register. Frozen 4-D patch, internal clock and two-copy acceptance."""
from math import comb
from fractions import Fraction
import numpy as np
import json

def closed(k,a,b):
    return comb(2*k,k)*sum(comb(k,j)**2*comb(2*j,j)*comb(2*k-2*j,k-j)*a**(2*j)*b**(2*k-2*j) for j in range(k+1))

def circuit(a,b,n=6):
    # 2n+1 prevents wrap for n steps. Each signed add is reversible modulo a word.
    B=4*(a+b)
    den=B**(n+1)
    assert B**n<2**60
    blank=np.zeros((2*n+1,)*4,dtype=np.int64)
    tape=[blank.copy() for j in range(n+1)]
    tape[0][0,0,0,0]=1
    counter=[0,0]
    gate=[('add',j,1) for j in range(n)]
    gate += [('count',j,1) for j in range(0,n+1,2)]
    gate += [('square',0,1)]
    gate += [('count',j,-1) for j in reversed(range(0,n+1,2))]
    gate += [('add',j,-1) for j in reversed(range(n))]
    pc=0
    def tick(direction):
        nonlocal pc
        if direction==-1: pc=(pc-1)%len(gate)
        kind,j,sign=gate[pc]
        sign*=direction
        if kind=='add':
            for axis,c in enumerate((a,a,b,b)):
                for d in (1,-1):
                    tape[j+1]+=sign*c*np.roll(tape[j],d,axis=axis)
        elif kind=='count':
            value=int(tape[j][0,0,0,0])
            assert value==closed(j//2,a,b)
            counter[0]=(counter[0]+sign*value*B**(n-j))%den
        else:
            counter[1]=(counter[1]+sign*counter[0]**2)%(den**2)
        if direction==1: pc=(pc+1)%len(gate)
    for _ in gate: tick(1)
    assert pc==0 and counter[0]==0 and all(not y.any() for y in tape[1:])
    result=Fraction(counter[1],den**2)
    expected=sum(Fraction(closed(k,a,b),B**(2*k+1)) for k in range(n//2+1))
    assert result==expected**2
    for _ in gate: tick(-1)
    assert pc==0 and counter==[0,0] and all(not y.any() for y in tape[1:])
    return dict(a=a,b=b,ticks=len(gate),capacity=str(result),G=float(expected))

def g(n,h):
    a=np.exp(2*h)
    return sum(closed(k,a,1.)/(4*(1+a))**(2*k+1) for k in range(n//2+1))
if __name__=='__main__':
    results=[circuit(a,b) for a,b in [(1,1),(2,1),(1,2)]]
    check=[]
    for n in (0,2,6,20,80):
        def norm(h): return g(n,h)/g(n,0.)
        delta=.00001
        slope=(np.log(norm(delta))-np.log(norm(-delta)))/(2*delta)
        assert abs(slope+1)<1e-8
        check.append(dict(n=n,slope=slope,finite_ratio=norm(.3)**2*np.exp(.6)))
    print(json.dumps(dict(states=results,tests=check),indent=2))
