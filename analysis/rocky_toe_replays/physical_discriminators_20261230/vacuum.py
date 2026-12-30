#!/usr/bin/env python3
"""Paired sea/oscillator mixed strain-lapse identity and frame Ward test."""
import json, itertools
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import expm_multiply

rng=np.random.default_rng(123011)
def imag(a,b): return np.outer(a,b)
def operators(w,d=3):
    n=len(w); X=[]; P=[]
    for j in range(n):
        a=diags(np.sqrt(np.arange(1,d)),1,shape=(d,d),format='csr')
        o=csr_matrix([[1.]])
        for k in range(n):o=kron(o,a if k==j else eye(d),format='csr')
        X.append((o+o.T)/np.sqrt(2*w[j]));P.append(-1j*np.sqrt(w[j]/2)*(o-o.T))
    return X,P
def quadratic(M,A,B):
    z=csr_matrix(A[0].shape,dtype=complex)
    for i,j in itertools.product(range(len(A)),repeat=2):
        if M[i,j]:z=z+M[i,j]*(A[i]@B[j])
    return z
residual=[];mixed=[];static=[];minstrain=[];signfree=[];checks=0
for n in range(2,6):
    for trial in range(8):
        w=rng.uniform(.4,3.,size=n); s=rng.choice([-1,1],n);s[0]=-1;s[-1]=1
        lam=w*s; H=np.diag(lam)
        sym=lambda: (lambda a:(a+a.T)/2)(rng.normal(size=(n,n)))
        F,G=sym(),sym(); X,P=operators(w)
        va=np.zeros(3**n);va[0]=1
        vn=.5*quadratic(F,P,P)+.5*quadratic(H@F@H,X,X)
        vg=.5*quadratic(H@G+G@H,X,X)
        bn=np.asarray(vn@va);bs=np.asarray(vg@va)
        fn=.5*(H@F+F@H);fs=G
        idxs=np.array(list(itertools.product(range(3),repeat=n))); energies=idxs@w
        fns=[];fss=[];es=[]
        for i in np.flatnonzero(lam<0):
            for j in np.flatnonzero(lam>0):
                fns.append(fn[j,i]);fss.append(fs[j,i]);es.append(w[i]+w[j])
        fns=np.array(fns);fss=np.array(fss);es=np.array(es)
        for nu in [.1,.7,2.,6.]:
            wt=lambda D:2*nu**2/(D*(D**2+nu**2))
            b=energies>1e-10
            S=np.stack((bn[b],bs[b]),axis=1);ff=np.stack((fns,fss),axis=1)
            actual=S.conj().T@(wt(energies[b])[:,None]*S)+ff.T@(wt(es)[:,None]*ff)
            d=w[:,None]+w[None,:]
            ref_n=nu**2/2*sum((w[i]+w[j])*F[i,j]**2/((w[i]+w[j])**2+nu**2) for i in np.flatnonzero(lam<0) for j in np.flatnonzero(lam>0))
            ref_g=nu**2/4*np.sum(d*G**2/(w[:,None]*w[None,:]*(d*d+nu**2)))
            ref=np.diag([ref_n,ref_g])
            residual.append(float(np.max(np.abs(actual-ref))))
            mixed.append(float(abs(actual[0,1])));minstrain.append(float(actual[1,1].real));checks+=1
            # Repeat positive definite H (no sea transitions): same strain kernel.
            hp=np.diag(w)
            vp=.5*quadratic(hp@G+G@hp,X,X)
            bp=np.asarray(vp@va)
            signfree.append(float(abs(np.vdot(bp[b],wt(energies[b])*bp[b])-ref_g)))
        # Arbitrary simultaneous frozen shift of H and N, with matched determinant spectra.
        N=expm(.1*F);Hs=H+.03*G
        Rt=expm(.05*F);sn=Rt@Hs@Rt
        neg=np.linalg.eigvalsh(sn); E_f=np.sum(np.minimum(neg,0))
        normal=Rt@Hs@N@Hs@Rt
        omega=np.sqrt(np.maximum(0,np.linalg.eigvalsh(normal)))
        E_b=.5*np.sum(omega)
        static.append(float(abs(E_f+E_b-.5*np.trace(N@Hs))))
