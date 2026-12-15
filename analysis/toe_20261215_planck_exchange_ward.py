"""Action normalization, plane gap, discrete Ward test, photon QEC, E6 obstruction, T3 syndrome."""
import numpy as np
from itertools import product, combinations, permutations
from collections import Counter
from pathlib import Path
import json, math
from scipy.linalg import expm
HERE=Path(__file__).parent
def planck():
    rows=[]
    for n in (3,9,27,81,243):
        j=np.arange(n)-n//2;F=np.exp(-2j*np.pi*np.outer(j,j)/n)/np.sqrt(n)
        q=j*np.sqrt(2*np.pi/n);Q=np.diag(q);P=F.conj().T@Q@F
        v=np.exp(-q*q/2);v/=np.linalg.norm(v);C=Q@P-P@Q
        err=np.linalg.norm(C@v-1j*v)
        assert abs(np.trace(C))<1e-10
        # Torus U(1) link fields, one phase per square, degree n.
        X=np.ones((n,n),complex);Z=np.exp(2j*np.pi*np.arange(n)[:,None]/n)*np.ones((1,n))
        B=X*np.roll(Z,-1,axis=0)*np.roll(X,-1,axis=1).conj()*Z.conj()
        assert np.max(abs(B-np.exp(2j*np.pi/n)))<1e-11
        c1=round(np.angle(B).sum()/(2*np.pi));assert c1==n
        rows.append(dict(N=n,degree=c1,gaussian_commutator_imag=float(np.vdot(v,C@v).imag),
                         commutator_residual=float(err),trace_abs=float(abs(np.trace(C)))))
    V=np.array(list(product(range(3),repeat=4)),int);J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    hist=Counter((V@J@V.T%3).ravel().tolist());assert hist=={0:2241,1:2160,2:2160}
    Pj=[v for v in V if any(v) and next(x for x in v if x)==1];Pj=np.array(Pj)
    hist2=Counter((Pj@J@Pj.T%3).ravel().tolist());assert hist2=={0:520,1:540,2:540}
    h=6.62607015e-34;hb=h/(2*np.pi);c=299792458.;G=6.67430e-11
    scales=dict(h_SI_defined=h,hbar_SI=hb,length=math.sqrt(hb*G/c**3),time=math.sqrt(hb*G/c**5),mass=math.sqrt(hb*c/G),energy=math.sqrt(hb*c**5/G))
    # Conditional TT matching to previous gradient coefficient, not a Ward-valid prediction.
    Cvals=[.012190734220093917,.002345218365711828,.00044549226496069317]
    return dict(weyl_torus=rows,vector_holonomies=hist,projective_representative_holonomies=hist2,SI_reference=scales,
                conditional_planck_length_over_spacing=[1/math.sqrt(64*np.pi*x) for x in Cvals])
def planes():
    rows=[]
    for n in (2,3,4,5,8,16,64):
        d=2*n;M=3**(d-1)-3;total=3**d-1
        a=(2*3**(d-2)-6*3**(n-2))/total
        sigma=(2*3**(n-1)+2)/M
        gap=a*(1-sigma);K=12*n-3
        assert gap>=.1-1e-14
        rows.append(dict(n=n,conditional_gap=a,gibbs_sigma_bound=sigma,all_direction_gap_lower=gap,adjacent_unnormalized_lower=gap/K**2))
    # Exact n=2 ordered isotropic pair walk and conditional graph eigenvalues.
    V=np.array(list(product(range(3),repeat=4)),int)[1:]
    J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    B=(V@J@V.T)%3;A=(B==0)&~(np.all(V[:,None]==V[None,:],axis=2)|np.all(V[:,None]==2*V[None,:]%3,axis=2))
    assert np.all(A.sum(1)==24)
    ev=np.linalg.eigvalsh(A.astype(float));sig=max(abs(ev[:-1]))/24
    u=V[0];T=V[A[0]];C=((T@J@T.T)%3!=0).astype(float);e=np.linalg.eigvalsh(C)
    assert abs(sig-1/3)<1e-12 and np.all(C.sum(1)==18)
    # local pair charge conservation on a triple of F3^2 vectors
    checks=0
    for a,b,c in product(list(product(range(3),repeat=2)),repeat=3):
        a,b,c=map(np.array,(a,b,c))
        det=lambda x,y:int(x[0]*y[1]-x[1]*y[0])
        old=(det(a,b)+det(b,c))%3
        for t in (1,2):
            bp=(b+t*(c-a))%3;assert (det(a,bp)+det(bp,c))%3==old;checks+=1
    return dict(bounds=rows,n2_gibbs_sigma=float(sig),n2_conditional_adjacency_spectrum={str(k):v for k,v in Counter(np.round(e,8)).items()},pair_charge_checks=checks)
