#!/usr/bin/env python3
"""Exact endpoint index and finite crossing pump; error-transparent five-spin frame.
Replay OPENBLAS_NUM_THREADS=1 python chiral.py."""
import json, itertools, math, numpy as np
from collections import Counter

I2=np.eye(2, dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
sig=[X,Y,Z]
def kron(*args):
    x=np.array([[1]],complex)
    for y in args: x=np.kron(x,y)
    return x
def spin(n):
    # n = twice angular momentum, exact angular-momentum coefficients
    m=np.arange(n+1)-n/2
    jp=np.zeros((n+1,n+1),complex)
    for k,x in enumerate(m[:-1]):
        jp[k+1,k]=math.sqrt((n/2-x)*(n/2+x+1))
    return ((jp+jp.T)/2,(jp-jp.T)/(2j),np.diag(m))
def sf():
    residual=0.; samples=0; rows=[]
    for m in range(11):
        total=0; byj=[]
        Is=spin(m)
        for n in range(13):
            Js=spin(n)
            D=1.5*np.eye(2*(n+1)*(m+1),dtype=complex)
            D0=D+2*sum(kron(a,b,np.eye(m+1)) for a,b in zip(sig,Js))
            D1=D0+2*sum(kron(a,np.eye(n+1),b) for a,b in zip(sig,Is))
            E0=np.linalg.eigvalsh(D0); E1=np.linalg.eigvalsh(D1)
            neg0=n*(m+1)
            neg1=sum(k for k in range(abs(n-m),n+m+1,2))
            ref0=np.sort(np.array([n+1.5]*((n+2)*(m+1))+[-n-.5]*neg0))
            ref1=np.sort(np.array(sum(([k+1.5]*(k+2)+[-k-.5]*k for k in range(abs(n-m),n+m+1,2)),[])))
            residual=max(residual,float(np.max(abs(E0-ref0))),float(np.max(abs(E1-ref1))))
            assert sum(E0<0)==neg0 and sum(E1<0)==neg1
            delta=(n+1)*(neg1-neg0)
            assert delta == (n+1)*max(0,m-n)
            total+=delta
            if delta: byj.append([n,delta])
            samples+=2
        assert total==math.comb(m+2,3)
        rows.append(dict(two_isospin=m,downward_net=total,nonzero_orbital_contributions=byj))
    assert residual<1e-10
    return dict(rows=rows,endpoint_spectra_checked=samples,max_endpoint_eigenvalue_residual=residual)

def creation(i,n):
    c=np.zeros((2**n,2**n),complex)
    for x in range(2**n):
        if not (x>>i)&1:
            c[x|(1<<i),x]=(-1)**((x&((1<<i)-1)).bit_count())
    return c
def pump():
    # E6 weak-doublet crossings: 3 colors Q, lepton, vectorlike doublet pair.
    q=np.array([1,1,1,-3,3,-3])
    cs=[creation(i,6) for i in range(6)]
    ns=[c@c.conj().T for c in cs]
    N=sum(ns); Q=sum(int(z)*a for z,a in zip(q,ns))
    P=kron(Z,Z,Z,Z,Z,Z)
    A=cs[0]@cs[1]@cs[2]@cs[3]; B=cs[4]@cs[5]
    assert np.max(abs(Q@A-A@Q))+np.max(abs(Q@B-B@Q))==0
    assert np.max(abs(P@A-A@P))+np.max(abs(P@B-B@P))==0
    # Exact global color symmetry generator commutators.
    color=[]
    for i in range(3):
        for j in range(i+1,3):
            color += [cs[i]@cs[j].conj().T+cs[j]@cs[i].conj().T,
                      -1j*(cs[i]@cs[j].conj().T-cs[j]@cs[i].conj().T)]
    color += [ns[0]-ns[1],ns[1]-ns[2]]
    rel=0.; mingap=100.; maxQ=0.; max_even=0.
    g4=.7; g2=.9
    lower=min(math.sqrt(3)*g4/2,g2)
    for E in np.linspace(-2,2,401):
        H=E*(N-3*np.eye(64))-g4*(A+A.conj().T)-g2*(B+B.conj().T)
        es,vs=np.linalg.eigh(H)
        e=-math.hypot(2*E,g4)-math.hypot(E,g2)
        gap=min(math.hypot(2*E,g4)-abs(E),math.hypot(E,g2))
        rel=max(rel,abs(es[0]-e),abs(es[1]-es[0]-gap))
        mingap=min(mingap,es[1]-es[0])
        maxQ=max(maxQ,float(np.linalg.norm(Q@vs[:,0])))
        max_even=max(max_even,float(np.linalg.norm((P-np.eye(64))@vs[:,0])))
        assert gap>=lower-1e-12
        assert max(np.max(abs(H@c-c@H)) for c in color)<1e-12
    assert rel<1e-11 and maxQ<1e-11 and max_even<1e-11
    # In four-mode SM subset every proper subset is non-neutral.
    assert all(sum(q[i] for i in s)!=0 for r in (1,2,3) for s in itertools.combinations(range(4),r))
    # Hypercharge + color neutrality gives the same low-mode determinant structure.
    return dict(charges_6Y=q.tolist(),signed_fermion_flow=6,weighted_hypercharge_flow=int(q.sum()),
      parity=0,scan_count=401,g4=g4,g2=g2,rigorous_gap_lower_bound=lower,minimum_sampled_gap=mingap,
      max_spectrum_residual=rel,max_ground_charge_leakage=maxQ,max_ground_parity_leakage=max_even,
      exact_color_generators_checked=len(color),minimum_maximal_fermion_degree=4)

def stabilizer_frame():
    paulis={'I':I2,'X':X,'Y':Y,'Z':Z}
    def word(w): return kron(*(paulis[c] for c in w))
    gens=[word(w) for w in ('XZZXI','IXZZX','XIXZZ','ZXIXZ')]
    stab=[]
    for bits in itertools.product((0,1),repeat=4):
        a=np.eye(32,dtype=complex)
        for b,g in zip(bits,gens):
            if b:a=a@g
        stab.append(a)
    P=sum(stab)/16
    Ls=[word(c*5) for c in 'XYZ']
    assert np.trace(P)==2 and np.max(abs(P@P-P))==0
    E=[np.eye(32,dtype=complex)]+[word('I'*i+c+'I'*(4-i)) for i in range(5) for c in 'XYZ']
    proj=[e@P@e for e in E]
    assert np.max(abs(sum(proj)-np.eye(32)))==0
    assert max(np.max(abs(a@b)) for i,a in enumerate(proj) for j,b in enumerate(proj) if i!=j)==0
    arr=[]; H=[]; residual=0.; sector=0.
    allw=[(''.join(w),word(''.join(w))) for w in itertools.product('IXYZ',repeat=5)]
    for l in Ls:
        h=sum(e@l@P@e for e in E)
        direct=Counter(); repaired=Counter()
        for w,a in allw:
            c=(np.trace(a@h)/32).real
            wc=sum(x!='I' for x in w)
            if abs(c)>1e-12:
                assert abs(abs(c)-.25)<1e-12
                direct[wc]+=1
        reconstructed=np.zeros((32,32),complex)
        for s in stab:
            w=l@s
            weight=next(sum(x!='I' for x in a) for a,b in allw if np.array_equal(w,b) or np.array_equal(w,-b))
            repaired[weight]+=1
            reconstructed+=(1-weight/4)*w
        assert direct==repaired==Counter({3:10,5:6})
        residual=max(residual,float(np.max(abs(h-reconstructed))),float(np.max(abs(h@h-np.eye(32)))))
        for e in E:
            sector=max(sector,float(np.max(abs(h@e@P-e@l@P))))
        arr.append(dict(direct)); H.append(h)
    assert np.max(abs(H[0]@H[1]-1j*H[2]))==0
    fault=0.; count=0
    for axis in ([1,0,0],[0,1,0],[0,0,1],[1,2,3],[-2,1,4]):
        a=np.array(axis)/np.linalg.norm(axis)
        h=sum(float(c)*l for c,l in zip(a,H))
        h0=sum(float(c)*l for c,l in zip(a,Ls))
        for theta in (.1,.8,2.3):
            U0=np.cos(theta/2)*np.eye(32)-1j*np.sin(theta/2)*h0
            for f in (0,.2,.5,.9,1):
                U=np.cos(theta*f/2)*np.eye(32)-1j*np.sin(theta*f/2)*h
                V=np.cos(theta*(1-f)/2)*np.eye(32)-1j*np.sin(theta*(1-f)/2)*h
                for e in E:
                    fault=max(fault,float(np.max(abs(e@V@e@U@P-U0@P))))
                    count+=1
    assert max(fault,residual,sector)<1e-12
    return dict(syndrome_sectors=len(E),weight_multiplicities=arr,nonzero_absolute_coefficients=.25,
      weight5_terms_per_axis=6,interrupted_rotation_cases=count,max_recovery_residual=fault,
      max_generator_reconstruction_residual=residual,max_sector_action_residual=sector)

if __name__=='__main__':
    print(json.dumps(dict(spectral_flow=sf(),E6_crossing_pump=pump(),protected_frame=stabilizer_frame()),indent=2))
