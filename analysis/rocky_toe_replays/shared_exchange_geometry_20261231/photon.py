import numpy as np
import scipy.sparse as sp
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
import itertools,json
from pathlib import Path
def build(N,M,e=1.,K=.8):
    rows=list(itertools.product(range(-M,M+1),repeat=N))
    ix={r:i for i,r in enumerate(rows)}
    x=np.array(rows); h=[]
    for j in range(N):
        D=2*x[:,j]**2
        D=D.astype(float)
        D += x[:,j]**2 if j==0 else .5*(x[:,j]-x[:,j-1])**2
        D += x[:,j]**2 if j==N-1 else .5*(x[:,j]-x[:,j+1])**2
        u=[];v=[]
        for i,r in enumerate(rows):
            if r[j]<M:
                z=list(r);z[j]+=1;u.append(ix[tuple(z)]);v.append(i)
        S=sp.coo_matrix((np.ones(len(u)),(u,v)),shape=(len(rows),len(rows))).tocsr()
        h.append(sp.diags(e*D/2)-K*(S+S.T)/2)
    return h,ix,x
def comm(a,b): return a@b-b@a
def chain(N,M,e,K):
    H,ix,x=build(N,M,e,K)
    Q=comm(H[1],H[0]);z=ix[(0,)*N]; t=ix[(0,)+(1,)*(N-1)]
    for h in H[2:]:
        Q=comm(h,comm(h,Q));Q.eliminate_zeros()
    got=Q[t,z]; exact=(e*K/8)*(-e*K/4)**(N-2)
    assert abs(got-exact)<1e-10
    # Electric link incidence representation of every flux configuration.
    # Horizontal top/bottom edges each plaquette, vertical edges shared.
    B=np.zeros((3*N+1,N),int); G=np.zeros((2*(N+1),3*N+1),int)
    for j in range(N):
        # oriented cyclic boundary bottom +, right +, top -, left -
        B[j,j]=1;B[N+j,j]=-1;B[2*N+j,j]=-1;B[2*N+j+1,j]=1
        G[j,j]=-1;G[j+1,j]=1
        G[N+1+j,N+j]=-1;G[N+1+j+1,N+j]=1
    for j in range(N+1):
        G[j,2*N+j]=-1;G[N+1+j,2*N+j]=1
    assert not np.any(G@B)
    return {'N':N,'M':M,'e':e,'K':K,'coefficient':float(got),'exact':exact,'dim':len(x)}
def two(e,K,M):
    H,ix,x=build(2,M,e,K);A,B=[h.toarray() for h in H]
    J=1j*comm(B,A); z=ix[(0,0)];t=ix[(0,1)]
    psi=np.zeros(len(x),complex);psi[z]=1/np.sqrt(2);psi[t]=1j/np.sqrt(2)
    expj=np.vdot(psi,J@psi).real
    assert abs(expj-e*K/8)<1e-12
    assert np.linalg.norm(1j*comm(A+B,A)-J)<1e-12
    vals=[]
    for dt in [.1,.05,.025,.0125,.00625,.003125]:
        a=expm(-1j*dt*A);b=expm(-1j*dt*B)
        W=b.conj().T@a.conj().T@b@a
        ramsey=np.vdot(psi,W@psi)
        vals.append([dt,ramsey.imag/dt**2,abs(ramsey-1)])
    assert abs(vals[-1][1]-expj)<.002
    tau=.31; b=expm(-1j*tau*B); At=b@A@b.conj().T
    eps=1e-6
    f=lambda s:expm(-1j*s*B)@A@expm(1j*s*B)
    derivative=(f(tau+eps)-f(tau-eps))/(2*eps)
    residual=np.linalg.norm(derivative+1j*comm(B,At))
    assert residual<1e-7
    return {'e':e,'K':K,'M':M,'current_expectation':expj,'current_norm':np.linalg.norm(J),'ramsey':vals,'flattening_derivative_residual':residual}
if __name__=='__main__':
    chains=[chain(N,M,e,K) for N,M in [(2,1),(3,1),(4,1),(5,1),(6,1),(2,2),(3,2),(4,2)] for e,K in [(1.,.8),(.7,1.2)]]
    controls=[two(e,K,2) for e,K in [(1.,.8),(.7,1.2),(0.,.8),(1.,0.)]]
    out={'chains':chains,'two_plaquettes':controls}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(chains),len(controls),'chain last',chains[-1], 'current',controls[0]['current_expectation'], 'Ramsey',controls[0]['ramsey'][-1])
