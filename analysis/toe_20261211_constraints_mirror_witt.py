"""Nonlinear constraint selection, finite lattice locality obstruction,
Wilson-slab atomic pole comparator, and structured Witt-code preparation."""
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from itertools import combinations
from math import sqrt,acos,comb
from fractions import Fraction as F

def gravity():
    # Continuum H_beta bracket derivative-of-lapse part.
    beta=sp.symbols('beta',real=True);p=sp.symbols('p',real=True)
    pi=sp.diag(0,p,p);Nxx=sp.symbols('Nxx');Hess=sp.diag(Nxx,0,0)
    term=sp.expand(sp.trace((pi-beta*sp.trace(pi)*sp.eye(3))*(sp.trace(Hess)*sp.eye(3)-Hess)))
    assert sp.expand(term-2*p*Nxx*(1-2*beta))==0
    # flat 3-torus, pi^yy=pi^zz=cos x, divergence zero.
    x=sp.symbols('x',real=True);N=1;M=sp.cos(x);tr=2*sp.cos(x)
    defect=sp.integrate(2*(1-2*beta)*tr*(M*sp.diff(N,x,2)-N*sp.diff(M,x,2)),(x,0,2*sp.pi))*4*sp.pi**2
    assert sp.expand(defect-16*sp.pi**3*(1-2*beta))==0
    # finite pointwise algebra: D(e_i)=D(e_i^2)=2e_i D(e_i) implies zero.
    # [fD,gD] produces two-step shifts; exact closure of local row-difference operators.
    rows=[]
    for n in (5,7,11,17):
        S=np.roll(np.eye(n,dtype=np.int64),-1,axis=1);D=S-np.eye(n,dtype=np.int64)
        A={(i,(i-1)%n):np.diag(np.eye(n,dtype=np.int64)[i])@D for i in range(n)}
        for i in range(n):
            for dist in range(2,n):
                j=(i-dist+1)%n;k=(i-dist)%n
                L=A[i,j];R=A[j,k];C=L@R-R@L+L
                v=np.zeros((n,n),dtype=np.int64);v[i,k]=1;v[i,i]=-1
                assert np.array_equal(C,v);A[i,k]=C
        assert len(A)==n*(n-1) and all(np.all(a.sum(1)==0) for a in A.values())
        # rank from independent off-diagonal entries
        rows.append(dict(n=n,local_generators=n,closure_dimension=len(A),maximum_directed_range=n-1))
    # Information Hessian vs ADM homogeneous split.
    a=sp.symbols('a');s1,s2=sp.symbols('s1 s2');B=sp.diag(s1,s2,-s1-s2);V=2*a*sp.eye(3)+B
    fisher=sp.expand(sp.trace(V*V)/2);dewitt=sp.expand((sp.trace(V*V)-sp.trace(V)**2)/2)
    assert sp.expand(fisher-6*a*a-sp.trace(B*B)/2)==0 and sp.expand(dewitt+12*a*a-sp.trace(B*B)/2)==0
    return dict(beta_selected="1/2",bracket_defect=str(defect),lattice_lie_closure=rows,fisher=str(fisher),dewitt=str(dewitt))

