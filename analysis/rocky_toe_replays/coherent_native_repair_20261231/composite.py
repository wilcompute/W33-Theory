"""Native triality bound trions: exact internal kernel and finite local transport."""
from itertools import product, combinations, permutations
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import eigsh

def internal():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex);I=np.eye(2)
    def kp(seq):
        z=np.ones((1,1),complex)
        for a in seq:z=np.kron(z,a)
        return z
    G=[kp([Z]*j+[p]+[I]*(3-j)) for j in range(4) for p in (X,Y)]
    ev=[i for i in range(16) if i.bit_count()%2==0];od=[i for i in range(16) if i.bit_count()%2]
    M=eye(8,format='csr',dtype=complex);D=eye(512,format='csr',dtype=complex)
    def lift(A,B,C):return kron(kron(A,B,format='csr'),C,format='csr')
    cp=[0*D for _ in range(3)];C=0*D
    maxbound=0
    def mul(A,B):
        nonlocal maxbound
        row=float(np.max(np.bincount(np.repeat(np.arange(A.shape[0]),np.diff(A.indptr)),weights=abs(A.data.real)+abs(A.data.imag),minlength=A.shape[0])))
        elem=float(np.max(abs(B.data.real)+abs(B.data.imag))) if B.nnz else 0
        maxbound=max(maxbound,row*elem);assert maxbound<2**53
        return A@B
    def zero(A):
        A.eliminate_zeros();assert A.nnz==0
    for i,j in combinations(range(8),2):
        V=np.zeros((8,8),complex);V[i,j]=2;V[j,i]=-2
        B=G[i]@G[j]
        parts=[lift(csr_matrix(V),M,M),lift(M,csr_matrix(B[np.ix_(ev,ev)]),M),lift(M,M,csr_matrix(B[np.ix_(od,od)].conj()))]
        A=sum(parts);C-=mul(A,A)
        for a in range(3):
            K=parts[(a+1)%3]+parts[(a+2)%3];cp[a]-=mul(K,K)
    R=D
    for x in [0,48,64]:R=mul(R,C-x*D)
    den=96*48*32
    zero(mul(R,R)-den*R)
    assert R.diagonal().sum()==350*den
    zero(mul(C-96*D,R))
    for pair in cp:
        zero(mul(pair-28*D,pair-60*D))
        zero(mul(60*D-pair,R))
    zero(sum(60*D-pair for pair in cp)-(96*D-C))
    return {'kernel_rank':350,'annihilation_checks':3,'exact_integer_accumulation_bound':int(maxbound)}

def shear_spinor():
    # Five gamma axes from the preceding native tetrahedral shear packet.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex);I=np.eye(2)
    G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)]
    M=np.eye(4,dtype=complex);D=np.eye(64,dtype=complex)
    words=list(product(range(4),repeat=3));idx={w:i for i,w in enumerate(words)}
    swaps=[]
    for a,b in combinations(range(3),2):
        S=np.zeros((64,64),complex)
        for col,w in enumerate(words):
            y=list(w);y[a],y[b]=y[b],y[a];S[idx[tuple(y)],col]=1
        swaps.append(S)
    W=np.zeros((64,4),complex)
    for col,tr in enumerate(combinations(range(4),3)):
        for p in permutations(range(3)):
            sg=(-1)**sum(p[a]>p[b] for a,b in combinations(range(3),2))
            W[idx[tuple(tr[a] for a in p)],col]=sg
    assert np.array_equal(W.conj().T@W,6*M)
    assert all(np.array_equal(S@W,-W) for S in swaps)
    A=3*D+sum(swaps) # twice the pair-symmetric parent
    assert np.array_equal(A@(A-3*D)@(A-6*D),np.zeros((64,64)))
    assert np.trace((A-3*D)@(A-6*D))==18*4
    assert np.trace(A@(A-3*D))==18*20
    K=np.zeros((64,64),complex);checks=0
    for i,j in combinations(range(5),2):
        B=G[i]@G[j]
        J=np.kron(np.kron(B,M),M)+np.kron(np.kron(M,B),M)+np.kron(np.kron(M,M),B)
        K-=J@J
        # Exact projection invariance, with W unnormalized.
        assert np.array_equal(6*J@W,W@(W.conj().T@J@W))
        checks+=1
    assert np.array_equal(K@W,10*W) # normalized Casimir 5/2
    return {'antisymmetric_rank':4,'symmetric_pair_parent_spectrum':{'0':4,'3/2':40,'3':20},'gap':'3/2','spin5_casimir':'5/2','spin5_kernel_invariance_checks':checks,'joint_payload_dimension':1400,'central_sign':-1}

def gauge_ed():
    words=list(product(range(4),repeat=3));idx={w:i for i,w in enumerate(words)}
    E=np.array([sum(w[i]!=w[j] for i,j in combinations(range(3),2)) for w in words])
    def mat(signs):
        H=np.zeros((64,64),float)
        for col,w in enumerate(words):
            for a in range(3):
                for s in [-1,1]:
                    y=list(w);y[a]=(y[a]+s)%4
                    phase=signs[a] if {w[a],y[a]}=={0,3} else 1
                    H[idx[tuple(y)],col]=-phase
        assert np.array_equal(H,H.T)
        return H
    A=mat([1,1,1]);B=mat([1,-1,-1]);out=[]
    for t in [.01,.02,.04,.08]:
        eigA=np.linalg.eigvalsh(np.diag(E)+t*A)[:4]
        eigB=np.linalg.eigvalsh(np.diag(E)+t*B)[:4]
        ratio=float((eigB.mean()-eigA.mean())/t**4)
        assert abs(ratio-1)<.1
        out.append({'h':t,'flux_gap_over_h4':ratio})
    return out

