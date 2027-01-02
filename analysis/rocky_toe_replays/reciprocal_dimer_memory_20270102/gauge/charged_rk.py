"""Finite charge-fugacity RK controls: connectivity, exact charge density and spectral f-sum."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,deque
import itertools as I,math,json
from mobile import graph,charges
def enumerate_states(edges,V):
    E=len(edges);allbits={}
    for mask in range(1<<E):
        q=[-3]*(V//2)+[3]*(V//2)
        for k,(u,v)in enumerate(edges):
            if mask>>k&1:q[u]+=1;q[v]-=1
        if max(map(abs,q))<=1: allbits[mask]=sum(x*x for x in q)//2
    return allbits
def connected(states,E):
    s=next(iter(states));seen={s};todo=deque([s]);edges=0
    while todo:
        x=todo.popleft()
        for i in range(E):
            y=x^(1<<i)
            if y not in states:continue
            edges+=1
            if y not in seen:seen.add(y);todo.append(y)
    assert len(seen)==len(states)
    return edges//2
def rk(L):
    sites,edges=graph((L,1,1));V=2*L;E=len(edges);states=enumerate_states(edges,V)
    K=Counter(states.values());num_edges=connected(states,E)
    # O(k) dimensionless normalization omitted: ratio independent. Modes k=0,pi (L even) each real.
    data=[]
    for a in (F(1),F(1,2),F(1,10)):
        z=a*a;Z=sum(n*z**c for c,n in K.items());vac=F(K[0],1)/Z
        rho=sum(n*2*c*z**c for c,n in K.items())/(V*Z)
        # matching injection and conditional exact bound
        assert vac <= (1+z)**(-L) and rho>=z/(1+z)
        for k in (0,1)if L==2 else (0,):
            def O(x):return sum(((-1)**(j*k))*(((x>>(7*j+2))&1)-((x>>(7*j+5))&1)) for j in range(L))
            mean=sum(z**m*O(x)for x,m in states.items())/Z
            variance=sum(z**m*(O(x)-mean)**2 for x,m in states.items())/Z
            # x<y only. For RK positive two-state term offdiag -1 the f-sum is sum sqrt(p_x p_y)|delta O|^2.
            fs=F(0);pair_terms=0;charge_move_terms=0
            for x,m in states.items():
                for j in range(L):
                    for i in (2,5):
                        bit=7*j+i;y=x^(1<<bit)
                        if y<=x or y not in states:continue
                        v=states[y]
                        assert abs(O(x)-O(y))==1
                        fs+=a**(m+v)
                        if m==v:charge_move_terms+=1
                        else:pair_terms+=1
            fs/=Z
            assert mean==0 and variance>0 and fs>0
            data.append(dict(fugacity=str(z),mode='zero'if k==0 else 'pi',vacuum_probability=str(vac),neutral_upper=str((1+z)**(-L)),charge_density=str(rho),density_lower=str(z/(1+z)),variance=str(variance),f_sum=str(fs),f_sum_float=float(fs),normalized_first_moment=str(fs/variance),pair_transitions=pair_terms,motion_transitions=charge_move_terms))
    return dict(L=L,states=len(states),switch_edges=num_edges,charge_pair_partition=dict(K),data=data)
def main():
    edges=list(I.product(range(4),range(4,8)));phys=enumerate_states(edges,8);ge=connected(phys,len(edges))
    out=dict(K44=dict(physical_states=len(phys),switch_edges=ge,charge_pair_partition=dict(Counter(phys.values()))),tubes=[rk(L)for L in (1,2)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('K44',out['K44']);print('tubes',out['tubes'])
if __name__=='__main__':main()
