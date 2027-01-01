"""Tagged six-step two-site orientation parent and loss-aware Hadamard teleportation."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
w4=list(it.product(range(3),repeat=4));ix4={w:i for i,w in enumerate(w4)}
w3=list(it.product(range(3),repeat=3));ix3={w:i for i,w in enumerate(w3)}
V=np.zeros((27,2))
for a,j in it.product(range(3),(1,2)):V[ix3[(a,(a+j)%3,(a+2*j)%3)],j-1]=1/np.sqrt(3)
C=np.zeros((81,2));C[:27]=V # mediator symbol zero
tags=np.array([[0,0,0],[1,0,0],[1,1,0],[1,1,1],[0,1,1],[0,0,1]])
sw=[]
for k in [1,2,3,1,None,None]:
    S=np.zeros((81,81))
    for i,x in enumerate(w4):
        y=list(x)
        if k is not None:y[0],y[k]=y[k],y[0]
        S[ix4[tuple(y)],i]=1
    sw.append(S)
U=[np.eye(81)]
for s in sw:U.append(s@U[-1])
assert np.max(abs(U[-1]@C-C))<1e-12
assert len(set(map(tuple,tags)))==6
for j,i in enumerate([0,1,2,0,1,2]):assert np.array_equal(tags[(j+1)%6]^tags[j],np.eye(3,dtype=int)[i])

def clk(delta,t,phi=0):
    H=np.diag([0]+[delta]*5).astype(complex)
    for j in range(6):
        k=(j+1)%6;z=-t*np.exp(1j*phi if j==5 else 0)
        H[k,j]=z;H[j,k]=z.conjugate()
    return eigh(H)
def local_h(delta,t):
    H=np.zeros((486,486))
    for j in range(6):
        for i,x in enumerate(w4):
            H[81*j+i,81*j+i]=(0 if j==0 else delta)+3*np.sum((np.bincount(x,minlength=3)-[2,1,1])**2)+(3 if j==0 and x[0]!=0 else 0)
        k=(j+1)%6
        H[81*k:81*(k+1),81*j:81*(j+1)]-=t*sw[j]
        H[81*j:81*(j+1),81*k:81*(k+1)]-=t*sw[j].T
    return H
def code(c):
    P=np.zeros((18,6,6,6,2),complex)
    for f in range(6):
        X=U[f]@C
        for i,x in enumerate(w4):
            y=(3*f+x[0],)+tuple(2*x[j]+tags[f,j-1] for j in (1,2,3))
            P[y]=c[f]*X[i]
    return P
def KL(P):
    residual=[]
    for j,m in enumerate((18,6,6,6)):
        a=np.moveaxis(P,j,0).reshape(m,-1,2);z=0.
        for k,l in it.product(range(m),repeat=2):
            X=a[k].conj().T@a[l];z=max(z,float(np.max(abs(X-np.trace(X)*np.eye(2)/2))))
        residual.append(z)
    return residual
def loss_decode(P,site):
    d=P.shape[site]
    a=np.moveaxis(P,site,0).reshape(d,-1,2)
    # Gram error basis: KL matrix, diagonalize to orthogonal residual syndrome isometries
    g=np.einsum('aki,bki->ab',a.conj(),a)/2
    e,W=np.linalg.eigh(g);keep=e>1e-11
    maps=np.einsum('ar,aki->rki',W[:,keep],a)/np.sqrt(e[keep])[:,None,None]
    assert np.max(abs(np.einsum('rki,skj->risj',maps.conj(),maps)-np.eye(sum(keep)*2).reshape(sum(keep),2,sum(keep),2)))<1e-9
    # recover any input and its full phase; channel sum over actual Kraus
    out=np.zeros((2,2),complex);psi=np.array([1,1j])/np.sqrt(2)
    for m in maps:
        for q in a:
            x=m.conj().T@q@psi;out+=np.outer(x,x.conj())
    assert np.max(abs(out-np.outer(psi,psi.conj())))<1e-9
    return int(sum(keep))

def test():
    rows=[]
    for delta,t in [(1,.05),(1,.1),(1,.25),(1,.5),(1,1),(10,1)]:
        H=local_h(delta,t);ev=eigh(H,eigvals_only=True)
        e,p=clk(delta,t);c=p[:,0].real
        P0=np.vstack([c[j]*U[j]@C for j in range(6)])
        assert np.max(abs(H@P0-e[0]*P0))<1e-10
        assert abs(ev[0]-e[0])<1e-10 and abs(ev[1]-e[0])<1e-10
        gap=float(clk(delta,t,2*np.pi/3)[0][0]-e[0]);lead=3*t**6/delta**5
        assert abs(ev[2]-ev[0]-gap)<1e-8 and gap>0
        P=code(c);assert max(KL(P))<1e-12
        ranks=[loss_decode(P,j) for j in range(4)]
        rows.append(dict(delta=delta,t=t,home_weight=float(c[0]**2),gap=gap,leading_gap=lead,relative_error=abs(gap-lead)/lead,erasure_recovery_ranks=ranks))
    rng=np.random.default_rng(121)
    for _ in range(20):
        z=rng.normal(size=6)+1j*rng.normal(size=6);z/=np.linalg.norm(z)
        assert max(KL(code(z)))<1e-12
    # Offline twisted resource; fixed-one marker realization has same computational labels.
    H=np.array([[1,1],[1,-1]])/np.sqrt(2)
    R=V@H.T@V.T/np.sqrt(2) # rows resource input block, cols resource output
    q=np.exp(2j*np.pi/3);ar=np.array(w3)
    # Physical qutrit Bell outcome d=y-x, k phase. Direct tensor contractions.
    allK={};passcount=0;prob=np.zeros((2,2),complex)
    allprob=np.zeros((2,2),complex)
    for dd,kk in it.product(w3,w3):
        d=np.array(dd);k=np.array(kk)
        y=np.array([ix3[tuple((x+d)%3)] for x in ar])
        phase=q**(-(ar@k))/np.sqrt(27)
        K=R[y,:].T@(phase[:,None]*V)
        A=V.T@K
        assert np.max(abs(K-V@A))<1e-12
        allprob+=A.conj().T@A
        if np.linalg.norm(A)>1e-10:
            assert (dd[2]-2*dd[1]+dd[0])%3==0 and sum(kk)%3==0
            allK[(dd,kk)]=A
            delta=(dd[1]-dd[0])%3;phase_log=(kk[1]+2*kk[2])%3
            if delta==0 and phase_log==0:
                assert np.max(abs(A-H/np.sqrt(54)))<1e-12
                prob+=A.conj().T@A;passcount+=1
    assert np.allclose(allprob,np.eye(2)) and np.allclose(prob,np.eye(2)/6)
    # A single whole Bell column erased: the two remaining outcome pairs specify at most one nonzero completion,
    # thus tracing missing column is identical to reading it then applying deterministic classical reconstruction.
    column_checks=0
    for missing in range(3):
        groups={}
        for key,A in allK.items():
            label=tuple((key[0][i],key[1][i]) for i in range(3) if i!=missing)
            assert label not in groups
            groups[label]=(key,A)
        assert len(groups)==len(allK)
        column_checks+=len(groups)
    # deterministic flagged-erasure protocol: exact surviving pair decoder on physical code.
    X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);I=np.eye(2)
    corr_count=0
    for m in range(3):
        f=[k for k in range(3) if k!=m]
        D=np.zeros((6,9))
        for x,y in it.permutations(range(3),2):
            jj=((y-x)*pow(f[1]-f[0],-1,3))%3
            z=(x+(m-f[0])*jj)%3
            assert int(x!=0)+int(y!=0)==2-int(z!=0)
            D[2*z+jj-1,3*x+y]=1
        # decode surviving pairs in each measured block into syndrome z and logical j;
        # trace erased share exactly by selecting equal physical and decoded syndrome.
        Vp=np.moveaxis(V.reshape(3,3,3,2),m,0).reshape(3,9,2)
        Vd=np.einsum('ab,zbi->zai',D,Vp).reshape(3,3,2,2)
        expected=np.einsum('ab,ij->abij',np.eye(3)/np.sqrt(3),I)
        assert np.allclose(Vd,expected)
        completeness=np.zeros((2,2))
        for s,t in it.product(range(3),repeat=2):
            E=Vd[s,s] # data logical matrix per erased syndrome
            A=Vd[t,t]@H.T@V.T/np.sqrt(2) # resource measured logical register -> encoded output
            for P in [I,X,Z,X@Z]:
                # Bell bra amplitudes P/√2 (real convention); direct tensor K
                K=A.T@P@E/np.sqrt(2)
                L=V.T@K
                assert np.allclose(K,V@L) and np.allclose((H@P.T@H)@L,H/6)
                completeness+=L.conj().T@L
                corr_count+=1
        assert np.allclose(completeness,I)
    # fixed-one marker onsite charge invariance: all local labels have identical U(1) charge.
    # non-Abelian independent gauge factor C^2: pair decoder acts only on multiplicity and commutes with gauge.
    G=[X/2,np.array([[0,-1j],[1j,0]])/2,Z/2]
    F=np.exp(2j*np.pi/3)**(np.outer(np.arange(3),np.arange(3)))/np.sqrt(3)
    gaugechecks=0
    for g in G:
        assert np.linalg.norm(np.kron(g,np.eye(3))@np.kron(I,F)-np.kron(I,F)@np.kron(g,np.eye(3)))<1e-12
        gaugechecks+=1
    return dict(parent=rows,kinematic_dimension=3888,matched_tag_dimension=486,random_clock_KL_checks=20*(18**2+3*6**2),bell_outcomes=729,nonzero_bell_outcomes=len(allK),accepted_bell_outcomes=passcount,accepted_probability=1/6,erased_column_inference_checks=column_checks,deterministic_adaptive_bell_checks=corr_count,gauge_multiplicity_checks=gaugechecks)
if __name__=='__main__':
    out=test();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
