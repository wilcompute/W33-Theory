"""Exact symbolic certificates + finite controls for the hidden clock dimension theorem.
Run: python clock_memory.py
Dependencies numpy, sympy; no repository imports.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import math
import numpy as np
import sympy as sp

I2=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1,-1]).astype(complex)
def one(k,c):
    s=math.sqrt(1-c*c)
    return c*np.diag([np.exp(-1j*k),np.exp(1j*k)])-1j*s*X

def spectral(k,c):
    s=math.sqrt(1-c*c)
    E=np.arccos(c*np.cos(k))
    W=(s*X+c*np.sin(k)*Z)/np.sin(E)
    return E,(I2+W)/2,(I2-W)/2

def ring_shift(n):
    return np.roll(np.eye(n),1,axis=0).astype(complex)

def ring_u(n,c):
    S=ring_shift(n)
    return c*(np.kron(S,(I2+Z)/2)+np.kron(S.conj().T,(I2-Z)/2))-1j*math.sqrt(1-c*c)*np.kron(np.eye(n),X)

def companion(U,q):
    d=len(U); C=np.zeros((q*d,q*d),complex)
    for j in range(q-1):
        C[(j+1)*d:(j+2)*d,j*d:(j+1)*d]=np.eye(d)
    C[:d,(q-1)*d:q*d]=U
    return C

def sym_companion(U,q):
    C=sp.zeros(2*q)
    for j in range(q-1):
        C[2*(j+1):2*(j+2),2*j:2*(j+1)]=sp.eye(2)
    C[:2,2*(q-1):2*q]=U
    return C

def exact_certificates():
    z=sp.symbols('z'); t=sp.symbols('t')
    cases=[]; char_count=0
    for c,s in [(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(12,13),F(5,13))]:
        assert c*c+s*s==1
        cr=sp.Rational(c.numerator,c.denominator);sr=sp.Rational(s.numerator,s.denominator)
        Delta=sp.Poly((cr*(z*z+1)-2*z)*(cr*(z*z+1)+2*z),z)
        assert Delta.degree()==4 and sp.gcd(Delta,Delta.diff()).degree()==0
        # The four simple discriminant zeros certify nonsquareness over C(z).
        # Build the zero branch of lambda(z) exactly to order 17.
        N=17; a=[F(0) for _ in range(N+1)]
        for n in range(1,N+1):
            quad=sum(a[i]*a[n-1-i] for i in range(n))
            a[n]=(int(n==1)+quad)/c-(a[n-2] if n>=2 else 0)
        assert a[1]==1/c
        for n in range(N+1):
            r=sum(a[i]*a[n-1-i] for i in range(n)) if n>=1 else 0
            r-=c*(a[n]+(a[n-2] if n>=2 else 0)); r+=int(n==1)
            assert r==0
        # Exact companion char polynomial at nonzero rational z controls
        # for several q. The general symbolic char identity follows from
        # block elimination; samples are not the proof of irreducibility.
        for q in range(2,9):
            for zz in (sp.Rational(2),sp.Rational(-3),sp.Rational(1,2)):
                U=sp.Matrix([[cr/zz,-sp.I*sr],[-sp.I*sr,cr*zz]])
                C=sym_companion(U,q)
                pp=t**(2*q)-cr*(zz+1/zz)*t**q+1
                assert sp.expand(C.charpoly(t).as_expr()-pp)==0
                # A nonzero polynomial in C that vanishes on at most two
                # eigenvalues in generic rational controls is still tested
                # here by checking the cyclic relation exactly.
                test=C**q-sp.diag(*([U]*q))
                assert test==sp.zeros(2*q)
                char_count+=1
        cases.append(dict(c=str(c),s=str(s),discriminant_simple_zeros=4,
                          valuation=1,lambda_series=[str(x) for x in a]))
    return dict(cases=cases,exact_companion_controls=char_count)

def frob(A):
    return float(np.linalg.norm(A))
def op(A):
    return float(np.linalg.norm(A,2))

def encoded_controls():
    rng=np.random.default_rng(473201)
    rows=[]
    for N in (7,11):
      for q in (2,3,5,7):
        c=.6; U=ring_u(N,c); d=2*N; C=companion(U,q)
        E0=np.zeros((q*d,d),complex);E0[:d,:]=np.eye(d)
        # Nonorthogonal successive encoded clock sectors; still exact
        # isometry since E0 and C E0 are orthogonal.
        phase=np.exp(.41j)
        E=(E0+phase*C@E0)/math.sqrt(2)
        # Add an unrelated degree at every site. The root only returns
        # the encoded payload and need not act on that degree as U.
        D=2*q+1
        A=np.zeros((N*D,N*D),complex)
        A[:q*d,:q*d]=C
        A[q*d:,q*d:]=np.diag(np.exp(1j*rng.uniform(-1,1,N)))
        E=np.vstack([E,np.zeros((N,d),complex)])
        # Reorder phase-major basis (q clock phases and one spectator)
        # to site-major, then conjugate by a DIFFERENT onsite unitary each site.
        indices=[]
        for x in range(N):
            indices.extend([j*d+2*x+a for j in range(q) for a in range(2)])
            indices.append(q*d+x)
        A=A[np.ix_(indices,indices)];E=E[indices,:]
        V=np.zeros_like(A)
        for x in range(N):
            Q,_=np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))
            V[x*D:(x+1)*D,x*D:(x+1)*D]=Q
        W=V@A@V.conj().T; E=V@E
        Y=np.hstack([np.linalg.matrix_power(W,j)@E for j in range(q)])
        G=Y.conj().T@Y;S0=np.kron(ring_shift(N),I2);S=np.kron(np.eye(q),S0)
        Wshift=np.kron(ring_shift(N),np.eye(D))
        r=dict(N=N,q=q,D=D,return_residual=frob(np.linalg.matrix_power(W,q)@E-E@U),
               embedding_residual=frob(E.conj().T@E-np.eye(d)),
               non_translation_invariance=frob(W@Wshift-Wshift@W),
               overlap_norm=frob(E.conj().T@W@E),
               gram_translation_residual=frob(G@S-S@G),
               gram_intertwining_residual=frob(G@C-C@G),
               gram_min_eig=float(np.min(np.linalg.eigvalsh(G))))
        assert r['return_residual']<1e-11
        assert r['embedding_residual']<1e-11
        assert r['non_translation_invariance']>.1
        assert r['gram_translation_residual']<1e-11
        assert r['gram_intertwining_residual']<1e-11
        assert r['overlap_norm']>.1
        assert r['gram_min_eig']>1e-10
        rows.append(r)
    return rows

def exact_budget_controls():
    # Finite-ring lower bound T >= min((N-2)/4,
    #               (2q-D)*N/(8q-2D)).
    # Exact rational arithmetic, not a claim of tightness.
    rows=[]
    for q in range(2,17):
        for D in range(2,2*q):
            for N in (31,101,1001):
                B=min(F(N-2,4),F((2*q-D)*N,8*q-2*D))
                assert B>0
                rows.append(dict(q=q,D=D,N=N,lower_range=str(B),
                  lower_integer=math.ceil(B),lower_per_step_if_onsite=math.ceil(B/(q-1))))
    return rows

def finite_ring_roots():
    c=.6; rows=[]
    # Every homogeneous root at each discrete momentum chooses one of q
    # roots for each nondegenerate eigenvalue. Enumerate all choices for
    # small rings and check the smallest omitted-distance norm. This is
    # a numerical diagnostic (threshold), not exact no-go proof.
    for q,N in [(2,3),(2,5),(2,7),(2,9),(3,3),(3,5)]:
        K=2*np.pi*np.arange(N)/N; vals=[]
        for k in K:
            E,P,M=spectral(k,c)
            vals.append([np.exp((-1j*E+2j*np.pi*a)/q)*P+
                         np.exp((1j*E+2j*np.pi*b)/q)*M for a in range(q) for b in range(q)])
        vals=np.array(vals)
        for k,j in zip(K,range(N)):
            assert max(op(np.linalg.matrix_power(v,q)-one(k,c)) for v in vals[j])<1e-12
        base=q*q;total=base**N;best=float('inf');best_choice=None
        d=N//2
        factors=np.stack([np.exp(1j*d*K),np.exp(-1j*d*K)],axis=0)/N
        for start in range(0,total,4096):
            nn=np.arange(start,min(start+4096,total),dtype=np.int64)
            ix=(nn[:,None]//(base**np.arange(N)[None,:]))%base
            vv=vals[np.arange(N)[None,:],ix].reshape(len(nn),N,4)
            tail=np.einsum('uk,bkv->buv',factors,vv)
            norms=np.linalg.norm(tail,axis=(1,2));i=int(np.argmin(norms))
            if norms[i]<best:
                best=float(norms[i]);best_choice=int(nn[i])
        assert best>1e-9,(q,N,best)
        rows.append(dict(q=q,N=N,branches=total,omitted_distance=d,
                         min_combined_frobenius_tail=best))
    return rows

def trace_distance(A,B):
    return float(np.sum(np.abs(np.linalg.eigvalsh(A-B)))/2)

def ptrace_clock(rho,q):
    return np.trace(rho.reshape(q,2,q,2),axis1=0,axis2=2)

def process_controls():
    rows=[]
    for q in range(2,13):
      for k in (0.,.61,np.pi/2,2.1):
        c=.6; U=one(k,c);C=companion(U,q)
        EE,P,M=spectral(k,c)
        _,vp=np.linalg.eigh(P);u=vp[:,-1]
        _,vm=np.linalg.eigh(M);v=vm[:,-1]
        psi=(u+v)/math.sqrt(2);chi=(u-v)/math.sqrt(2)
        rho=np.outer(psi,psi.conj());sigma=np.outer(chi,chi.conj())
        clock=np.ones(q,complex)/math.sqrt(q)
        crho=np.outer(clock,clock.conj())
        mixed=np.eye(q)/q
        def evolve(D,j,clockstate):
            A=np.linalg.matrix_power(C,j)
            return ptrace_clock(A@np.kron(clockstate,D)@A.conj().T,q)
        pred=[];reset=[];pure=[];ent=[]
        resetR=rho.copy();resetS=sigma.copy()
        for j in range(q+1):
            t=j/q
            Pj=(1-t)*rho+t*U@rho@U.conj().T
            for clockstate in (mixed,crho):
                assert frob(evolve(rho,j,clockstate)-Pj)<1e-12
            d=trace_distance(evolve(rho,j,mixed),evolve(sigma,j,mixed))
            dreset=trace_distance(resetR,resetS)
            ph=np.exp(-2j*EE)
            assert abs(d-abs(1-t+t*ph))<1e-12
            assert abs(dreset-abs((1-1/q+ph/q)**j))<1e-12
            ev=np.linalg.eigvalsh(evolve(rho,j,crho));ee=-sum(x*math.log2(x) for x in ev if x>1e-14)
            # Schmidt spectrum from the reduced density: purity yields exact
            # eigenvalues governed by overlap cos(E).
            rad=math.sqrt(max(0,1-4*t*(1-t)*math.sin(EE)**2))
            es=[(1-rad)/2,(1+rad)/2]
            assert np.max(np.abs(ev-es))<1e-12
            pred.append(d);reset.append(dreset);ent.append(ee)
            pure.append(float(np.real(np.trace(Pj@Pj))))
            resetR=(1-1/q)*resetR+(1/q)*U@resetR@U.conj().T
            resetS=(1-1/q)*resetS+(1/q)*U@resetS@U.conj().T
        assert abs(pred[-1]-1)<1e-12 and ent[-1]<1e-12
        # Maximum channel discrimination at q ticks: for a transverse
        # superposition, trace distance = half complex multiplier difference.
        rst=rho.copy()
        for _ in range(q):
            rst=(1-1/q)*rst+(1/q)*U@rst@U.conj().T
        gap=trace_distance(evolve(rho,q,mixed),rst)
        assert abs(gap-.5*abs(np.exp(-2j*EE)-(1-1/q+np.exp(-2j*EE)/q)**q))<1e-12
        if abs(k-np.pi/2)<1e-12:
            assert max(abs(pred[j]-abs(1-2*j/q)) for j in range(q+1))<1e-12
            assert abs(gap-.5*(1+(1-2/q)**q))<1e-12
        rows.append(dict(q=q,k=float(k),return_trace_distance=pred[-1],
                      min_persistent_trace_distance=min(pred),reset_final_trace_distance=reset[-1],
                      max_intermediate_entropy_bits=max(ent),persistent_reset_final_state_trace_distance=gap,
                      backflow=sum(max(0,pred[j+1]-pred[j]) for j in range(q)),
                      persistent_trace_distance=pred,reset_trace_distance=reset,pure_clock_entanglement=ent))
    return rows

def main():
    out=dict(exact=exact_certificates(),encoded_controls=encoded_controls(),
             finite_budget=exact_budget_controls(),finite_ring_roots=finite_ring_roots(),
             process=process_controls(),
             scope="Finite-range single-particle Dirac walk; arbitrary finite-range W and encoding E with exact code return; not a universal minimal time or proof of a one-photon ontology.")
    outfile=Path(__file__).with_suffix('.json');outfile.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('PASS',out['exact']['exact_companion_controls'],len(out['encoded_controls']),len(out['finite_budget']),
          sum(r['branches'] for r in out['finite_ring_roots']),len(out['process']))
if __name__=='__main__':main()
