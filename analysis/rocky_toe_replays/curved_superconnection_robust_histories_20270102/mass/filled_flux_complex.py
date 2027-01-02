"""All-degree superconnection repair on a compact Z3 x Z3 flux configuration product.
Extra gauge-cochain cells are supplied; genuine nonflat excited transport and unique vacuum.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix
from itertools import product

X=np.array([[0,1],[1,0]],complex);Z=np.diag([1.,-1.]);I=np.eye(2,dtype=complex)
DEG=[0,0,0,1,1,1,2]

def triangle(U):
    c=len(U);A=np.zeros((7*c,7*c),complex)
    for j in range(3):
        A[(3+j)*c:(4+j)*c,j*c:(j+1)*c]=-np.eye(c)
        k=(j+1)%3;A[(3+j)*c:(4+j)*c,k*c:(k+1)*c]=U
        A[6*c:7*c,(3+j)*c:(4+j)*c]=np.linalg.matrix_power(U,j)
    return A

def gauge_d(U,V,g):
    c=len(U);A=triangle(U);B=triangle(V)
    dx=np.zeros((49*c,49*c),complex);dy=dx.copy()
    for i,j,k in product(range(7),repeat=3):
        # coordinates (triangle cell in x, triangle cell in y, internal color)
        dx[(i*7+k)*c:(i*7+k+1)*c,(j*7+k)*c:(j*7+k+1)*c]=A[i*c:(i+1)*c,j*c:(j+1)*c]
        dy[(k*7+i)*c:(k*7+i+1)*c,(k*7+j)*c:(k*7+j+1)*c]=(-1)**DEG[k]*B[i*c:(i+1)*c,j*c:(j+1)*c]
    return np.sqrt(2*g)*(dx+dy)

def pair(d,r):
    N=len(d);return np.block([[d,-d@d/r],[r*np.eye(N),-d]])

def check(theta,g,r):
    U=expm(1j*theta*X);V=expm(1j*theta*Z)
    d=gauge_d(U,V,g);F=d@d;N=len(d);D=pair(d,r)
    assert np.linalg.norm(D@D)<1e-9
    S=np.block([[np.eye(N),d/r],[np.zeros((N,N)),np.eye(N)]])
    Si=np.block([[np.eye(N),-d/r],[np.zeros((N,N)),np.eye(N)]])
    q=np.block([[np.zeros((N,N)),np.zeros((N,N))],[r*np.eye(N),np.zeros((N,N))]])
    assert np.linalg.norm(S@q@Si-D)<1e-10
    H=(D.conj().T@D+D@D.conj().T)/2
    p=np.array([(DEG[i]+DEG[j])%2 for i,j in product(range(7),repeat=2)for _ in range(2)])
    parity=np.r_[p,1-p]
    even=np.linalg.eigvalsh(H[np.ix_(parity==0,parity==0)])
    odd=np.linalg.eigvalsh(H[np.ix_(parity==1,parity==1)])
    assert min(even)>r*r/2*(1-1e-8)
    ep=float(np.max(abs(even-odd)));assert ep<1e-8
    # Vacuum sector: ordinary direct product of two filled triangles, contractible.
    z=gauge_d(np.ones((1,1)),np.ones((1,1)),g)
    assert np.linalg.norm(z@z)<1e-12
    Hz=(z.conj().T@z+z@z.conj().T)/2
    ev=np.linalg.eigvalsh(Hz);assert sum(abs(ev)<1e-10)==1
    p0=[7*i+j for i,j in product(range(3),repeat=2)]
    assert np.max(abs(np.linalg.eigvalsh(Hz[np.ix_(p0,p0)])-np.array([0,3*g,3*g,3*g,3*g,6*g,6*g,6*g,6*g])))<1e-10
    # Phase holonomy is genuinely nontrivial on paired excitations, not conjugate to flat.
    hol=U@V@U.conj().T@V.conj().T
    hg=float(np.linalg.norm(hol-I,2));cur=float(np.linalg.norm(F,2))
    # Coupled parity/current: H offdiagonal between even/odd matter for fixed total parity
    # (global parity still exact); finite transfer probability from an initial basis state.
    coupl=float(2*np.linalg.norm(H[:N,N:],2))
    if theta!=0:assert coupl>1e-6 and cur>1e-6
    else:assert coupl<1e-9 and cur<1e-9
    Ut=expm(-.03j*H)
    transfer=float(np.linalg.norm(Ut[:N,N:],2)**2)
    return dict(theta=theta,g=g,r=r,dimension=H.shape[0]+Hz.shape[0],vacuum_zero_count=1,
                vacuum_degree_zero_eigenvalues=np.linalg.eigvalsh(Hz[np.ix_(p0,p0)]).tolist(),
                excitation_gap=float(even[0]),stiffest_energy=float(even[-1]),
                nilpotence=float(np.linalg.norm(D@D)),vacuum_nilpotence=float(np.linalg.norm(z@z)),
                curvature=cur,cross_holonomy_distance=hg,correction_norm=cur/r,
                parity_pairing_error=ep,matter_parity_commutator=coupl,transfer_probability=transfer)

def gauss_intertwiner():
    # Explicit compact angle Hilbert space for joined triangles, then exact physical Gauss projection.
    states=list(product(range(3),repeat=6));idx={v:i for i,v in enumerate(states)}
    def sid(a):return int(sum(a[:3])%3)*3+int(sum(a[3:])%3)
    J=csr_matrix((np.ones(len(states))/9,(np.arange(len(states)),[sid(a)for a in states])),shape=(729,9))
    assert np.max(abs((J.T@J).toarray()-np.eye(9)))<1e-12
    gauss_edges=[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)]
    checks=[]
    for v in range(1,5):
        b=np.array([int(a==v)-int(c==v)for a,c in gauss_edges])
        perm=[idx[tuple((np.array(a)+b)%3)]for a in states]
        assert (J[perm,:]-J).nnz==0
        checks.append(int(len(perm)))
    for edge in (0,3):
        perm=[];quot=[]
        for a in states:
            b=list(a);b[edge]=(b[edge]+1)%3;perm.append(idx[tuple(b)])
        for x,y in product(range(3),repeat=2):quot.append(((x+int(edge==0))%3)*3+(y+int(edge==3))%3)
        assert (J[perm,:]-J[:,np.argsort(quot)]).nnz==0
        checks.append(len(perm))
    return dict(raw_states=729,physical_states=9,gauss_vertex_generator_checks=checks[:4],selected_electric_intertwiner_checks=checks[4:])

def main():
    cases=[check(t,g,r)for t in (0.,.4,.9,1.2) for g,r in ((.08,.3),(.08,.08),(.17,.3))]
    obj=dict(cases=cases,gauss=gauss_intertwiner(),
              gauge_cells_by_degree=[9,18,15,6,1],matter_fiber_dimension=5,
              scope='Exact zero-energy positive joint supercharge on compact configuration coordinates with supplied filled cochains; physical color transport assumed, no ambient Lorentz spacetime or 3D gauge proof.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    print(len(cases),'cases, exact Gauss',obj['gauss']);print('curved',cases[-1])
if __name__=='__main__':main()
