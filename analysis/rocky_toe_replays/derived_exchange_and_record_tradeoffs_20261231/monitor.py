"""Gauge-invariant position records: ballistic/diffusive and recovery tradeoffs."""
import numpy as np,json
from scipy.sparse import diags,eye,kron,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
def formula(t,J,g):
    if g==0:return 2*J*J*t*t
    return 4*J*J/g*(t+np.expm1(-g*t)/g)
def evol(N,J,rate,c1,sigma,times):
    # actual single mobile positive charge, static compensating negative at center:
    # on open chain Gauss fixes integer E as cumulative charge. Basis indexed by x.
    x=np.arange(N)-N//2; mass=np.abs(x)*sigma
    hop=diags([-J*np.ones(N-1),-J*np.ones(N-1)],[-1,1],format='csr')
    H=hop+diags(mass)
    # site-record overlap c(r)=c(1)^(r²), positive-definite Gaussian kernel
    rr=(x[:,None]-x[None,:])**2
    c=np.where(rr==0,1.,np.power(c1,rr));g=rate*(1-c)
    assert min(eigh(c,eigvals_only=True))>-1e-9
    I=eye(N,format='csr',dtype=complex)
    A=-1j*(kron(I,H,format='csr')-kron(H.T,I,format='csr'))-diags(g.ravel(order='F'))
    a=np.zeros((N,N),complex);a[N//2,N//2]=1
    arr=expm_multiply(A,a.ravel(order='F'),start=0,stop=times[-1],num=len(times),endpoint=True)
    out=[]
    # exact Gauss basis and change of E on each nearest neighbor hop.
    flux=[]
    for xi in range(N):
        q=np.zeros(N,int);q[xi]+=1;q[N//2]-=1;E=np.cumsum(q)[:-1]
        assert np.array_equal(np.diff(np.r_[0,E,0]),q)
        assert np.dot(E,E)==abs(x[xi]);flux.append(E)
    for i in range(N-1):
        d=flux[i+1]-flux[i];assert d[i]==-1 and np.count_nonzero(d)==1
    H0=H.toarray();Hhop=hop.toarray()
    for t,z in zip(times,arr):
        rho=z.reshape((N,N),order='F');p=rho.diagonal().real
        assert abs(p.sum()-1)<1e-10 and np.min(p)>-1e-10
        h=float(np.trace(H0@rho).real);ht=float(np.trace(Hhop@rho).real)
        dr=(A@z).reshape((N,N),order='F')
        power=float(np.trace(H0@dr).real);pred=-rate*(1-c1)*ht
        assert abs(power-pred)<1e-9
        msd=float(np.dot(x*x,p));ref=formula(t,J,rate*(1-c1)) if sigma==0 else None
        if ref is not None:assert abs(msd-ref)<1e-7
        out.append(dict(t=float(t),msd=msd,exact_infinite=ref,energy=h,power=power,expected_power=pred,purity=float(np.trace(rho@rho).real),edge_probability=float(p[0]+p[-1])))
    return dict(N=N,J=J,rate=rate,c1=c1,adjacent_record_helstrom=(1-np.sqrt(1-c1*c1))/2,sigma=sigma,gamma1=rate*(1-c1),asymptotic_diffusion=(2*J*J/(rate*(1-c1)))if rate*(1-c1)>0 else None,rows=out)
def marker():
    rows=[]
    # two possible positions: marker vectors with real overlap c.
    for c in (0.,.25,.5,.75,.95,1.):
        m0=np.array([np.sqrt((1+c)/2),np.sqrt((1-c)/2)])
        m1=np.array([np.sqrt((1+c)/2),-np.sqrt((1-c)/2)])
        M=np.column_stack((m0,m1));assert np.dot(m0,m1)>c-1e-12
        for angle in (0.,.15,np.pi/8,np.pi/4):
            R=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
            amp=R@M;p=amp**2
            B=np.sqrt(p[:,0]*p[:,1]).sum();D=.5*np.abs(p[:,0]-p[:,1]).sum()
            F=sum(np.trace(np.diag(np.abs(row)))**2 for row in amp)/4
            assert abs(F-(1+B)/2)<1e-12 and B*B+D*D<=1+1e-12
            rows.append(dict(overlap=c,basis_angle=float(angle),classical_TV=float(D),classical_Bhattacharyya=float(B),optimal_entanglement_fidelity=float(F),decision_error=float((1-D)/2)))
        # angle=0 is Fourier erasure (two equal probability distributions);
        # angle=π/4 is Helstrom discrimination.
        assert abs(rows[-4]['optimal_entanglement_fidelity']-1)<1e-12
        assert abs(rows[-1]['classical_TV']-np.sqrt(1-c*c))<1e-12
        assert abs(rows[-1]['optimal_entanglement_fidelity']-(1+c)/2)<1e-12
    # cyclic d-position marker: momentum record readout leaves correctable phase
    cyclic=[]
    for d in (3,7,9):
        for strength in (.25,1.,4.):
            a=np.arange(d);p=np.exp(-strength*np.minimum(a,d-a)**2);p/=p.sum()
            M=np.sqrt(p)[:,None]*np.exp(2j*np.pi*a[:,None]*a[None,:]/d)
            C=M.conj().T@M;assert np.max(abs(np.diag(C)-1))<1e-12
            # momentum basis phase correction, versus marker conjugate Fourier readout
            F_erase=sum(np.sum(abs(row))**2 for row in M)/d**2
            B=np.exp(-2j*np.pi*a[:,None]*a[None,:]/d)/np.sqrt(d)
            amp=B@M;F_pos=sum(np.sum(abs(row))**2 for row in amp)/d**2
            acc=np.sum(np.max(abs(amp)**2,axis=1))/d
            assert abs(F_erase-1)<1e-12
            cyclic.append(dict(d=d,strength=strength,record_erase_fidelity=float(F_erase),position_basis_corrected_fidelity=float(F_pos),position_guess_success=float(acc)))
    return dict(binary=rows,cyclic=cyclic)
def main():
    cases=[]
    for rate,c1 in [(0.,0.),(.25,0.),(1.,0.),(1.,.5),(1.,.9),(4.,.9)]:
        cases.append(evol(101,1.,rate,c1,0.,np.linspace(0,10,11)))
    for rate,c1 in [(0.,0.),(.25,0.),(1.,0.),(1.,.9)]:
        cases.append(evol(61,1.,rate,c1,1.5,np.linspace(0,8,9)))
    return dict(cases=cases,readout=marker())
if __name__=='__main__':print(json.dumps(main(),indent=2))
