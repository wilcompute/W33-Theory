"""Actual E6 cubic -> Spin11 pair algebra -> exact mirror onsite gap, finite mediator and slab bounds."""
from itertools import product,combinations,permutations
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import json
from scipy.sparse import coo_matrix

def cubic_pair():
    ix=lambda b,i,j:9*b+3*i+j
    def eps(p):return (-1)**sum(a>b for i,a in enumerate(p)for b in p[i+1:])
    F={}
    for b in range(3):
        for p in permutations(range(3)):F[tuple(sorted(ix(b,i,p[i])for i in range(3)))]=eps(p)
    for a,b,c in product(range(3),repeat=3):F[tuple(sorted([ix(0,a,b),ix(1,b,c),ix(2,c,a)]))]=-1
    assert len(F)==45
    sing=0
    pairs=[(tuple(i for i in m if i!=sing),s)for m,s in F.items()if sing in m]
    assert len(pairs)==5
    vec=sorted(set(i for p,s in pairs for i in p));spin=[i for i in range(27)if i not in vec+[sing]]
    assert len(vec)==10 and len(spin)==16
    Bs={}
    for a in vec:
        B=np.zeros((16,16),complex)
        for m,s in F.items():
            if a in m and all(i in spin for i in m if i!=a):
                i,j=[spin.index(i)for i in m if i!=a];B[i,j]=B[j,i]=s
        assert np.count_nonzero(B)==8
        Bs[a]=B
    B=[]
    for (a,b),s in pairs:
        B.extend([Bs[a]+s*Bs[b],1j*(Bs[a]-s*Bs[b])])
    B=np.array(B);I16=np.eye(16)
    assert all(np.array_equal(x,x.T)for x in B)
    # The real vector metric chosen by the singlet Hessian is
    # v+=(x+iy)/√2, v−=s(x−iy)/√2.
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(B[a]@B[b].conj().T+B[b]@B[a].conj().T,2*(a==b)*I16)
    G=np.array([np.block([[np.zeros((16,16)),b],[b.conj().T,np.zeros((16,16))]])for b in B])
    I32=np.eye(32)
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(G[a]@G[b]+G[b]@G[a],2*(a==b)*I32)
    # Compact Hermitian generators in one-particle Nambu space.
    # J_ab = -i G_a G_b/2, J_a,10 = G_a/2 (indices 0..10).
    J={}
    for a,b in combinations(range(11),2):
        J[a,b]=-1j*G[a]@G[b]/2 if b<10 else G[a]/2
    assert len(J)==55
    def j(a,b):
        if a==b:return np.zeros((32,32),complex)
        return J[a,b] if a<b else -J[b,a]
    count=0
    for (a,b),(c,d) in combinations(J,2):
        # [J_ab,J_cd]=i(δ_ac J_bd−δ_ad J_bc−δ_bc J_ad+δ_bd J_ac)
        lhs=j(a,b)@j(c,d)-j(c,d)@j(a,b)
        rhs=1j*((a==c)*j(b,d)-(a==d)*j(b,c)-(b==c)*j(a,d)+(b==d)*j(a,c))
        assert np.array_equal(lhs,rhs);count+=1
    for a,b in combinations(range(10),2):
        x=J[a,b]
        assert np.array_equal(x[:16,:16],-x[16:,16:].T)
    assert np.array_equal(sum(x@x for x in J.values()),55/4*I32)
    assert np.array_equal(sum(J[k]@J[k]for k in J if k[1]<10),45/4*I32)
    # Exact one-dimensional joint weight projections, signs represent 2λ.
    K=[2*J[2*i,2*i+1]for i in range(5)]
    assert all(np.array_equal(x@x,I32)for x in K)
    assert all(np.array_equal(x@y,y@x)for x,y in combinations(K,2))
    weights=[]
    for s in product([-1,1],repeat=5):
        P=I32.copy()
        for k,v in zip(K,s):P=P@(I32+v*k)
        assert np.trace(P)==32 and np.array_equal(P@P,32*P)
        weights.append(s)
    assert len(weights)==32
    # Spin10 centre chirality matrices act with conjugate phases on
    # Nambu particle/hole. Original a,b have the same spinor centre phase.
    Zc=np.eye(32,dtype=complex)
    for a in range(0,10,2):
        Zc=Zc@(2j*J[a,a+1])  # exp(i*pi*J_ab) = 2i J_ab
    assert np.array_equal(Zc@Zc,-I32)
    assert np.array_equal(Zc[:16,:16],Zc[0,0]*I16)
    assert np.array_equal(Zc[16:,16:],Zc[0,0].conjugate()*I16)
    return dict(vector_pairs=[[list(p),s]for p,s in pairs],spinor_coordinates=spin,vector_coordinates=vec,
                cubic_pair_nonzeros=[int(np.count_nonzero(Bs[a]))for a in vec],clifford_checks=100,
                spin11_commutator_checks=count,spin11_cartan_weights_twice=weights,
                spin10_centre_nambu_phases=[str(Zc[0,0]),str(Zc[-1,-1])]),G,J

