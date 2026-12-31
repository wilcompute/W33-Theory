"""Autonomous number-conserving cells: phase-token transport and birth holonomy."""
from itertools import product,combinations
from collections import deque,Counter
from math import comb,factorial,pi,cos
import numpy as np
from scipy.linalg import expm
from scipy.special import jv
import json

def physical():
    states=list(product(range(3),range(3),range(2)));ix={v:i for i,v in enumerate(states)}
    E=np.array([a+b+2*c for a,b,c in states])
    V0=[(0,2,0),(1,2,0),(2,2,0)]
    V1=[(1,1,0),(0,1,1),(1,1,1)]
    for a in range(3):
        assert E[ix[V0[a]]]==E[ix[V1[a]]]==a+2
    assert len(set(V0+V1))==6
    dims=18**2;hop=np.zeros((dims,dims),int);birth=np.zeros_like(hop);contact=np.zeros_like(hop)
    def ii(x,y):return ix[x]*18+ix[y]
    for a,b in product(range(3),repeat=2):
        src=ii(V1[a],V0[b]);dst=ii(V0[b],V1[a])
        hop[src,dst]=hop[dst,src]=1
        src=ii(V0[a],V0[b]);dst=ii(V1[a],V1[b])
        birth[src,dst]=birth[dst,src]=1
        contact[dst,dst]=a*b
    EE=(E[:,None]+E[None,:]).ravel()
    assert all(np.all(X*(EE[:,None]-EE[None,:])==0) for X in [hop,birth,contact])
    return dict(cell_dimension=18,encoded_dimension=6,physical_edge_dimension=dims,
                hop_nonzero=int(np.count_nonzero(hop)),birth_nonzero=int(np.count_nonzero(birth)),
                exact_charge_commutators=[0,0,0])
def moves(x,births=True):
    n=len(x)
    for j in range(n-1):
        a,b=x[j:j+2]
        if a!=b:
            yield x[:j]+(b,a)+x[j+2:],j,'h'
        elif births:
            yield x[:j]+(1-a,1-b)+x[j+2:],j,'b'
def swap(p,j):
    return p[:j]+(p[j+1],p[j])+p[j+2:]
def fixed_tokens():
    checks=0;err=0;cases=[]
    for n in range(2,9):
        for k in range(1,min(3,n-1)+1):
            pats=[tuple(int(j in S) for j in range(n)) for S in combinations(range(n),k)]
            lookup={x:i for i,x in enumerate(pats)}
            x0=pats[0];P={x0:tuple(range(n))};Todo=deque([x0])
            H=np.zeros((len(pats),len(pats)))
            while Todo:
                x=Todo.popleft()
                for y,j,t in moves(x,False):
                    H[lookup[y],lookup[x]]=1
                    b=swap(P[x],j)
                    if y not in P:P[y]=b;Todo.append(y)
                    else:assert P[y]==b
                    checks+=1
            assert len(P)==comb(n,k)
            h=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); t=.713
            U=expm(-1j*t*h);K=expm(-1j*t*H)
            R=[np.flatnonzero(x) for x in pats]
            det=np.array([[np.linalg.det(U[np.ix_(a,b)]) for b in R] for a in R])
            e=float(np.max(abs(K-det)));err=max(err,e);assert e<2e-12
            cases.append((n,k,len(pats),e))
    return dict(cases=cases,permutation_path_checks=checks,determinant_residual=err)