def ward():
    rows=[]
    for L in (6,8,12,16,24):
        k=2*np.pi*np.arange(L)/L;g=np.exp(1j*k)-1;l=abs(g)**2
        lam=l[:,None,None,None]+l[None,:,None,None]+l[None,None,:,None]+l[None,None,None,:]+.25
        G=1/lam
        for r in (1,2):
            gz=g[None,None,:,None];gx=g[:,None,None,None];gshift=np.roll(g,-r)[None,None,:,None]
            # g^{-1} for x -> x+epsilon f(z), slope cos(qz); det g=1.
            vertex=gx.conj()*gz+gshift.conj()*gx
            bubble=-np.mean(G*np.roll(G,-r,axis=2)*abs(vertex)**2)/8
            seagull=np.mean(G*l[:,None,None,None])/4
            rows.append(dict(L=L,wave=r,q=float(k[r]),bubble=float(bubble),seagull=float(seagull),pure_gauge_quadratic=float(bubble+seagull)))
    # Exact finite-dimensional conjugation Ward control, 3^4 sites.
    L=3;V=list(product(range(L),repeat=4));ix={v:i for i,v in enumerate(V)};N=len(V)
    S=[]
    for a in range(4):
        M=np.zeros((N,N))
        for i,v in enumerate(V):
            w=list(v);w[a]=(w[a]+1)%L;M[i,ix[tuple(w)]]=1
        S.append(M)
    D=.25*np.eye(N)+sum(2*np.eye(N)-m-m.T for m in S)
    K=np.diag([np.sin(2*np.pi*v[2]/L) for v in V])@(S[0]-S[0].T)/2
    assert np.max(abs(K+K.T))<1e-12
    B=K@D-D@K;C=(K@B-B@K)/2;G=np.linalg.inv(D)
    bubble=-np.trace(G@B@G@B)/4;seagull=np.trace(G@C)/2
    assert abs(bubble+seagull)<1e-12
    return dict(pure_gauge=rows,similarity_bubble=float(bubble),similarity_seagull=float(seagull),similarity_residual=float(bubble+seagull))
def photons():
    # qutrit graph C5: |j_L>=Z^(j 1) |G_C5>. exact finite field distance proof.
    V=np.array(list(product(range(3),repeat=5)),int);A=np.zeros((5,5),int)
    for i in range(5):A[i,(i+1)%5]=A[(i+1)%5,i]=1
    logical=Counter();syndromes=set();checks=0
    for x in V:
        for z in V:
            w=int(np.count_nonzero(x|z))
            if w>3:continue
            r=(z-A@x)%3
            if w<=1:
                sy=tuple((r[1:]-r[0])%3);assert sy not in syndromes;syndromes.add(sy)
            if np.all(r==r[0]) and (r[0] or x.sum()%3):
                logical[w]+=1;assert w>=3
            if w<=2:checks+=1
    assert min(logical)==3 and len(syndromes)==41
    # Explicit KL on all 41 Pauli images of code isometry.
    phase=(np.sum(V*np.roll(V,-1,axis=1),axis=1))%3
    zeta=np.exp(2j*np.pi/3);Q=zeta**((phase[:,None]+V.sum(1)[:,None]*np.arange(3))%3)/np.sqrt(len(V))
    p=3**np.arange(4,-1,-1);images=[Q]
    for i in range(5):
        for a,b in product(range(3),repeat=2):
            if not(a or b):continue
            shifted=V.copy();shifted[:,i]=(shifted[:,i]+a)%3
            R=np.empty_like(Q);R[shifted@p]=zeta**(b*V[:,i,None])*Q;images.append(R)
    U=np.hstack(images);err=np.max(abs(U.conj().T@U-np.eye(123)));assert err<1e-12
    # 3-qutrit erasure code, all single-carrier reduced matrices of logical matrix units.
    E=np.zeros((27,3),complex)
    for j,x in product(range(3),repeat=2):E[9*x+3*((x+j)%3)+(x+2*j)%3,j]=1/np.sqrt(3)
    count=0
    for i in range(3):
        R=np.moveaxis(E.reshape(3,3,3,3),i,0).reshape(3,9,3)
        for a,b in product(range(3),repeat=2):
            assert np.max(abs(R[:,:,a]@R[:,:,b].conj().T-(np.eye(3)/3 if a==b else 0)))<1e-12;count+=1
    return dict(code='[[5,1,3]]_3',weight_le2_checks=checks,weight3_logical_paulis=logical[3],single_error_syndromes=len(syndromes),KL_residual=float(err),three_photon_erasure_checks=count)
