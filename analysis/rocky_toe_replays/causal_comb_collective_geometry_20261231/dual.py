"""Pascal-rank loss law and collective conjugate-charge exchange."""
import itertools as it,math,json,numpy as np
from scipy.sparse import coo_matrix,csr_matrix
def sign(v):
    return (-1)**sum(v[i]>v[j] for i in range(len(v)) for j in range(i+1,len(v)))
def wedge(d):
    rows=[];cols=[];vals=[]
    for l in range(d):
        for p in it.permutations([v for v in range(d) if v!=l]):
            rows.append(np.ravel_multi_index(p,(d,)*(d-1)));cols.append(l);vals.append(sign((l,)+p)/math.sqrt(math.factorial(d-1)))
    return coo_matrix((vals,(rows,cols)),shape=(d**(d-1),d)).tocsr()
def swaprows(d,n,i,j):
    idx=np.arange(d**n).reshape((d,)*n)
    return idx.swapaxes(i,j).ravel()
def main():
    cases=[];controls=[];errs=[];transpose_checks=0
    for d in range(2,10):
        for k in range(1,d):
            B=list(it.combinations(range(d),k));C=list(it.combinations(range(d),d-1-k));D=len(B);R=len(C);Z=math.comb(d-1,k)
            # raw Kraus matrices: wedge splitting with exact shuffle sign
            A=np.zeros((R,D,d),dtype=int)
            for j,L in enumerate(C):
                for i,S in enumerate(B):
                    if set(L)&set(S):continue
                    l,=set(range(d))-set(L)-set(S)
                    A[j,i,l]=sign((l,)+S+L)
            G=A.reshape(R,-1)@A.reshape(R,-1).T
            assert np.array_equal(G,np.eye(R,dtype=int)*(k+1))
            assert np.array_equal(np.einsum('rij,rik->jk',A,A),np.eye(d,dtype=int)*Z)
            assert np.array_equal(np.einsum('rij,rkj->ik',A,A)*D,np.eye(D,dtype=int)*d*Z)
            # normalized Petz Kraus matrices B_j = sqrt(D/d) A_j^T / sqrt(Z)
            # entanglement fidelity via exact Gram trace
            numerator=D*int(np.sum(G**2));denominator=d**3*Z**2
            assert numerator*d*R==D*denominator
            if k==1:
                for u in range(d):
                    for v in range(d):
                        target=(np.eye(d,dtype=int) if u==v else np.zeros((d,d),int))
                        target[v,u]-=1
                        assert np.array_equal(A[:,:,u].T@A[:,:,v],target)
                        transpose_checks+=1
            F=D/(d*R)
            cases.append({'d':d,'surviving':k,'binomial_output':D,'binomial_rank':R,'optimal_entanglement_fidelity':F})
    for d in [2,3,4,5]:
        W=wedge(d);E=csr_matrix(np.eye(d));V=csr_matrix(__import__('scipy').sparse.kron(E,W))
        H=sum((V[swaprows(d,d,0,j)] for j in range(1,d)),csr_matrix(V.shape))
        eff=(V.T@H).toarray();phi=np.eye(d).ravel()/np.sqrt(d)
        target=np.eye(d*d)-d*np.outer(phi,phi)
        rr=float(np.max(abs(eff-target)));leak=float(np.max(abs((H-V@csr_matrix(eff)).data),initial=0))
        controls.append({'d':d,'type':'fundamental_dual','physical_qudits':d,'reduced_eigenvalues':np.linalg.eigvalsh(eff).round(9).tolist(),'residual':rr,'leak':leak})
        errs.extend([rr,leak])
        if d<=4:
            V=csr_matrix(__import__('scipy').sparse.kron(W,W));n=2*(d-1)
            H=sum((V[swaprows(d,n,i,j)] for i in range(d-1) for j in range(d-1,n)),csr_matrix(V.shape))
            eff=(V.T@H).toarray()
            target=(d-2)*np.eye(d*d)+np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
            rr=float(np.max(abs(eff-target)));leak=float(np.max(abs((H-V@csr_matrix(eff)).data),initial=0))
            controls.append({'d':d,'type':'dual_dual','physical_qudits':n,'residual':rr,'leak':leak});errs.extend([rr,leak])
    assert max(errs)<1e-12
    print(json.dumps({'status':'pass','pascal_cases':cases,'exact_integer_checks':len(cases)*4+transpose_checks,'contravariant_matrix_unit_checks':transpose_checks,'collective_exchange':controls,'max_residual':max(errs)},indent=2))
if __name__=='__main__':main()
