"""Oriented Lorentz 4-volume as a protected null-spinor observable."""
import numpy as np,itertools,json
from math import comb
P=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
def kron(x):
    out=np.array([[1]],complex)
    for y in x:out=np.kron(out,y)
    return out
def parity(q):return (-1)**sum(q[i]>q[j] for i in range(len(q)) for j in range(i+1,len(q)))
def op_site(a,i):return kron([P[a if j==i else 0] for j in range(4)])
def perm_matrix(q):
    mat=np.zeros((16,16))
    for j in range(16):
        b=[(j>>(3-i))&1 for i in range(4)];k=sum(b[q[i]]<<(3-i) for i in range(4));mat[k,j]=1
    return mat
def reduce(v,sites):
    rest=[i for i in range(4) if i not in sites];m=v.reshape([2]*4).transpose(tuple(sites)+tuple(rest)).reshape(2**len(sites),-1)
    return m@m.conj().T
def norm(a):return float(np.max(abs(a)))
def main():
    O=sum(parity(q)*kron([P[i] for i in q]) for q in itertools.permutations(range(4)))
    J=[sum(op_site(a,i) for i in range(4))/2 for a in (1,2,3)]
    J2=sum(j@j for j in J);I=np.eye(16)
    P0=(J2-2*I)@(J2-6*I)/12
    assert norm(O@O-192*P0)<1e-12
    vals,V=np.linalg.eigh(O);a,b=V[:,0],V[:,-1];C=np.column_stack([a,b])
    assert norm(C@C.conj().T-P0)<1e-12
    ncheck=0;res=0
    for q in itertools.permutations(range(4)):
        S=perm_matrix(q);res=max(res,norm(S@O@S.T-parity(q)*O));ncheck+=1
    assert res<1e-12
    kl=0;pair=0;triple=0
    for i in range(4):
        for z in range(4):
            kl=max(kl,norm(C.conj().T@op_site(z,i)@C-(1 if z==0 else 0)*np.eye(2)))
    for i,j in itertools.combinations(range(4),2):
        ra,rb=reduce(a,[i,j]),reduce(b,[i,j])
        pair=max(pair,norm(ra-rb))
        S=perm_matrix(tuple(j if k==i else i if k==j else k for k in range(4)))
        # Coherent qubit cannot correct two erasures: swap is nonscalar.
        M=C.conj().T@S@C
        assert norm(M-np.trace(M)*np.eye(2)/2)>.99
        assert abs(np.trace(ra@((np.eye(4)-sum(np.kron(P[k],P[k]) for k in (1,2,3)))/4)).real-.5)<1e-12
    for sites in itertools.combinations(range(4),3):
        ra,rb=reduce(a,list(sites)),reduce(b,list(sites))
        d=np.linalg.norm(ra-rb,ord='nuc')/2
        assert abs(d-1)<1e-12;triple+=1
    # Exact local oriented cyclic-exchange representation and ternary readout.
    def S(i,j):return perm_matrix(tuple(j if k==i else i if k==j else k for k in range(4)))
    def cyc(sites):
        i,j,k=sites; return S(i,j)@S(j,k)
    OS=np.zeros_like(O)
    for i in range(4):
        Z=cyc([j for j in range(4) if j!=i])
        OS+=2j*((-1)**i)*(Z-Z.T)
        assert norm(Z@Z@Z-I)<1e-12
    assert norm(O-OS)<1e-12
    Z=cyc([1,2,3])
    assert norm((8j*(Z-Z.T)-O)@C)<1e-12
    w=np.exp(2j*np.pi/3);F=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)
    pointer=[]
    for v in (a,b):
        ent=np.stack([v,Z@v,Z@Z@v])/np.sqrt(3)
        out=F.conj().T@ent;probs=np.sum(abs(out)**2,axis=1)
        assert abs(probs.max()-1)<1e-12
        pointer.append([float(x) for x in probs])
    assert np.argmax(pointer[0])!=np.argmax(pointer[1])
    # Check simultaneous unnormalized SL2(C) Lorentz congruence.
    rng=np.random.default_rng(7101);filterres=0;detres=0
    tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    rho=[sum(x*Pa for x,Pa in zip([1,*n],P))/2 for n in tetra]
    exactdet=float(np.linalg.det(np.column_stack([np.ones(4),tetra])))
    product=float(np.trace(O@kron(rho)).real)
    assert abs(product-exactdet)<1e-12
    for z in range(64):
        x=(rng.normal()+1j*rng.normal())/3;y=(rng.normal()+1j*rng.normal())/3
        A=np.array([[1,x],[0,1]])@np.array([[1,0],[y,1]])
        B=kron([A]*4); filterres=max(filterres,norm(B.conj().T@O@B-O))
        nu=[A@r@A.conj().T for r in rho]
        K=np.array([[np.trace(Pa@r).real for Pa in P] for r in nu])
        detres=max(detres,abs(np.linalg.det(K)-exactdet))
    assert max(filterres,detres)<1e-10
    # Common rotation + boost invariant congruence algebra on arbitrary N:
    # zero spin sector exactly Cat(N/2), dim of Hermitian observable algebra Cat^2.
    rows=[]
    for N in range(1,21):
        d=comb(N,N//2)//(N//2+1) if N%2==0 else 0
        rows.append(dict(N=N,singlet=d,real_invariant_dimension=d*d))
    # Direct infinitesimal linear constraints for N=1..4; complex nullity same as real Hermitian dimension.
    direct=[]
    for N in range(1,5):
        D=2**N;Id=np.eye(D);jz=sum(kron([P[3] if i==site else P[0] for i in range(N)]) for site in range(N))/2
        js=[sum(kron([P[ax] if i==site else P[0] for i in range(N)]) for site in range(N))/2 for ax in (1,2,3)]
        constraints=[np.kron(Id,j)-np.kron(j.T,Id) for j in js]+[np.kron(Id,jz)+np.kron(jz.T,Id)]
        M=np.vstack(constraints);rank=int(np.linalg.matrix_rank(M,tol=1e-9));dim=D*D-rank
        assert dim==rows[N-1]['real_invariant_dimension'];direct.append([N,dim])
    return dict(volume_eigenvalues=[float(vals[0]),float(vals[-1])],nullity=14,permutation_checks=ncheck,permutation_residual=res,KL_residual=kl,two_share_classical_residual=pair,three_share_distinguishability_checks=triple,filter_count=64,filter_residual=filterres,determinant_residual=detres,regular_tetra_volume=exactdet,product_bound=16/(3*np.sqrt(3)),violation_ratio=4.5,cyclic_exchange_identity_residual=norm(O-OS),ternary_readout_probabilities=pointer,invariant_algebra=rows,direct_nullity=direct)
if __name__=='__main__':print(json.dumps(main(),indent=2))
