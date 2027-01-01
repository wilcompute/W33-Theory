"""One qutrit input/output interpretation of tetrahedral 1+3+5 ladder, physicality boundary."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

def main():
    Jp=np.zeros((3,3),complex);Jp[1,0]=Jp[2,1]=np.sqrt(2)
    Jm=Jp.conj().T;Jx=(Jp+Jm)/2;Jy=(Jp-Jm)/(2j);Jz=np.diag([-1,0,1])
    I=np.eye(3);R=np.array([[0,0,1],[0,-1,0],[1,0,0]])
    plus=np.kron(Jp,I)+np.kron(I,Jp)
    ad=lambda A:np.kron(A,I)-np.kron(I,A.T)
    T=np.kron(I,R)
    assert np.max(abs(T.conj().T@plus@T-ad(Jp)))<1e-12
    # actual operator basis vectorization is row-major, so ad acts as AX-XA.
    K=[ad(A)for A in (Jx,Jy,Jz)]
    maxr=0
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        maxr=max(maxr,float(np.max(abs(K[i]@K[j]-K[j]@K[i]-1j*K[k]))))
    assert maxr<1e-12
    Cas=sum(A@A for A in K);w,U=np.linalg.eigh(Cas)
    assert np.allclose(w,[0]+[2]*3+[6]*5)
    # Vector sector spanned by physical spin components; quadrupole by symmetric traceless products.
    v=np.array([M.ravel() for M in (Jx,Jy,Jz)]).T
    assert np.max(abs(Cas@v-2*v))<1e-12
    Q=[]
    for i,j in it.combinations_with_replacement(range(3),2):
        M=K[i] # not used: local spin matrices define rank-two tensor
        J=(Jx,Jy,Jz)
        q=(J[i]@J[j]+J[j]@J[i])/2-(2/3)*I*(i==j)
        Q.append(q.ravel())
    Q=np.array(Q).T;assert np.linalg.matrix_rank(Q,tol=1e-10)==5
    assert np.max(abs(Cas@Q-6*Q))<1e-12
    # D=I+lambda ad(J+) is trace-preserving linear map but not Hermiticity preserving.
    lam=3.;D=np.eye(9)+lam*ad(Jp)
    # explicit |m=-1><m=-1| input, D output not Hermitian.
    rho=np.diag([1.,0,0]);out=(D@rho.ravel()).reshape(3,3)
    assert abs(np.trace(out)-1)<1e-12 and np.max(abs(out-out.conj().T))>1
    # Choi construction: physical map must have Hermitian positive Choi. Trace preservation alone insufficient.
    S=np.zeros((9,9),complex)
    for a,b in it.product(range(3),repeat=2):
        E=np.zeros((3,3));E[a,b]=1
        S+=np.kron(E,(D@E.ravel()).reshape(3,3))
    assert np.max(abs(S-S.conj().T))>1
    assert np.max(abs(np.trace(S.reshape(3,3,3,3),axis1=1,axis2=3)-I))<1e-12
    # Exact coherent LCU of ordinary conjugation operations: ad(J) spectrum [-2..2].
    # f(K)=(1-sqrt2)sin(pi K/2)+2 sin(pi K/4)=K.
    coeffs=[]
    for M in (Jx,Jy):
        A=ad(M);F=np.zeros((9,9),complex)
        for a,t in ((1-np.sqrt(2),np.pi/2),(2.,np.pi/4)):
            for sign in (1,-1):
                U=expm(1j*sign*t*M)
                rot=np.kron(U,U.conj())
                F+=sign*a/(2j)*rot
                coeffs.append(abs(a/2))
        assert np.max(abs(F-A))<1e-12
    alpha=1+lam*sum(coeffs)
    # A coherent block with this success normalization is contractive;
    # but stochastic mixing cannot implement the nilpotent derivative.
    assert np.linalg.norm(D,2)<=alpha
    # Geometric transport on process operator amplitudes can use D; actual channel
    # requires additional coherent control and postselection/encoding reference.
    data={'casimir_spectrum':list(map(float,w)),'operator_subspace_ranks':[1,3,5],
          'ladder_adjoint_intertwiner_residual':float(np.max(abs(T.conj().T@plus@T-ad(Jp)))),
          'Lie_residual':maxr,'map_trace_preserved':True,
          'output_antihermiticity_residual':float(np.max(abs(out-out.conj().T))),
          'Choi_antihermiticity_residual':float(np.max(abs(S-S.conj().T))),
          'LCU_terms':9,'LCU_coefficient_l1':float(alpha),'LCU_unitary_normalization_bound':float(np.linalg.norm(D,2)),
          'scope':'operator/Choi Hilbert-space interpretation, coherent pre/post operation controls required; not a causal qutrit channel without extra memory'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS qutrit adjoint equivalence, nonchannel residual',data['Choi_antihermiticity_residual'],'LCU normalization',alpha)
if __name__=='__main__':main()
