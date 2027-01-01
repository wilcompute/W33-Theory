"""External Peierls twist screening and exact dynamical-current Ward identity.
Actual leading native light Gauss space plus labelled heavy ring comparator.
"""
from pathlib import Path
import itertools as it,json,math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh,cg,LinearOperator
from light_link import setup
from junction_statistics import graph_edges

def pot(shape,edges,coords):
    # Two probes: uniform x, and a transverse shear a_y=x/(Lx-1),
    # neither requires Fourier periodicity of open geometry.
    out={}
    for kind in ('flat_x','curl_xy'):
        a=[]
        for u,v in edges:
            d=next(i for i in range(3)if coords[u][i]!=coords[v][i])
            a.append(float(d==0) if kind=='flat_x' else float(d==1)*coords[u][0]/(shape[0]-1))
        out[kind]=np.array(a)
    return out

def twist(H,D,theta):
    M=H.tocoo()
    return coo_matrix((M.data*np.exp(1j*theta*(D[M.row]-D[M.col])),(M.row,M.col)),shape=H.shape).tocsr()
def derivative(H,D,n):
    M=H.tocoo()
    return coo_matrix((M.data*(1j*(D[M.row]-D[M.col]))**n,(M.row,M.col)),shape=H.shape).tocsr()
def ground(H):
    if H.shape[0]<500:
        e,V=np.linalg.eigh(H.toarray());return e[0],V[:,0],float(e[1]-e[0])
    e,V=eigsh(H,k=2,which='SA',v0=np.sin(np.arange(H.shape[0])*.317+.13),tol=1e-11)
    idx=np.argsort(e);return e[idx[0]],V[:,idx[0]],float(e[idx[1]]-e[idx[0]])

def matsubara(A,e,g,D,K,J):
    # K is diamagnetic expectation; J matrix times g purely imaginary.
    # At zero curl of the ring (or lambda=0), J=-i(H-E0)D g.
    n=A.shape[0];d=(D-float((abs(g)**2)@D))*g
    M=lambda x:A@x-e*x
    h=M(d);j=1j*(J@g) # then h for the exact commutator sign
    assert np.linalg.norm(h-j)<1e-7
    diam=2*float(d@h)
    assert abs(diam-K)<1e-7
    # Spectral identity K_para(0)=K_dia. At finite Matsubara ν, solve
    # (A-E)^2+ν², independently applying J and D spectral expressions.
    rows=[]
    for nu in (.1,.3,1.,3.):
        L=LinearOperator((n,n),matvec=lambda x:M(M(x))+nu*nu*x,dtype=float)
        x,info=cg(L,d,rtol=1e-11,atol=1e-13,maxiter=20000);assert info==0
        y,info=cg(L,h,rtol=1e-11,atol=1e-13,maxiter=20000);assert info==0
        k1=2*nu*nu*float(d@M(x));k2=K-2*float(h@M(y))
        assert abs(k1-k2)<2e-7 and k1>=-1e-9 and k1<=K+1e-8
        rows.append(dict(imag_frequency_over_t=nu,screened_kernel_over_t=k1,independent_kernel_over_t=k2,residual=abs(k1-k2)))
    return dict(diamagnetic_over_t=K,static_paramagnetic_over_t=diam,static_stiffness_zero_residual=abs(diam-K),matsubara=rows)

def run(shape):
    H,P,configs,occs,j0,faces,static,meta=setup(shape)
    coords,edges,inc=graph_edges(shape);A,potentials=None,pot(shape,edges,coords)
    n=H.shape[0];probes=[]
    lambdas=(0.,33/470596,.01)
    gs=[ground(H+lam*P)for lam in lambdas]
    for key,a in potentials.items():
        D=np.array([sum(a[j]*((s>>j)&1)for j in range(len(edges)))for s in configs]);D-=D.mean()
        curls=[sum(sg*a[k]for sg,k in zip((1,1,-1,-1),face))for face in faces]
        J=derivative(H,D,1);K=derivative(H,D,2)
        data=[]
        for lam,(e,g,gap) in zip(lambdas,gs):
            A=H+lam*P;g=g.real
            K0=float(np.real(g@K@g));f=[]
            for theta in (.07,.4,1.2):
                left=twist(H,D,theta)+lam*P
                right=H+lam*twist(P,D,-theta)
                R=twist(right,D,theta)-left
                err=max(abs(R.data),default=0.)
                assert err<1e-12
                # Evaluate exact variational upper bound even at large phase.
                delta=float(np.real(g@(right@g))-e)
                bound=lam*sum(1-np.cos(theta*x)for x in curls)
                assert delta<=bound+1e-9
                entry=dict(theta=theta,unitary_equivalence_residual=float(err),trial_energy_shift_over_t=delta,positive_upper_bound_over_t=float(bound))
                # True spectra on small box. For large box verify one
                # representative nonzero-curvature twisted spectrum.
                if n<500:
                    ev=np.linalg.eigvalsh(left.toarray());shift=float(ev[0]-e)
                    assert shift<=delta+1e-9
                    if lam==0 or key=='flat_x':
                        assert abs(shift)<1e-10
                        ev0=np.linalg.eigvalsh(A.toarray())
                        assert np.max(abs(ev-ev0))<1e-10
                    entry['ground_shift_over_t']=shift
                elif key=='curl_xy' and theta==.4 and lam==.01:
                    ev=eigsh(left,k=1,which='SA',v0=g.astype(complex),return_eigenvectors=False,tol=1e-10)[0]
                    shift=float(ev-e);assert shift<=delta+1e-8;entry['ground_shift_over_t']=shift
                f.append(entry)
            base=dict(ring_over_t=lam,ground_over_t=float(e),gap_over_t=gap,twists=f)
            # Flat twists or lam=0 give the exact static Kubo cancellation.
            if lam==0 or key=='flat_x':
                base['ward']=matsubara(A,e,g,D,K0,J)
            if n<500:
                es,V=np.linalg.eigh(A.toarray());j=V[:,1:].conj().T@(J@g)
                assert es[1]>es[0]+1e-8
                stiffness=K0-2*float(np.sum(abs(j)**2/(es[1:]-es[0])))
                assert stiffness<=lam*sum(x*x for x in curls)+1e-8
                if lam==0 or key=='flat_x':assert abs(stiffness)<1e-8
                base['exact_static_curvature_over_t']=float(stiffness)
                base['static_positive_upper_bound_over_t']=float(lam*sum(x*x for x in curls))
            data.append(base)
        probes.append(dict(probe=key,sum_plaquette_curls_squared=float(sum(x*x for x in curls)),results=data))
    return dict(shape=shape,states=n,links=len(edges),plaquettes=len(faces),probe=probes)

def main():
    out=dict(scope='external relative matter twist in actual projected spin-half Gauss hopping + supplied heavy ring comparator, not internal photon stiffness',controls=[run(shape)for shape in ((2,2,2),(3,2,2))])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS static phase screening, dynamic Ward',[(x['states'],x['probe'][1]['results'][-1]['twists'][1])for x in out['controls']])
if __name__=='__main__':main()
