"""Joint magnetic–matter spectral stiffness, compact integer U(1) cube.
Run python repairgauge.py (NumPy/SciPy).
"""
import numpy as np
import itertools as it
import json
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,splu
from scipy.linalg import eigvalsh,eigh

V=list(it.product(range(2),repeat=3))
edges=[(u,v) for u,v in it.combinations(range(8),2) if sum(a!=b for a,b in zip(V[u],V[v]))==1]
B=np.zeros((8,12),int)
for e,(u,v) in enumerate(edges):B[u,e]=1;B[v,e]=-1
C=[]
for fixed in range(3):
    a,b=[i for i in range(3) if i!=fixed]
    for bit in range(2):
        x=[0,0,0];x[fixed]=bit
        p=[V.index(tuple(x))]
        for ax in [a,b,a,b]:x[ax]^=1;p.append(V.index(tuple(x)))
        row=np.zeros(12,int)
        for u,v in zip(p[:-1],p[1:]):
            e=edges.index(tuple(sorted((u,v))));row[e]=1 if u<v else -1
        C.append(row)
C=np.array(C)
assert not np.any(B@C.T)
tree=[];seen={0}
while len(seen)<8:
    for i,(u,v) in enumerate(edges):
        if (u in seen)^(v in seen):
            tree.append(i);seen.update([u,v]);break
chord=[i for i in range(12) if i not in tree]
Binv=np.rint(np.linalg.inv(B[1:,tree])).astype(int)
assert np.array_equal(B[1:,tree]@Binv,np.eye(7))
L=np.column_stack([np.eye(6),-C])
N=np.vstack([C,np.eye(12)])
assert np.max(abs(L@N))==0
def basis(M):
    e=np.zeros(((2*M+1)**5,12),int)
    e[:,chord]=list(it.product(range(-M,M+1),repeat=5))
    out=[]
    for x in range(8):
        q=np.eye(8,dtype=int)[0]-np.eye(8,dtype=int)[x]
        a=e.copy();a[:,tree]=(q[1:]-a[:,chord]@B[1:,chord].T)@Binv.T
        a=a[np.max(abs(a),axis=1)<=M]
        assert np.array_equal(a@B.T,np.tile(q,(len(a),1)))
        out.extend((x,tuple(v)) for v in a)
    return out
def model(M,U,K,t):
    states=basis(M);lookup={s:i for i,s in enumerate(states)}
    E=np.array([v for x,v in states]);xs=np.array([x for x,v in states]);n=len(states)
    H=diags(.5*U*np.sum(E**2,axis=1),format='csr')
    terms=[]
    for j in range(18):
        rs=[];cs=[];vals=[]
        for i,(x,v) in enumerate(states):
            v=np.array(v)
            if j<6:
                vp=v+C[j];y=x;weight=-K/2
            else:
                u,y=edges[j-6]
                if x!=u:continue
                vp=v.copy();vp[j-6]+=1;weight=-t
            k=lookup.get((y,tuple(vp)))
            if k is None:continue
            rs.append(k);cs.append(i);vals.append(weight)
        T=coo_matrix((vals,(rs,cs)),shape=(n,n)).tocsr()
        terms.append(T);H+=T+T.T
    return H,terms,E,xs