def mirror():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    gam=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Z,I),np.kron(Y,I)]
    for i in range(5):
        for j in range(5):assert np.array_equal(gam[i]@gam[j]+gam[j]@gam[i],2*(i==j)*np.eye(4))
    # atomic G(z)=(7/8)/(z-7)+(1/8)/(z+1), inverse=z-6-7/z.
    z=sp.symbols('z');assert sp.simplify(1/(sp.Rational(7,8)/(z-7)+sp.Rational(1,8)/(z+1))-(z-6-7/z))==0
    def slab(L,k,aux):
        a=4*L;H=np.zeros((a+4*aux,a+4*aux),complex)
        h=sum(np.sin(ki)*g for ki,g in zip(k,gam))+(.4+sum(1-np.cos(ki) for ki in k))*gam[3]
        t=(-gam[3]-1j*gam[4])/2
        for i in range(L):
            H[4*i:4*i+4,4*i:4*i+4]=h
            if i+1<L:H[4*i:4*i+4,4*i+4:4*i+8]=t;H[4*i+4:4*i+8,4*i:4*i+4]=t.conj().T
        if aux:H[a-4:a,a-4:a]+=6*np.eye(4);H[a-4:a,a:]=sqrt(7)*np.eye(4);H[a:,a-4:a]=sqrt(7)*np.eye(4)
        return H
    rows=[]
    for L in (8,12,16,24):
        for aux in (False,True):
            H=slab(L,[0,0,0],aux);ev,U=eigh(H);sel=np.argsort(abs(ev))[:4];W=U[:,sel]
            pos=np.repeat(np.arange(L+aux),4);p,V=eigh(W.conj().T@(pos[:,None]*W));W=W@V
            Ds=[]
            for a in range(3):
                D=np.zeros_like(H);D[:4*L,:4*L]=np.kron(np.eye(L),gam[a]);Ds.append(W.conj().T@D@W)
            loc=[];chir=[];vel=[];term=[]
            for idx in (slice(0,2),slice(2,4)):
                ds=[d[idx,idx] for d in Ds];chir.append(float(np.trace(ds[0]@ds[1]@ds[2]).imag/2))
                vel.append(float(np.sqrt(np.trace(ds[0]@ds[0]).real/2)))
                weight=np.sum(abs(W[:4*L,idx].reshape(L,4,2))**2,axis=(1,2))/2
                loc.append(int(np.argmax(weight)));term.append(float(weight[-1]))
            assert loc==[0,L-1-int(aux)] and chir[0]>.99 and chir[1]<-.7
            if aux:assert abs(vel[1]-25/28)<1e-5
            rows.append(dict(layers=L,atomic_pole=aux,near_zero_splitting=float(max(abs(ev[sel]))),physical_edge_peaks=loc,chirality_determinants=chir,projected_speeds=vel,terminal_weights=term))
    # Original cluster H has gap20; number-breaking invariant quartic V.
    # ||sum B^dag^2+h.c.||<=2*10*16^2=5120.
    strength=F(1,1000);gap=20-2*5120*strength
    assert gap==F(244,25)>0
    return dict(atomic_inverse="z-6-7/z",wilson_slab=rows,quartic_U1_breaking_strength=str(strength),certified_gap_lower=str(gap),residual_number_symmetry="Z4",original_Weyl_U1_cubic_anomaly=16,original_Weyl_U1_gravitational_anomaly=16)

def witt():
    from toe_20261211_mathieu_projective_erasure_codes import perm,orbital
    n=11;gens=[perm(11,[(1,2,3,4,5,6,7,8,9,10,11)]),perm(11,[(3,7,11,8),(4,10,5,6)])]
    lab,reps,sz=orbital(n,5,gens);assert sz==[396,66]
    B=np.array(lab)==2;A=np.array(lab)>0
    blocks=set(np.flatnonzero(B));seeds=[]
    def shift(x):return ((x<<1)&2047)|(x>>10)
    while blocks:
        b=min(blocks);seeds.append(int(b));orb=set()
        for i in range(11):orb.add(b);b=shift(b)
        assert len(orb)==11 and orb<=blocks;blocks-=orb
    assert len(seeds)==6
    # Exact counter-controlled Dicke preparation: at step k, chosen weight h.
    state=np.zeros(2048);state[0]=1;rot=[];det=0
    for k in range(11):
        bit=1<<(10-k)
        for h in range(max(0,5-(11-k)),min(5,k)+1):
            p=F(5-h,11-k)
            if 0<p<1:rot.append(dict(step=k,count=h,probability=str(p)))
            if p==1:det+=1
        for u in range(0,2048,2*bit):
            if not state[u]:continue
            h=u.bit_count();p=(5-h)/(11-k)
            state[u],state[u+bit]=state[u]*sqrt(1-p),state[u]*sqrt(p)
    D=A.astype(float)/sqrt(462);assert np.max(abs(state-D))<1e-15
    assert len(rot)==30 and det==5
    # Exact phase-adjusted two Grover steps.
    c=-5/51+7*sqrt(854)/204;phi=acos(c)
    x=sp.symbols('x');root=-sp.Rational(5,51)+7*sp.sqrt(854)/204
    assert sp.simplify(-1224*root**2-240*root+1219)==0
    def marked(v,z):return v*np.where(B,z,1)
    def diff(v,z):return v+(z-1)*D*np.vdot(D,v)
    v=diff(marked(D,-1),-1);v=diff(marked(v,np.exp(1j*phi)),np.exp(1j*phi))
    assert abs(np.linalg.norm(v[B])**2-6/7)<1e-14
    a=v[np.flatnonzero(A&~B)[0]];b=v[np.flatnonzero(B)[0]];last=-a/abs(a)*abs(b)/b
    v=marked(v,last);target=np.where(B,-6,np.where(A,1,0))/sqrt(2772)
    err=float(np.linalg.norm(v-target*a/abs(a)));assert err<1e-13
    return dict(block_orbit_seeds=seeds,block_count=66,rotations_per_Dicke=len(rot),deterministic_flips_per_Dicke=det,rotations_full=150,marked_phase_calls=3,
        diffusions=2,phi=phi,final_phase=float(np.angle(last)),state_error=err,conditional_rotations=rot,workspace_counter_bits=3)
if __name__=='__main__':
    import json
    print(json.dumps(dict(gravity=gravity(),mirror=mirror(),witt=witt()),indent=2))
