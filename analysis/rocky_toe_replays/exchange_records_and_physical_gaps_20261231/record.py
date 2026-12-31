"""Coherent records of scalar geometry: exact spectral energy/error tradeoff."""
import json,itertools as it,math
import numpy as np, sympy as sp
from scipy.linalg import eigh
from collections import Counter,defaultdict
G=np.array([[1.,-.5,0],[-.5,1.,0],[0,0,1.]])
Dxy={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def w0(i,j):return np.array([*Dxy[(j-i)%7],(j//7-i//7+1)%3-1],float)
def seed():
 fs={tuple(sorted((i,(i+1)%7,(i+j)%7)))for i in range(7)for j in (3,5)}
 cells=[]
 for l in range(3):
  for f in sorted(fs):
   lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
   for j in range(3):
    ids=tuple(sorted(lo[:j+1]+hi[j:]));p=np.array([w0(ids[0],k)for k in ids])
    cells.append((ids,p))
 assert len(cells)==126
 return cells,21
def local(p,metric=G):
 A=np.c_[np.ones(4),p];grad=np.linalg.inv(A)[1:,:]
 V=abs(np.linalg.det(A))*np.sqrt(np.linalg.det(metric))/6
 K=V*grad.T@np.linalg.inv(metric)@grad;M=V*(np.eye(4)+np.ones((4,4)))/20
 return K,M,V
def compose(cells,n,metric=G):
 K=np.zeros((n,n));M=K.copy();V=0.
 for ids,p in cells:
  k,m,v=local(p,metric)
  K[np.ix_(ids,ids)]+=k;M[np.ix_(ids,ids)]+=m;V+=v
 return K,M,V
def refine(cells,n,P):
 new=[];P0=[x for x in P]
 for ids,p in cells:
  x=n;n+=1;mid=p.mean(axis=0);P0.append(P[list(ids)].mean(axis=0))
  for j in range(4):
   k=[i for i in range(4)if i!=j]
   new.append((tuple(ids[i]for i in k)+(x,),np.vstack([p[k],mid])))
 return new,n,np.array(P0)

def sincint(w,T):
    return T*np.exp(0.5j*w*T)*np.sinc(w*T/(2*np.pi))
def pulse(w,T):
    a=2*np.pi/T
    return (a*a/4)*(sincint(w+a,T)+sincint(w-a,T))
def diagnostics():
    cells,n=seed(); P=np.eye(n); K0,M0,V=compose(cells,n); d=n
    rows=[]
    for level in (1,2):
        cells,n,P=refine(cells,n,P); K,M,Vn=compose(cells,n)
        KI=K[d:,d:]; MI=M[d:,d:]; B=P.T@M[:,d:]
        lam,U=eigh(KI,MI); w=np.sqrt(lam); C=B@U
        gram=C@C.T
        assert np.linalg.eigvalsh(M0-gram)[0]>-1e-10
        for name,a in [('uniform',np.ones(d)),('wave',np.cos(2*np.pi*np.arange(d)% (14*np.pi)/7)),('localized',np.eye(d)[0])]:
            mass=float(a@M0@a); c=a@C
            for T in (.15,.4,1.,2.,4.,8.):
                z=c*pulse(w,T); E=float(np.sum(abs(z)**2)/2)
                N=float(np.sum(abs(z)**2/(2*w)))
                exposure=4*np.pi/T
                bound=mass*exposure**2/(2*np.pi)
                assert N<=E/w.min()+1e-9 and N<=bound+1e-9
                # Same energies and same endpoint fields under + and - drives.
                F=float(np.exp(-4*N)); Pe=float(F/(2*(1+np.sqrt(-np.expm1(-4*N)))))
                assert abs(Pe*(1-Pe)-F/4)<1e-12
                # Minimal energy at a one percent Helstrom error, for antipodal records.
                threshold=-w.min()/4*np.log(4*.01*.99)
                rows.append(dict(level=level,n=n,mode=name,T=T,energy=E,mean_quanta=N,
                  antipodal_fidelity=F,helstrom_error=Pe,N_uniform_bound=bound,
                  energy_for_one_percent_minimum=threshold,frequency_min=float(w.min())))
    return rows
def exact_echo():
    # Frequency-selective erasure without undoing every microscopic event:
    # convolve a base compact pulse with box filters of period 2pi/omega.
    cells,n=seed();P=np.eye(n);d=n
    rows=[]
    for level in (1,2):
        cells,n,P=refine(cells,n,P); K,M,V=compose(cells,n)
        lam,U=eigh(K[d:,d:],M[d:,d:]); w=np.sqrt(lam)
        c=np.ones(d)@(P.T@M[:,d:]@U)
        visible=np.abs(c)>1e-10
        modes=[]
        for x in w[visible]:
            if not modes or abs(x-modes[-1])>1e-8: modes.append(float(x))
        periods=2*np.pi/np.array(modes); T=1.
        factors=np.sinc(w[:,None]*periods[None,:]/(2*np.pi))
        qhat=pulse(w,T)*np.prod(factors,axis=1)
        alpha=c*qhat/np.sqrt(2*w)
        E=np.sum(w*abs(alpha)**2)
        # Repeat with a 1% error in the box lengths.
        bad=np.prod(np.sinc(w[:,None]*periods[None,:]*1.01/(2*np.pi)),axis=1)
        Ebad=np.sum(abs(c*pulse(w,T)*bad)**2/2)
        Enone=np.sum(abs(c*pulse(w,T))**2/2)
        assert E<1e-18 and Enone>0
        rows.append(dict(level=level,visible_distinct_frequencies=len(modes),visible_modes=int(visible.sum()),filter_duration=float(T+periods.sum()),energy_unfiltered=float(Enone),energy_echo=float(E),energy_1pct_scale_error=float(Ebad),frequencies=modes))
    return rows
def thermal():
    # Independent finite-Fock checks: displaced equal-temperature Gaussian states.
    from scipy.linalg import expm,svdvals
    rows=[]
    for alpha in (.2+.1j,.5-.3j):
        for beta in (.25,.5,1.,2.,8.):
            dim=120; W=np.diag(np.sqrt(np.arange(1,dim)),1)
            plus=expm(alpha*W.T-alpha.conjugate()*W); minus=plus.conj().T
            rho=np.exp(-beta*np.arange(dim));rho/=rho.sum()
            # Root fidelity = trace norm sqrt(rho) D(2alpha) sqrt(rho)
            rel=minus.conj().T@plus; sq=np.sqrt(rho)
            F=float(svdvals(sq[:,None]*rel*sq[None,:]).sum()**2)
            vis=abs(np.sum(rho*np.diag(rel)))
            f0=np.exp(-4*abs(alpha)**2*np.tanh(beta/2))
            v0=np.exp(-2*abs(alpha)**2/np.tanh(beta/2))
            assert max(abs(F-f0),abs(vis-v0))<1e-9
            rows.append(dict(alpha=[alpha.real,alpha.imag],beta=beta,fidelity=F,coherence_visibility=float(vis),fidelity_residual=float(abs(F-f0)),visibility_residual=float(abs(vis-v0))))
    return rows
def independent():
    from scipy.integrate import solve_ivp,quad
    from scipy.linalg import expm
    # Single actual tetra bubble, independently integrate canonical oscillator.
    (ids,p)=seed()[0][0]; K,M,V=local(p)
    b=np.array([.1,.2,.3,.4]); g=np.linalg.inv(np.c_[np.ones(4),p])[1:]
    k=V*sum(g[:,i]@np.linalg.inv(G)@g[:,i]/b[i] for i in range(4))
    mb=V/10; w=np.sqrt(k/mb); c=float(V*(1+b)@np.array([1.,-2.,.5,.3])/(20*np.sqrt(mb)))
    cases=[]
    for T in (.2,.5,1.2,3.):
        a=2*np.pi/T
        def rhs(t,y):return [y[1],-w*w*y[0]-c*a*a/2*np.cos(a*t)]
        y=solve_ivp(rhs,[0,T],[0,0],rtol=1e-11,atol=1e-13).y[:,-1]
        E=(w*w*y[0]**2+y[1]**2)/2
        pred=abs(c*pulse(w,T))**2/2
        z=quad(lambda t:np.cos(w*t)*a*a/2*np.cos(a*t),0,T,epsabs=1e-12)[0]+1j*quad(lambda t:np.sin(w*t)*a*a/2*np.cos(a*t),0,T,epsabs=1e-12)[0]
        assert abs(z-pulse(w,T))<1e-10 and abs(E-pred)<1e-10
        # Compare coherent-state overlap and energy in truncated Fock space.
        alpha=-1j*c*pulse(w,T)*np.exp(-1j*w*T)/np.sqrt(2*w)
        dim=40; A=np.diag(np.sqrt(np.arange(1,dim)),1); vac=np.eye(dim)[:,0]
        plus=expm(alpha*A.T-alpha.conjugate()*A)@vac
        minus=expm(-alpha*A.T+alpha.conjugate()*A)@vac
        f=abs(np.vdot(plus,minus))**2; ref=np.exp(-4*abs(alpha)**2)
        assert abs(f-ref)<1e-10
        cases.append(dict(T=T,omega=w,energy_residual=abs(E-pred),fourier_residual=abs(z-pulse(w,T)),fock_overlap_residual=abs(f-ref)))
    return cases
if __name__=='__main__':
    print(json.dumps(dict(records=diagnostics(),independent=independent(),thermal=thermal(),exact_echo=exact_echo()),indent=2))