def calc(M,U,K,t,spectral=False):
    H,terms,E,xs=model(M,U,K,t);n=len(xs)
    vals,vecs=eigh(H.toarray()) if spectral else eigsh(H,k=2,which='SA',tol=1e-11,v0=np.linspace(1,2,n))
    idx=np.argsort(vals);vals=vals[idx];vecs=vecs[:,idx];psi=vecs[:,0]
    if psi.sum()<0:psi=-psi
    ev=vals[0]
    # Real vectors; physical first derivative is i times this anti-Hermitian term.
    A=np.stack([(T-T.T)@psi for T in terms],1)
    D=np.array([-np.vdot(psi,(T+T.T)@psi).real for T in terms])
    assert D.min()>0
    # Rank-one coordinate lift fixes null mode, source orthogonal to ground.
    # At psi-orthogonal rhs the extra diagonal contributes zero to bilinear form.
    j=int(np.argmax(abs(psi)));reg=np.zeros(n);reg[j]=1.
    inv=splu((H-diags(np.full(n,ev))+diags(reg)).tocsc())
    A-=psi[:,None]*(psi@A)[None,:]
    sol=inv.solve(A)
    R=2*A.T@sol;R=(R+R.T)/2
    Kjoint=np.diag(D)-R
    S=Kjoint[:6,:6]
    series=np.linalg.inv(np.diag(1/D[:6])+C@np.diag(1/D[6:])@C.T)
    W=np.linalg.norm(Kjoint@N)
    fact=np.linalg.norm(Kjoint-L.T@S@L)
    cross=np.linalg.norm(R[:6,6:]-S@C)
    matter=np.linalg.norm(R[6:,6:]-(np.diag(D[6:])-C.T@S@C))
    bound=eigvalsh(series-S)
    assert W<1e-8 and fact<1e-8 and cross<1e-8 and matter<1e-8
    assert min(eigvalsh(Kjoint))>-1e-8 and bound[0]>-1e-8
    assert min(eigvalsh(R))>-1e-8
    ratios=eigvalsh(S,series)
    # Link-circulation electric mode and matter-vs-magnetic inverse moment:
    f=C[0]/2
    ef=E@f; b=ef*psi; b-=psi*(psi@b)
    q=N@f; total=A@q; mag=A[:,:6]@(C@f);mat=A[:,6:]@f
    comm=np.linalg.norm(total-(H@b-ev*b)*(-1))
    # A = (T-T.T)psi, [E_f,H]psi = A q = -(H-E0) E_f psi
    assert comm<1e-9
    em1=float(2*b@(H@b-ev*b))
    match=abs(q@R@q-em1)
    assert match<1e-8
    b0=float(b@b);b1=float(b@(H@b-ev*b));b2=float(np.linalg.norm(H@b-ev*b)**2)
    row=dict(M=M,U=U,K=K,t=t,dimension=n,ground=float(ev),gap=float(vals[1]-ev),charges_mean=[float(np.sum(psi[xs==x]**2)) for x in range(8)],D_magnetic=D[:6].tolist(),D_matter=D[6:].tolist(),relative_stiffness_eig=eigvalsh(S).tolist(),series_bound_generalized_eig=ratios.tolist(),min_bound=float(bound[0]),mixed_inverse_norm=float(np.linalg.norm(R[:6,6:])),Ward_residual=W,factor_residual=fact,cross_residual=cross,matter_residual=matter,electric_moment_residual=match,total_current_identity=comm,electric_probe_variance=b0,electric_probe_mean_energy=b1/b0,electric_probe_rel_energy_variance=b2*b0/b1**2-1,magnetic_inverse_weight=float(2*mag@inv.solve(mag)),matter_inverse_weight=float(2*mat@inv.solve(mat)),cross_inverse_weight=float(2*mag@inv.solve(mat)),total_inverse_weight=em1)
    if spectral:
        weights=abs(vecs[:,1:].T@b)**2
        groups=[]
        for w,p in zip(vals[1:],weights):
            if groups and abs(w-ev-groups[-1][0])<1e-8:groups[-1][1]+=float(p/b0)
            else:groups.append([float(w-ev),float(p/b0)])
        row['pole_table_strongest']=sorted([g for g in groups if g[1]>1e-7],key=lambda g:-g[1])[:8]
        row['complete_weight_fraction']=float(weights.sum()/b0)
        row['largest_pole_fraction']=max(g[1] for g in groups)
    # finite phase response via direct ground energies, one relative flux p0
    if spectral:
        h=.002;angles=np.zeros(18);angles[0]=h
        Htw=H.astype(complex)
        for a,T in zip(angles,terms):
            if a:Htw+=(np.exp(1j*a)-1)*T+(np.exp(-1j*a)-1)*T.T
        eplus=eigsh(Htw,k=1,which='SA',tol=1e-11,v0=psi.astype(complex),return_eigenvectors=False)[0]
        row['twist_curvature_direct']=float(2*(eplus-ev)/h**2);row['twist_curvature_pred']=float(S[0,0])
        assert abs(row['twist_curvature_direct']-S[0,0])<1e-5
    return row
if __name__=='__main__':
    runs=[calc(1,1.,K,t,True) for K,t in [(1.,.2),(1.,1.),(5.,.2),(5.,1.)]]
    runs.append(calc(2,1.,5.,1.,False))
    result=dict(status='PASS',edges=12,vertices=8,plaquettes=6,ward_rank=12,relative_phase_directions=6,runs=runs)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