def matter():
    # E6 cubic 27 branching: psi charges 1,-2,4; allowed triples by charge.
    q=[1,-2,4];allowed=[x for x in combinations(range(3),3) if sum(q[i] for i in x)==0]
    allowed=[x for x in product(range(3),repeat=3) if tuple(sorted(x))==x and sum(q[i] for i in x)==0]
    assert allowed==[(0,0,1),(1,1,2)]
    # Hypothetical vectorlike pairs plus gauge-neutral Lagrange multipliers: W=lambda S10 10 + sum T(S Sbar-v²).
    checks=0
    for v in product((1,2,3),repeat=3):
        v=np.array(v);S=v;bar=v;T=np.zeros(3)
        assert np.all(S*bar-v*v==0) and np.all(T*S==0) and np.all(T*bar==0)
        M=np.array([[0,S[2],S[1]],[S[2],0,S[0]],[S[1],S[0],0]])
        assert round(np.linalg.det(M))==2*np.prod(S);checks+=1
    return dict(E6_cubic_charge_triples=allowed,conditional_FD_flat_tests=checks,geometric_partner_found=False)
def syndrome():
    rows=[]
    for L in (3,4):
        V=list(product(range(L),repeat=3));ix={v:i for i,v in enumerate(V)};S=[]
        for v in V:
            for p in permutations(range(3)):
                x=list(v);vs=[ix[tuple(x)]]
                for j in p:x=x.copy();x[j]=(x[j]+1)%L;vs.append(ix[tuple(x)])
                S.append(sorted(vs))
        E=sorted({tuple(s[i] for i in p) for s in S for p in combinations(range(4),2)})
        T=sorted({tuple(s[i] for i in p) for s in S for p in combinations(range(4),3)})
        ei={e:i for i,e in enumerate(E)}
        B=np.zeros((len(V),len(E)),np.int8);C=np.zeros((len(T),len(E)),np.int8)
        for i,(a,b) in enumerate(E):B[a,i]=-1;B[b,i]=1
        for i,(a,b,c) in enumerate(T):
            for e,s in [((a,b),1),((a,c),-1),((b,c),1)]:C[i,ei[e]]=s
        assert not np.any(B@C.T)
        tables=[]
        for H in (B,C):
            tab={bytes(len(H)):None}
            for j in range(len(E)):
                for a in (1,2):
                    s=bytes((a*H[:,j]%3).tolist());assert s not in tab;tab[s]=(j,a)
            tables.append(tab)
        rng=np.random.default_rng(L);trials=0
        for H,tab in zip((B,C),tables):
            for s,err in tab.items():
                v=np.frombuffer(s,dtype=np.uint8).copy()
                read=np.stack([v,v,v])
                # arbitrary one faulty entire round, pointwise median of remaining equal symbols
                r=int(rng.integers(3));read[r]=(v+rng.integers(0,3,len(v)))%3
                rec=np.where(read[0]==read[1],read[0],read[2]);assert tab[bytes(rec)]==err;trials+=1
        rows.append(dict(L=L,edges=len(E),vertices=len(V),triangles=len(T),single_X_or_Z_syndromes=len(tables[0]),one_bad_round_trials=trials))
    return rows
def main():
    out={}
    for name,f in [('planck',planck),('planes',planes),('ward',ward),('photons',photons),('matter',matter),('syndrome',syndrome)]:
        out[name]=f();print(name,json.dumps(out[name]),flush=True)
    (HERE/'toe_20261215_planck_exchange_ward_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