assert max(residual)<1e-10 and max(signfree)<1e-10 and max(static)<1e-10
# Time-dependent pure basis rotation. The truncated base Fock operators represent
# the exact low-excitation sector; compare cutoff d=6,8,10 for convergence.
T=3.;theta0=.3
A=np.array([[0.,-1.],[1.,0.]])
H=np.diag([-1.,1.7]);w=abs(np.diag(H))
th=lambda t:theta0*np.sin(np.pi*t/T)**2
dth=lambda t:theta0*np.pi/T*np.sin(2*np.pi*t/T)
O=lambda t:np.array([[np.cos(th(t)),-np.sin(th(t))],[np.sin(th(t)),np.cos(th(t))]])
f=[]
for shift in [False,True]:
  def rhs(t,y):
    R=O(t);mat=R@H@R.T
    if shift:mat=mat+1j*dth(t)*A
    return -1j*mat@y
  y=solve_ivp(rhs,[0,T], np.array([1.+0j,0.]),rtol=1e-11,atol=1e-12).y[:,-1]
  f.append(float(1-abs(y[0])**2))
b=[]
for d in [6,8,10]:
    X,P=operators(w,d);v=np.zeros(d*d,complex);v[0]=1
    kin=.5*quadratic(np.eye(2),P,P);shift_op=quadratic(A,P,X)
    # p^T A x = sum_{ij} A_ij p_i x_j; A antisymmetric.
    exc=[]
    for shift in [False,True]:
      def rhsb(t,y):
        R=O(t);K=R@(H@H)@R.T
        mat=kin+.5*quadratic(K,X,X)
        if shift: mat=mat+dth(t)*shift_op
        return -1j*mat@y
      y=solve_ivp(rhsb,[0,T],v,rtol=2e-9,atol=1e-10).y[:,-1]
      exc.append(float(np.linalg.norm(y[1:])**2))
    b.append(dict(cutoff=d,without_shift=exc[0],with_shift=exc[1]))
assert f[0]>.001 and abs(f[1])<1e-8
assert b[-1]['without_shift']>1e-4 and b[-1]['with_shift']<1e-8

# Nilpotent local supercharge explicit Fock/fermion matrix check, interior rows/columns
def supercharge_checks():
    errs=[];nil=[]
    for n in [2,3]:
      d=5
      X,P=operators(np.ones(n),d); bdim=d**n; fdim=2**n
      C=[]
      for i in range(n):
        C_i=np.zeros((fdim,fdim),complex)
        for j in range(fdim):
          if (j>>i)&1:
            C_i[j^(1<<i),j]=(-1)**((j&((1<<i)-1)).bit_count())
        C.append(csr_matrix(C_i))
      for _ in range(4):
        mat=rng.normal(size=(n,n));Hs=(mat+mat.T)/2
        N=np.diag(rng.uniform(.5,1.5,n));sqrtN=np.sqrt(N)
        Ds=[P[i]-1j*sum(Hs[i,j]*X[j] for j in range(n)) for i in range(n)]
        Q=csr_matrix((fdim*bdim,fdim*bdim),dtype=complex)
        for i in range(n):
           Q+=kron(C[i].getH(), sqrtN[i,i]*Ds[i],format='csr')
        B=.5*quadratic(N,P,P)+.5*quadratic(Hs@N@Hs,X,X)
        HF=quadratic(sqrtN@Hs@sqrtN,[ci.getH() for ci in C],C)
        target=kron(eye(fdim),B)+kron(HF,eye(bdim))-.5*np.trace(N@Hs)*eye(fdim*bdim)
        D=.5*(Q@Q.getH()+Q.getH()@Q)-target
        bidx=[i for i,x in enumerate(itertools.product(range(d),repeat=n)) if max(x)<=d-3]
        idx=np.concatenate([np.array(bidx)+k*bdim for k in range(fdim)])
        maxnorm=lambda a: float(np.max(abs(a.data))) if a.nnz else 0.
        errs.append(maxnorm(D[:,idx]))
        nil.append(maxnorm((Q@Q)[:,idx]))
    assert max(errs)<1e-10 and max(nil)<1e-10
    return dict(cases=len(errs),max_anticommutator=max(errs),max_nilpotence=max(nil),scope='exclude top two truncated levels of each oscillator to retain exact CCR on tested input columns')