from math import comb,sqrt
from scipy.linalg import expm

def Cb(l):return sum(x*(x+d) for x,d in zip(l,[9,7,5,3,1]))
def Cd(l):return sum(x*(x+d) for x,d in zip(l,[8,6,4,2,0]))
def dimB(l):
    rho=[Q(x,2) for x in [9,7,5,3,1]]
    v=[l[i]+rho[i] for i in range(5)];p=Q(1)
    for i in range(5):p*=v[i]/rho[i]
    for i,j in combinations(range(5),2):p*=(v[i]**2-v[j]**2)/(rho[i]**2-rho[j]**2)
    assert p.denominator==1
    return int(p)
def cluster(n):
    s=8*n; hi=[Q(s),0,0,0,0]; odd=[Q(2*s-1,2)]+[Q(1,2)]*4
    E=Cb(hi); O=Cb(odd)-Cd([Q(1,2)]*5)
    assert E==s*(s+9) and E-O==s+Q(13,2)
    assert Q(2*s-1,2)*(Q(2*s-1,2)+9)<E-9
    plus=[Q(2*s+1,2)]+[Q(1,2)]*4
    assert dimB(hi)*32==dimB(plus)+dimB(odd)
    return dict(n=n,full_fock_dimension=2**(32*n),ground_energy=-int(E),many_body_gap=9,odd_gap=str(E-O),odd_ground_energy=str(-O),highest_irrep_dim=dimB(hi),odd_irrep_dim=dimB(odd),single_particle_weight='1/2',zero_slope_magnitude=str(1/(E-O)**2))

def pair():
    dims=[comb(l+9,9)-(comb(l+7,9) if l>=2 else 0) for l in range(9)]
    cp=[Q(136)];cm=[Q(0)]
    for l in range(1,9):
        cm.append(Q(dims[l-1],dims[l])*cp[-1]);cp.append(Q(136-l*(l+8))-cm[-1])
    assert cp[-1]==0 and all(x>0 for x in cp[:-1]) and all(x>0 for x in cm[1:])
    diag=[Q(-2*(136-l*(l+8))) for l in range(9)]
    off2=[cp[l]*cm[l+1] for l in range(8)]
    def inertia(g,e):
        piv=diag[0]-e;neg=int(piv<0);assert piv
        for i in range(8):
            piv=diag[i+1]-e-g*g*off2[i]/piv
            assert piv;neg+=piv<0
        return neg
    # compare exact complement bound across 0 <= g <= 2,
    # maximum grid gap 1/500, nearest-grid error <= (136+60)/1000.
    for i in range(1001):
        g=Q(i,500); out=Q(-1039,4)-60*g
        assert inertia(g,out-Q(1,2))>=1
    # Norm of sum_a J_a tensor J_a <=136; outside lower bound slope -60.
    margin=Q(1,2)-Q(196,1000)
    assert margin==Q(38,125)
    D=np.diag(np.array(diag,float));W=np.diag(np.sqrt(np.array(off2,float)),1);W=W+W.T
    runs=[]
    for g in [0,.1,.2,.5,1,1.5,2]:
        e,V=np.linalg.eigh(D-g*W); prob=V[:,0]**2
        ent=sum(prob*np.log(np.array(dims)/np.maximum(prob,1e-300)))
        runs.append(dict(g=g,energy=float(e[0]),singlet_gap=float(e[1]-e[0]),outside_bound=-259.75-60*g,outside_margin=-259.75-60*g-e[0],entanglement_nats=float(ent),rank_sector_probabilities=prob.tolist()))
    assert abs(runs[-1]['energy']+400)<1e-10
    return dict(rank_dims=dims,raising_strengths=[str(v) for v in cp],lowering_strengths=[str(v) for v in cm],offdiag_squared=[str(v) for v in off2],grid_inertia_checks=1001,global_outside_margin=str(margin),runs=runs)

def gauge(G,J):
    # Arbitrary gauge rotations in Spin10 (unitaries in spinor Nambu rep).
    # Check induced SO10 vector action exists and preserves contractions.
    rng=np.random.default_rng(995); err=0
    for _ in range(32):
        U=expm(1j*sum(c*J[k] for c,k in zip(rng.normal(size=45),[k for k in J if k[1]<10])))
        T=np.einsum('aij,bji->ab',G,np.array([U@h@U.conj().T for h in G]))/32
        err=max(err,np.max(abs(T.imag)),np.max(abs(T.T@T-np.eye(10))),abs(np.linalg.det(T)-1),np.max(abs(np.einsum('ab,aij->bij',T,G)-np.array([U@h@U.conj().T for h in G]))))
    assert err<1e-11
    return dict(vector_covariance_tests=32,max_residual=float(err))

if __name__=='__main__':
    cubic,G,J=cubic_pair()
    print(json.dumps(dict(E6=cubic,cluster=[cluster(n)for n in (1,2,3,4,8)],pair=pair(),gauge=gauge(G,J)),indent=2))
