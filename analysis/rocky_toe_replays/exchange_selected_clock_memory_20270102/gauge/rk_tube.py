"""Exact compact RK transfer response on arbitrarily long Lx1x1 doubled-cubic tubes."""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import math,json,numpy as np
import sympy as sy
T=np.array([[10,10],[10,5]],dtype=object)
def p2(a,b,L,R,Z):return F(T[a,b]*R[b,a],Z)
def p3(a,b,c,L,R,Z):return F(T[a,b]*T[b,c]*R[c,a],Z)
def finite(L):
    Z=int(np.trace(np.linalg.matrix_power(T,L)));R2=np.linalg.matrix_power(T,L-1);R3=np.linalg.matrix_power(T,L-2)
    V=F(0);P=F(0)
    for a,b in product(range(2),repeat=2):
        t=3-a-b
        V+=p2(a,b,L,R2,Z)*F(t*(5-t),20)
    for a,b,c in product(range(2),repeat=3):
        t=3-a-b;u=3-b-c
        p=F((5-t)*(5-u)if b else t*u,25)
        P+=p3(a,b,c,L,R3,Z)*p
    assert F(1,5)<=V<=F(3,10)
    q=2*math.pi/L;a=2*(1-math.cos(q));bound=float(P/(2*V))*a
    return dict(L=L,states=str(Z),variance=float(V),flippability=float(P),fsum_K=float(P)*a/2,
        mean_spectral_energy_bound_K=bound,bound_over_q_squared=bound/q**2)
def exact_infinite():
    lam=(15+5*sy.sqrt(17))/2;u=sy.Matrix([10,lam-10]);u=u/sy.sqrt((u.T*u)[0])
    V=0;P=0
    for a,b in product(range(2),repeat=2):
        t=3-a-b;V+=u[a]*u[b]*int(T[a,b])/lam*sy.Rational(t*(5-t),20)
    for a,b,c in product(range(2),repeat=3):
        t=3-a-b;w=3-b-c
        P+=u[a]*u[c]*int(T[a,b]*T[b,c])/lam**2*sy.Rational((5-t)*(5-w)if b else t*w,25)
    V=sy.simplify(sy.radsimp(V));P=sy.simplify(sy.radsimp(P));C=sy.simplify(sy.radsimp(P/(2*V)))
    return dict(transfer_per_site=str(lam),variance_exact=str(V),variance=float(V),flippability_exact=str(P),flippability=float(P),
                mean_energy_coefficient_exact=str(C),mean_energy_coefficient=float(C))
def main():
    # Explicit Gauss basis and loop graph for small tubes verifies exact transfer result and f-sum.
    from frozen import cycles
    D=7;C=cycles(4);checks=[]
    for L in (2,3,4):
        states=[]
        for s in product([0,1],repeat=L):
            choices=[]
            inds=[0,2,3,5,6]
            from itertools import combinations
            for x in range(L):
                a=s[x];b=s[(x-1)%L];choices.append([((a<<1)|(b<<4)|sum(1<<i for i in I))for I in combinations(inds,3-a-b)])
            for row in product(*choices):states.append(sum(v<<(7*x)for x,v in enumerate(row)))
        assert len(states)==int(np.trace(np.linalg.matrix_power(T,L)));lookup=set(states)
        coeff=np.exp(2j*np.pi*np.arange(L)/L)/np.sqrt(2*L)
        def obs(state):return sum(coeff[x]*(((state>>(7*x+2))&1)-((state>>(7*x+5))&1))for x in range(L))
        masks=[]
        for x,c in product(range(L),C):
            plus=minus=0
            for y,i,a in c:
                bit=1<<(7*((x+y[0])%L)+i)
                if a==1:plus|=bit
                else:minus|=bit
            if plus.bit_count()==2 and minus.bit_count()==2 and not plus&minus:masks.append((plus,minus))
        vals={s:obs(s)for s in states};mean=sum(vals.values())/len(states);V=sum(abs(v-mean)**2 for v in vals.values())/len(states)
        f=0.;seen=set()
        # connected components and static kernel overlap directly, for positive-energy fraction diagnostic
        parent={s:s for s in states}
        def find(s):
            while parent[s]!=s:
                parent[s]=parent[parent[s]];s=parent[s]
            return s
        for s in states:
            for p,m in masks:
                if ((s&p)==p and not s&m)or((s&m)==m and not s&p):
                    n=s^(p|m);assert n in lookup;f+=abs(vals[s]-vals[n])**2/(2*len(states))
                    x,y=find(s),find(n)
                    if x!=y:parent[x]=y
        comps={}
        for s in states:
            a=find(s);count,v=comps.get(a,(0,0j));comps[a]=(count+1,v+vals[s]-mean)
        kernel=sum(abs(v)**2/n for n,v in comps.values())/len(states)
        r=finite(L);assert abs(V-r['variance'])<1e-9 and abs(f-r['fsum_K'])<1e-9
        checks.append(dict(L=L,states=len(states),components=len(comps),variance=V,fsum_K=f,zero_energy_fraction=kernel/V))
    results=[finite(L)for L in [2,3,4,8,16,32,64,128,256]]
    out=dict(scope='Uniform all-Wx=0 RK ground (including components and all transverse windings) in thin Lx1x1 quotient; no bulk photon conclusion; weighted spectrum includes exact zero modes',small_checks=checks,finite=results,infinite=exact_infinite())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['small_checks']);print(out['infinite'])
if __name__=='__main__':main()