def holonomy():
    out=[];fourth=[]
    for n in range(2,7):
        z=(0,)*n;identity=tuple(range(n));start=(z,identity)
        seen={start};Q=deque([start])
        while Q:
            x,p=Q.popleft()
            for y,j,t in moves(x):
                q=swap(p,j) if t=='h' else p
                v=y,q
                if v not in seen:seen.add(v);Q.append(v)
        loops=[p for x,p in seen if x==z]
        assert len(loops)==factorial(n)//2
        assert all(sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0 for p in loops)
        out.append(dict(n=n,reached=len(seen),vacuum_holonomies=len(loops)))
        # Exact fourth-moment coefficient count by number of births/hops and permutation.
        cur={(z,identity,0):1}
        for _ in range(4):
            nex=Counter()
            for (x,p,b),v in cur.items():
                for y,j,t in moves(x):
                    q=swap(p,j) if t=='h' else p;nex[y,q,b+int(t=='b')]+=v
            cur=nex
        terms={(p,b):v for (x,p,b),v in cur.items() if x==z}
        L=n-1
        assert terms.pop((identity,4))==L*L+2*(L-1)*(L-2)
        assert terms.pop((identity,2),0)==2*(L-1)
        expected={}
        for j in range(n-2):
            p=list(identity);p[j:j+3]=[j+1,j+2,j];expected[tuple(p),2]=1
            p=list(identity);p[j:j+3]=[j+2,j,j+1];expected[tuple(p),2]=1
        assert terms==expected
        fourth.append(dict(n=n,identity_birth4=L*L+2*(L-1)*(L-2),identity_birth2hop2=2*(L-1),
                           cycle_terms=len(terms),each_cycle_coefficient=1))
    return dict(groups=out,fourth=fourth)
def commuting_birth():
    out=[]
    for n in range(2,11):
        # edge activation incidence over F2 (open path): independent edge bits.
        S={}
        for e in product(range(2),repeat=n-1):
            x=[0]*n
            for j,b in enumerate(e):x[j]^=b;x[j+1]^=b
            assert tuple(x) not in S;S[tuple(x)]=sum(e)
        assert len(S)==2**(n-1) and all(sum(x)%2==0 for x in S)
        t=pi/4;psi=np.array([(-1j*np.sin(t))**k*np.cos(t)**(n-1-k) for k in S.values()])
        assert np.max(abs(abs(psi)**2-2**(-(n-1))))<1e-12
        out.append((n,len(S),float(np.max(abs(abs(psi)**2-2**(-(n-1)))))))
    return out
def collision():
    J=.7;g=.9
    clock=np.array([1.,0.,-1.])/np.sqrt(2)
    vals=[]
    for a,b in product(range(3),repeat=2):
        V=g*a*b;t=2*pi/(3*g)
        H=np.array([[V,J,0],[J,0,J],[0,J,V]])
        phi=expm(-1j*t*H)@clock;ideal=np.exp(-1j*V*t)*clock
        err=float(np.linalg.norm(phi-ideal));assert err<1e-12
        vals.append(err)
    CZ=np.exp(-2j*pi*np.outer(np.arange(3),np.arange(3))/3)/3
    sing=np.linalg.svd(CZ,compute_uv=False);assert np.max(abs(sing-1/np.sqrt(3)))<1e-12
    rows=[]
    for V in [-4.,-2.2,3.,6.]:
        for K in [0.,.7,1.2,2.4]:
            q=2*J*cos(K/2);z=q/V;assert abs(z)<1
            f=z**np.arange(96);f/=np.linalg.norm(f)
            H=np.diag([V]+[0.]*95)+q*(np.diag(np.ones(95),1)+np.diag(np.ones(95),-1))
            E=V+q*q/V;err=np.linalg.norm(H@f-E*f);assert err<1e-12
            rows.append((V,K,z,E,float(err)))
    return dict(dark_residual=max(vals),schmidt_values=sing.tolist(),bound_states=rows)
def cone():
    L=201;mid=L//2;J=.8;t=8.3
    h=J*(np.diag(np.ones(L-1),1)+np.diag(np.ones(L-1),-1))
    eig,U=np.linalg.eigh(h);psi=U@(np.exp(-1j*t*eig)*U[mid].conj())
    x=np.arange(L)-mid;exact=(-1j)**x*jv(x,2*J*t)
    err=float(np.max(abs(psi-exact)));assert err<1e-12
    return dict(L=L,time=t,J=J,max_group_velocity=2*J,bessel_residual=err,
                outside_formal_ballistic_radius=float(np.sum(abs(psi[abs(x)>2*J*t])**2)))
if __name__=='__main__':print(json.dumps(dict(physical=physical(),fixed_tokens=fixed_tokens(),
    birth_holonomy=holonomy(),commuting_birth=commuting_birth(),collision=collision(),cone=cone(),all_assertions_passed=True),indent=2))
