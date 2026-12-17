"""Linearized spin-two propagation on the reconstructed internal graph."""
from pathlib import Path
import json
import numpy as np
from itertools import combinations
import sympy as s

def fp(k,m2,tuning=1):
    eta=s.diag(-1,1,1,1)
    k=s.Matrix(k)
    terms=[]
    for i in range(4):
        for j in range(i,4):
            h=s.zeros(4)
            h[i,j]=h[j,i]=1
            tr=s.trace(eta*h)
            dot=(k.T*eta*k)[0]
            w=h*eta*k
            K=(dot+m2)*h-k*w.T-w*k.T+tr*k*k.T
            K+=eta*((k.T*eta*w)[0]-(dot+m2*tuning)*tr)
            assert K==K.T
            if not m2:assert K*eta*k==s.zeros(4,1)
            terms.append([K[a,b] for a in range(4) for b in range(a,4)])
    return 10-s.Matrix(terms).rank()

def run():
    code=json.loads(Path(__file__).with_name('toe_20261217_holocycle.json').read_text())['stats']['phase_gate']
    masks=list(code['triads'].values())
    def phase(v):return sum((u&v)==u for u in code['monomials'])%2
    A=np.array([[phase(x^y) for x in masks] for y in masks])
    I=np.eye(40,dtype=int)
    L=12*I-A
    assert np.array_equal(L@(L-10*I)@(L-16*I),0*I)
    P=[np.ones((40,40))/40,(A+4*I-.4)/6,(2*I-A+.25)/6]
    assert np.allclose(sum(P),I)
    for p,m in zip(P,[0,10,16]):
        assert np.allclose(p@p,p) and np.allclose(L@p,m*p)
    cliques=[q for q in combinations(range(40),4) if all(A[i,j] for i,j in combinations(q,2))]
    assert len(cliques)==40
    def alpha(v):
        return np.array([160/3*v@p@v for p in P[1:]])
    uniform=np.ones(40)/40
    for q in cliques:
        v=I[list(q)].mean(0)
        assert np.allclose(alpha(v),[12,0])
    assert np.allclose(alpha(I[0]),[32,20])
    assert np.allclose(alpha(uniform),0)
    assert np.allclose(alpha(uniform+(v-uniform)/np.sqrt(12)),[1,0])
    null=[fp([2,0,0,0],0),fp([1,1,0,0],0),fp([2,0,0,0],1),fp([1,0,0,0],1)]
    assert null==[4,6,0,5]
    # Repeat the pole check at the actual squared masses.
    assert all(fp([s.sqrt(m),0,0,0],m)==5 for m in [10,16])
    # TT wavepacket on a single site, zero initial velocity
    times=np.linspace(0,20,101)
    k=.7
    def wave(t,order=0):
        return sum(p[:,0]*np.sqrt(k*k+m)**order*np.cos(t*np.sqrt(k*k+m)+order*np.pi/2)
                   for p,m in zip(P,[0,10,16]))
    E=[]
    for t in times:
        h=wave(t)
        assert np.allclose(wave(t,2)+(L+k*k*I)@h,0,atol=1e-11)
        E.append(wave(t,1)@wave(t,1)+h@(L+k*k*I)@h)
    assert np.ptp(E)<1e-11
    force=[]
    for u in (.5,1,2,5,10):
        z=u*4/np.sqrt(10)
        force.append([u,32*(1+u)*np.exp(-u)+20*(1+z)*np.exp(-z),12*(1+u)*np.exp(-u)])
    return dict(nullities=null,internal_multiplicities=[round(p.trace()) for p in P],
                physical_modes=2+39*5,energy_spread=np.ptp(E),point_clique_force_excess=force,
                unit_profile_min_mass_meV=.1973269804*1000/38.6)
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
