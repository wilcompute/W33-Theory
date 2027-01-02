"""Finite collective-clock spin test of relative-phase scalar force and linear pole."""
from pathlib import Path
import numpy as np,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.sparse.linalg import eigsh,cg,LinearOperator

def spin(S):
    d=int(2*S+1);m=np.arange(d)-S
    Z=diags(m,format='csr')
    P=diags(np.sqrt(S*(S+1)-m[:-1]*(m[:-1]+1)),offsets=-1,shape=(d,d),format='csr')
    X=(P+P.T)/2;Y=(P-P.T)/(2j)
    return X,Y,Z

def op(A,i,d,N):
    a=eye(1,format='csr')
    for j in range(N):a=kron(a,A if j==i else eye(d,format='csr'),format='csr')
    return a

def case(S,J,U,h,N=4):
    X,Y,Z=spin(S);d=X.shape[0];D=d**N
    xs=[op(X,i,d,N) for i in range(N)];ys=[op(Y,i,d,N)for i in range(N)];zs=[op(Z,i,d,N)for i in range(N)]
    H=csr_matrix((D,D),dtype=float);I=eye(D,format='csr')
    for i in range(N):
        j=(i+1)%N
        H+=(J/S)*(S*S*I-xs[i]@xs[j]-(ys[i]@ys[j]).real-zs[i]@zs[j])
        H+=U/(2*S)*(ys[i]@ys[i]).real+h*(S*I-zs[i])
    H=H.tocsr();H.eliminate_zeros()
    assert (H-H.T).nnz==0
    rng=np.random.default_rng(12345);x0=rng.normal(size=D)
    vals,vecs=eigsh(H,k=1,which='SA',v0=x0,tol=2e-11)
    e0=float(vals[0]);psi=vecs[:,0];A=H-e0*I
    ground_res=float(np.linalg.norm(A@psi));assert ground_res<2e-8
    K=LinearOperator((D,D),matvec=lambda v:A@v+psi*(psi@v),dtype=float)
    diag=A.diagonal()+psi**2;diag=np.maximum(diag,1e-8)
    P=LinearOperator((D,D),matvec=lambda v:v/diag,dtype=float)
    rows=[]
    for ell in (0,1,2):
        f=np.cos(np.arange(N)*2*np.pi*ell/N);f/=np.linalg.norm(f)
        q=sum((x*f[i]/np.sqrt(S) for i,x in enumerate(xs)))
        p=sum((y*f[i]/np.sqrt(S) for i,y in enumerate(ys)))
        source=q@psi;source-=psi*(psi@source)
        w=float(source@source)
        u,info=cg(K,source,M=P,rtol=1e-10,atol=1e-12,maxiter=5000);assert info==0
        resid=float(np.linalg.norm(K@u-source));assert resid<2e-8
        chi=float(2*source@u)
        av=A@source;m1=float(source@av);m2=float(av@av)
        om=m1/w;var=max(0.,m2/w-om**2)
        lam=2*(1-np.cos(2*np.pi*ell/N))
        om0=np.sqrt((J*lam+h)*(J*lam+U+h));chi0=1/(J*lam+h)
        # Conservative spectral pole evidence: mean, relative variance and susceptibility.
        rows.append(dict(mode=ell,laplacian=float(lam),omega_mean=om,omega_harmonic=float(om0),variance=var,chi=chi,chi_harmonic=float(chi0),chi_ratio=chi/chi0,omega_ratio=om/om0,residual=resid,
                         phase_variance_scaled=w/S,phase_variance_harmonic_scaled=.5*np.sqrt((J*lam+U+h)/(J*lam+h))/S,observed_commutator=float((psi@(q@(p@psi)-p@(q@psi))).imag)))
    order=float(sum(psi@(z@psi) for z in zs)/(N*S))
    assert abs(rows[0]['chi']*h-order)<1e-8 # exact uniform transverse Ward identity
    bond_corr=float(psi@(xs[0]@(xs[1]@psi)))/S**2
    pair_ready=(1+bond_corr)/4
    # Uniform phase source is odd under pi rotation around the pin axis;
    # the even XX term cannot contribute linearly to pair readiness.
    q0=sum(xs)/np.sqrt(N*S);src=q0@psi;src-=psi*(psi@src)
    z0,info=cg(K,src,M=P,rtol=1e-10,atol=1e-12,maxiter=5000);assert info==0
    pair_even_response=abs(float(2*(xs[0]@(xs[1]@psi))@z0))/(4*S*S)
    assert pair_even_response<1e-8
    return dict(pair_ready=pair_ready,uniform_pair_rate_exponent=1/(2*pair_ready),inferred_gamma=1/(2*pair_ready)-1,pair_even_response=pair_even_response,uniform_Ward_residual=abs(rows[0]['chi']*h-order),S=S,J=J,U=U,pin=h,dim=D,ground=e0,ground_residual=ground_res,ordered_fraction=order,rows=rows)

def main():
    rows=[]
    for S in (1,2,4,6,8):
        a=case(S,1.,2.,.2);rows.append(a);print('fixed stiffness',S,a['ordered_fraction'],[(r['chi_ratio'],r['omega_ratio'])for r in a['rows']],flush=True)
    for S in (1,2,4,6):
        a=case(S,1./S,.25*S,.2/S);rows.append(a);print('fixed phase-force',S,a['ordered_fraction'],[(r['chi_ratio'],r['phase_variance_scaled'])for r in a['rows']],flush=True)
    out=dict(cases=rows,scope='Actual finite easy-plane spin parent in small explicit in-plane pin; harmonic thermodynamic phase and gravity interpretation conditional, not spontaneous pin removal or GR.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS finite easy-plane relative-phase response')
if __name__=='__main__':main()