def spatial(d,L,ks,ts):
    coords=list(product(range(L),repeat=d));N=len(coords);idx={x:i for i,x in enumerate(coords)}
    X=np.array(coords)
    # Relative positions r2,r3; use first particle as translation origin.
    pair=np.array(list(product(range(N),repeat=2)))
    rr=pair[:,0];ss=pair[:,1];row=np.arange(N*N)
    # 0 if clustered, 2 if exactly one equal pair, 3 otherwise; each unequal pair costs U.
    E=3-(rr==0).astype(int)-(ss==0).astype(int)-(rr==ss).astype(int)
    result=[]
    for k in ks:
        edges=[]
        for ax in range(d):
            for sg in [-1,1]:
                a=np.zeros(d,int);a[ax]=sg
                nxt=np.array([idx[tuple(x)] for x in (X+a)%L]);prev=np.array([idx[tuple(x)] for x in (X-a)%L])
                edges.append((prev[rr]*N+prev[ss],np.exp(-2j*np.pi*np.dot(k,a)/L)))
                edges.append((nxt[rr]*N+ss,1))
                edges.append((rr*N+nxt[ss],1))
        Hhop=csr_matrix((np.concatenate([-np.full(N*N,phase,dtype=complex) for _,phase in edges]),(np.tile(row,len(edges)),np.concatenate([a for a,_ in edges]))),shape=(N*N,N*N))
        assert np.max(np.abs((Hhop-Hhop.getH()).data),initial=0)<1e-12
        for h in ts:
            H=diags(E,format='csr',dtype=float)+h*Hhop
            vals,vec=eigsh(H,k=1,which='SA',tol=2e-13,v0=np.exp(1j*np.arange(N*N)*.01))
            e=float(vals[0]);p=float(abs(vec[0,0])**2)
            assert np.linalg.norm(H@vec[:,0]-e*vec[:,0])<1e-9
            perturb=-(3*(2*d)/2)*h*h-3*h**3*sum(np.cos(2*np.pi*np.array(k)/L))
            v=6*d*h;delta=2
            ebd=v*v/(delta-v);err=v**4/(delta**2*(delta-v))+v*v*ebd/(delta-v)**2
            pb=1/(1+(v/(delta-v))**2)
            assert abs(e-perturb)<=err+1e-10 and p>=pb-1e-10
            result.append(dict(d=d,L=L,k=list(k),h=h,energy=e,third_order=float(perturb),abs_error=float(abs(e-perturb)),rigorous_error_bound=err,cluster_weight=p,cluster_weight_lower_bound=pb))
    return result

def paths():
    # Gauge on a four-cycle: links 0->1->2->3->0. Last crossing has prescribed central holonomy.
    # Center characters of three triality constituents at identity and three nonidentity elements.
    chars=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    out=[]
    for signs in chars:
        start=(0,0,0);front={start:Fraction(1)}
        totals=[]
        for n in range(1,5):
            nxt={}
            for x,w in front.items():
                for a in range(3):
                    for sg in (-1,1):
                        y=list(x);y[a]=(y[a]+sg)%4;y=tuple(y)
                        phase=signs[a] if {x[a],y[a]}=={3,0} else 1
                        # Hopping matrix element -t. Irreducible Feshbach sequences:
                        # proper intermediate states are not clustered; denominators are minus cost.
                        ww=-phase*w
                        if y[0]==y[1]==y[2]:
                            if n==1:raise AssertionError
                            # final cluster is emitted, not propagated further
                            nxt[('end',)+y]=nxt.get(('end',)+y,Fraction(0))+ww
                        else:
                            cost=sum(y[i]!=y[j] for i,j in combinations(range(3),2))
                            nxt[y]=nxt.get(y,Fraction(0))-ww/cost
            totals.append({str(x[1:]):str(w) for x,w in nxt.items() if x[0]=='end'})
            front={x:w for x,w in nxt.items() if x[0]!='end'}
        # second-order shift -3 (z=2), third order both adjacent center-neutral.
        assert totals[1][str(start)]=='-3'
        assert totals[2][str((1,1,1))]=='-3/2' and totals[2][str((3,3,3))]=='-3/2'
        out.append(totals)
    base=Fraction(out[0][3][str((0,0,0))])
    diffs=[Fraction(x[3][str((0,0,0))])-base for x in out]
    assert diffs==[0,1,1,1]
    return {'ring_irreducible_path_coefficients':out,'fourth_order_flux_cost_relative_to_identity':[str(x) for x in diffs]}

def main():
    results={'internal':internal(),'shear_spinor':shear_spinor(),'gauge_ed':gauge_ed(),'spatial':spatial(1,7,[(0,),(1,),(3,)],[.025,.05,.1])+spatial(2,5,[(0,0),(1,0),(2,2)],[.01,.025,.04])+spatial(3,4,[(0,0,0),(1,0,0),(1,1,0),(2,2,2)],[.01,.025]),'gauge':paths()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()