# Ten finite observer contractions: recover symmetric real-time tensor and
# expose speed-dependent contamination invisible to the calibration shell.
def observer_tests():
    def probes(S,v):
        g=1/np.sqrt(1-v*v)
        e=np.eye(4);D=[e[0]]
        for i in range(1,4):D.extend([g*(e[0]+v*e[i]),g*(e[0]-v*e[i])])
        for i,j in itertools.combinations(range(1,4),2):D.append(g*(e[0]+v*(e[i]+e[j])/np.sqrt(2)))
        return np.array([u@S@u for u in D])
    def recover(p,v):
        S=np.zeros((4,4));S[0,0]=p[0]
        for i in range(1,4):
            a,b=p[2*i-1:2*i+1]
            S[0,i]=S[i,0]=(1-v*v)*(a-b)/(4*v)
            S[i,i]=((1-v*v)*(a+b)/2-p[0])/v**2
        for k,(i,j) in enumerate(itertools.combinations(range(1,4),2)):
            S[i,j]=S[j,i]=((1-v*v)*p[7+k]-p[0]-np.sqrt(2)*v*(S[0,i]+S[0,j])-.5*v*v*(S[i,i]+S[j,j]))/v**2
        return S
    maxerr=0;maxnoise=0; eps=1e-3
    for v in [.2,.4,.7,.9]:
      for j in range(24):
        M=rng.normal(size=(4,4));S=(M+M.T)/2
        maxerr=max(maxerr,np.max(abs(recover(probes(S,v),v)-S)))
        C=.3; noise=rng.uniform(-eps,eps,10);A=recover(C+noise,v); B=np.diag([C,-C,-C,-C])
        E=abs(A-B)
        bound=np.zeros((4,4));bound[0,0]=eps
        bound[1:,0]=bound[0,1:]=(1-v*v)*eps/(2*v)
        bound[1:,1:]=(2+np.sqrt(2))*(1-v*v)*eps/v**2
        for i in range(1,4):bound[i,i]=(2-v*v)*eps/v**2
        maxnoise=max(maxnoise,np.max(E/bound))
    v0=.4;v1=.7;S=np.diag([2.,-2.,-2.,-2.]);alpha=.9
    hidden=lambda v:np.r_[0,np.full(9,alpha*v*v*(v*v-v0*v0))]
    fitted=recover(probes(S,v0)+hidden(v0),v0)
    miss=probes(S,v1)+hidden(v1)-probes(fitted,v1)
    assert maxerr<1e-10 and maxnoise<=1+1e-12 and np.max(abs(miss))>.1
    return dict(tensors=96,max_reconstruction=maxerr,max_fraction_of_noise_bound=maxnoise,calibration_speed=v0,verification_speed=v1,hidden_quartic_max_second_shell_residual=float(np.max(abs(miss))))

print(json.dumps(dict(observer=observer_tests(),supercharge=supercharge_checks(),random_cases=32,frequency_checks=checks,max_direct_Fock_sum_residual=max(residual),max_mixed_kernel=max(mixed),max_sign_free_strain_residual=max(signfree),max_frozen_cancellation_residual=max(static),minimum_sampled_strain_kernel=min(minstrain),rotation=dict(T=T,theta_peak=theta0,fermion_no_shift=f[0],fermion_with_shift=f[1],boson_cutoff=b)),indent=2))
