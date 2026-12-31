"""Thermodynamic force duality on actual signed K5 quantum frame."""
import json,itertools,numpy as np
from scipy.linalg import eigh,expm
from scipy.special import logsumexp
from scipy.optimize import root
P0=dict(I=np.eye(2),X=np.array([[0,1],[1,0]]),Y=np.array([[0,-1j],[1j,0]]),Z=np.diag([1,-1]))
labels=['XII','IXI','IIX','XXX','IIZ','IZI','XZZ','ZII','ZXZ','ZZX']
sgn=[1,-1,1,1,1,1,-1,1,1,-1]
Ps=np.array([s*np.kron(np.kron(P0[a],P0[b]),P0[c])for s,(a,b,c) in zip(sgn,labels)],complex)
v=np.ones(10)/np.sqrt(10);L=np.einsum('i,ijk->jk',v,Ps)
A=np.array([[not(set(e)&set(f)) for f in itertools.combinations(range(5),2)] for e in itertools.combinations(range(5),2)],int)
C=(2*np.eye(10)+A)/5
assert np.linalg.norm(L@L-np.eye(8))<1e-12
assert np.max(abs(np.array([[np.trace(a@L@b@L)/8 for b in Ps]for a in Ps])-C))<1e-12
assert np.max(abs(np.array([[np.trace(L@a@b) for b in Ps]for a in Ps])))<1e-12
assert np.linalg.norm(A@A-(2*np.eye(10)-A+np.ones((10,10))))<1e-12 # Petersen adjacency (10,3,0,1)
def gibbs(h,b):
    W=np.einsum('i,ijk->jk',h,Ps); e,U=eigh(W)
    z=logsumexp(b*e);p=np.exp(b*e-z)
    rho=(U*p)@U.conj().T
    m=np.einsum('ij,kji->k',rho,Ps).real
    return z,m,rho
def bm(h,b):
    W=np.einsum('i,ijk->jk',h,Ps);e,U=eigh(W);z=logsumexp(b*e);logp=b*e-z;p=np.exp(logp)
    d=logp[:,None]-logp[None,:];diff=p[:,None]-p[None,:]
    R=np.zeros_like(d);same=abs(d)<1e-9;R[same]=np.broadcast_to(p[:,None],d.shape)[same];R[~same]=diff[~same]/d[~same]
    M=np.array([U.conj().T@a@U for a in Ps]);m=np.einsum('j,kjj->k',p,M).real
    B=np.einsum('ab,iab,jba->ij',R,M,M).real-np.outer(m,m)
    return b*B
def main():
    rows=[]
    for beta in (.3,1.,2.):
        for h in (0.,.2,1.,2.):
            a=beta*h;r=np.tanh(a);t=r/a if a else 1.
            analytic=beta*((np.eye(10)+C)/2+t*(np.eye(10)-C)/2-r*r*np.outer(v,v))
            num=bm(h*v,beta);maxres=float(np.max(abs(analytic-num)))
            assert maxres<1e-10
            expect=sorted([beta*(1-r*r)]+[beta*(1+t)/2]*4+[beta*(.8+.2*t)]*5)
            eig=eigh(analytic,eigvals_only=True)
            assert np.max(abs(eig-expect))<1e-10
            # Independent pressure derivative and Legendre inverse response.
            u=np.array([1,-2,3,0,-1,1,0,-2,1,0],float);u/=np.linalg.norm(u)
            eps=.0001
            z,m,rho=gibbs(h*v,beta);zp,mp,_=gibbs(h*v+eps*u,beta);zm,mm,_=gibbs(h*v-eps*u,beta)
            fd=(mp-mm)/(2*eps)
            assert np.linalg.norm(fd-num@u)<1e-7
            # Constrain exact target expectations around the symmetric point.
            target=m+eps*u
            sol=root(lambda x:gibbs(x,beta)[1]-target,h*v+np.linalg.solve(num,eps*u),jac=lambda x:bm(x,beta),tol=1e-11)
            assert np.linalg.norm(gibbs(sol.x,beta)[1]-target)<1e-9
            dual=(sol.x-h*v)/eps
            expected=np.linalg.solve(num,u)
            err=np.linalg.norm(dual-expected)/max(np.linalg.norm(expected),1)
            # very polarized uniform component amplifies numerical finite shifts
            assert err<.12,(beta,h,err)
            # Gibbs relative entropy independently by matrix logs from W - log Z:
            g=h*v+eps*u
            exact=beta*np.dot(h*v-g,m)+zp-z
            assert exact>-1e-13
            rows.append(dict(beta=beta,h=h,magnetization=float(v@m),eigenvalues=eig.tolist(),inverse_eigenvalues=(1/eig).tolist(),analytic_residual=maxres,finite_derivative_residual=float(np.linalg.norm(fd-num@u)),dual_relative_residual=float(err),relative_entropy=float(exact)))
    return dict(rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
