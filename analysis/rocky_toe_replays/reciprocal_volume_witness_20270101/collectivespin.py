"""Quantum exchange records: a collective squared-interval estimator, variance, and entanglement obstruction."""
import numpy as np
import json
from math import comb
from fractions import Fraction as F

P=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def pauli_site(N,i,a):
    out=np.array([[1.]])
    for k in range(N):out=np.kron(out,P[a if k==i else 0])
    return out
def Q_matrix(N):
    J=[sum(pauli_site(N,i,a) for i in range(N))/2 for a in (1,2,3)]
    J2=sum(x@x for x in J)
    Q=N*(N+2)*np.eye(2**N)-4*J2
    # independent singlet-projector identity
    Q2=np.zeros_like(Q)
    for i in range(N):
        for j in range(i+1,N):
            Q2+=2*(np.eye(2**N)-sum(pauli_site(N,i,a)@pauli_site(N,j,a) for a in (1,2,3)))
    assert np.max(abs(Q-Q2))<1e-12
    return Q,J2

def spinor(n):
    n=np.asarray(n)
    if n[2]<-1+1e-12:return np.array([0,1],complex)
    return np.array([np.sqrt((1+n[2])/2),(n[0]+1j*n[1])/np.sqrt(2*(1+n[2]))])

def moment(n):
    N=len(n);a=n@n.T
    p=(1-a)/4
    up=np.triu_indices(N,1);var=64*np.sum(p[up]*(1-p[up]))
    # covariances only if pair projectors overlap.
    for i in range(N):
        idx=np.array([j for j in range(N) if j!=i])
        z=a[np.ix_(idx,idx)]-np.outer(a[i,idx],a[i,idx])
        var+=8*np.sum(z[np.triu_indices(N-1,1)])
    return float(N*N-n.sum(0)@n.sum(0)),float(var)

def main():
    tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    rng=np.random.default_rng(20270101)
    eigchecks=0;casechecks=0;rows=[]
    for N in range(2,9):
        Q,J2=Q_matrix(N); v=np.linalg.eigvalsh(Q)
        vals=[];mult=[]
        for twoj in range(N%2,N+1,2):
            j=F(twoj,2);k=(N-twoj)//2
            m=comb(N,k)-(comb(N,k-1) if k else 0)
            f=int(N*(N+2)-4*j*(j+1))
            vals += [f]*((twoj+1)*m)
            mult.append([twoj,f,(twoj+1)*m])
        assert np.max(abs(v-np.sort(vals)))<1e-10
        eigchecks+=len(v);rows.append(dict(N=N,spins=mult))
        for k in range(9):
            ns=rng.normal(size=(N,3));ns/=np.linalg.norm(ns,axis=1)[:,None]
            phi=np.array([1.])
            for n in ns:phi=np.kron(phi,spinor(n))
            m,var=moment(ns);q=Q@phi;est=float(np.vdot(phi,q).real);var2=float(np.vdot(q,q).real-est**2)
            assert abs(est-m)<1e-9 and abs(var-var2)<1e-8
            casechecks+=1
    balanced=[]
    for r in (1,2,4,8,16,32,64):
        N=4*r;m,v=moment(np.tile(tetra,(r,1)))
        assert abs(m-N*N)<1e-8 and abs(v-8*N*N/3)<1e-7
        balanced.append(dict(N=N,mean=m,variance=v,relative_SD=np.sqrt(v)/m))
    Q,_=Q_matrix(4); sing=np.array([0,1,-1,0])/np.sqrt(2);vv=np.kron(sing,sing)
    ghz=np.zeros(16);ghz[0]=ghz[-1]=1/np.sqrt(2)
    rho_ghz=ghz.reshape(2,8)@ghz.reshape(2,8).conj().T
    rho_s=vv.reshape(2,8)@vv.reshape(2,8).conj().T
    assert np.max(abs(rho_ghz-rho_s))<1e-12
    gv=float(np.vdot(ghz,Q@ghz).real);sv=float(np.vdot(vv,Q@vv).real)
    assert abs(gv)<1e-12 and abs(sv-24)<1e-12
    cats=[dict(N=2*r,dimension=comb(2*r,r)//(r+1),max_Q=(2*r)*(2*r+2)) for r in range(1,21)]
    return dict(eigenvalues_checked=eigchecks,product_moment_checks=casechecks,rows=rows,balanced=balanced,correlated_examples=dict(GHZ_Q=gv,pair_singlet_Q=sv,same_one_site_marginal=True,naive_mean_interval_square=16),singlet_multiplicity=cats)
if __name__=='__main__':print(json.dumps(main(),indent=2))
