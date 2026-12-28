"""Local, reversible finite-window counting and causal-geometry controls."""
from math import comb,pi
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
import json

def register(N):
    # Two random direction bits per layer. Integer words, no probabilities stored.
    # Every fresh layer is added reversibly. Source label is carried as a relative displacement.
    n=2*N+1
    def add(x,y,sign):
        for axis in [0,1]:
            for d in (-1,1):
                y+=sign*np.roll(x,d,axis)
    layers=[np.zeros((n,n),dtype=np.int64) for _ in range(N+1)]
    layers[0][N,N]=1
    for j in range(N):
        add(layers[j],layers[j+1],1)
        assert layers[j+1].sum()==4**(j+1)
    count=int(layers[N][N,N])
    assert count==comb(N,N//2)**2 and N%2==0
    # A 32-bit local counter for all returning words.
    acc=0
    mod=2**32
    acc=(acc+count)%mod
    for j in reversed(range(N)):
        add(layers[j],layers[j+1],-1)
        assert not layers[j+1].any()
    assert acc==count
    return dict(N=N,accepted=acc,prob=acc/4**N)

def ordinate(r,t):
    return 24*pi*quad(lambda u:ive(r,2*u)*ive(0,2*u)**2,0,t,epsabs=1e-11)[0]

def memory(t):
    v=[ordinate(j,t) for j in range(10)]
    inside=[i for i,z in enumerate(v) if z>=1]
    j=max(inside) if inside else -1
    root=j+(v[j]-1)/(v[j]-v[j+1]) if j>=0 else None
    return dict(t=t,axis_return_potential=v,r_linear=root,
                negative_density_witness=2*v[2]-v[1])

def shell(d,T,n):
    return quad(lambda t:t**n*ive(0,2*t)**d,T,2*T,epsabs=1e-20)[0]

def scaling(d):
    return dict(d=d,decay=[np.log2(shell(d,2000,k)/shell(d,1000,k)) for k in (0,1)],
                predicted=[1-d/2,2-d/2],graviton_modes=(d+1)*(d-2)//2)

def pulse():
    # Conserved one-way register stream sampled at fixed advanced time.
    packet=[comb(16,j) for j in range(17)]
    emitted=0
    radii=[]
    cells=np.array([0]*32+packet[::-1],dtype=int)
    for j in range(17):
        emitted+=int(cells[-1])
        cells=np.r_[0,cells[:-1]]
        assert emitted+cells.sum()==2**16
        mass=3*emitted/2**16
        # Solve the discrete radial flux recurrence, anchored at a large outer radius.
        r=np.arange(.25,64.01,.25)
        phi=np.cumsum((2*mass*.25/(r[1:]*r[:-1]))[::-1])[::-1]
        assert np.max(abs(phi-2*mass*(1/r[:-1]-1/r[-1])))<1e-12
        radii.append([j,2*mass,2*mass/(1+2*mass/r[-1])])
    return radii

if __name__=='__main__':
    a=[memory(t) for t in (.001,.1,.5,2,8,32,128,512)]
    b=[scaling(d) for d in range(2,7)]
    assert all(max(abs(np.subtract(k['decay'],k['predicted'])))<.002 for k in b)
    print(json.dumps(dict(register=[register(i) for i in [4,8,12,16]],
        horizons=a,dimensions=b,null_packet=pulse()),indent=2))
