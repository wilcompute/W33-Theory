"""Joint reciprocal charge/loop generating function of serial exchange histories."""
import math,itertools,json
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.special import gammaln,logsumexp
from serial_dual import incidence,frame,nodes,quadrature

HERE=Path(__file__).resolve().parent

def fourier_joint(n,edges,z,l,a,j,order=36):
    B,U=frame(n,edges,z); L=(B*z)@B.T
    w=np.sqrt(z)
    v=-w*(B.T@np.linalg.solve(L,j))
    b=U.T@(w*a)
    dp=U@b
    phase=float(j@np.linalg.solve(L,B@(z*a)))
    X,logw=nodes(U.shape[1],order)
    Y=X@U.T
    logs=logw+(X*X).sum(1)-l*np.log1p((Y+v)**2/l).sum(1)
    raw=np.sum(np.exp(logs-1j*(X@b))) * np.exp(1j*phase)
    R=quadrature(n,edges,z,l,order)[0]
    p=np.sum(U*U,axis=1)
    limit= -float(b@b)/4-float(j@np.linalg.solve(L,j))+1j*phase
    c=v-1j*dp/2
    first=.5*np.sum(c**4+3*p*c*c)
    return raw/R,limit,first

def log_g(l,J,y):
    # Exact l-fold Laplace convolution from polynomial coefficients.
    x=J*math.sqrt(l)*abs(y); j=np.arange(l,dtype=float); k=l-1-j
    a=gammaln(l+j)-gammaln(j+1)-gammaln(l-j)-gammaln(l)-j*math.log(2)
    out=np.empty(len(x))
    for j0 in range(0,len(x),1000):
        xx=x[j0:j0+1000]
        logs=np.log(np.maximum(xx,np.finfo(float).tiny))
        v=logs[:,None]*k[None,:]+a[None,:]
        if np.any(xx==0): v[xx==0,:-1]=-np.inf
        out[j0:j0+len(xx)]=math.log(J*math.sqrt(l))-l*math.log(2)-xx+logsumexp(v,axis=1)
    return out

def primal_joint(n,edges,z,l,a,j,order=30):
    B,U=frame(n,edges,z); L=(B*z)@B.T
    X,logw=nodes(n-1,order)
    mean=np.linalg.solve(L,B@(z*a))
    C=np.linalg.cholesky(2*np.linalg.inv(L))
    Y=math.sqrt(2)*X@C.T+mean
    da=Y@B-a
    lg=logw.copy()
    for e,zz in enumerate(z):
        lg+=log_g(l,math.sqrt(zz),da[:,e])-(math.log(math.sqrt(zz))-.5*math.log(4*math.pi)-zz*da[:,e]**2/4)
    P=U@U.T
    loop=-float((np.sqrt(z)*a)@P@(np.sqrt(z)*a))/4
    num=np.exp(loop)*np.sum(np.exp(lg+1j*(Y@j)))
    den=quadrature(n,edges,z,l,44)[0]
    return num/den

def exact_coeff(n,e,z0,a0,j0):
    B=sp.Matrix(incidence(n,e).tolist()); z=list(map(sp.Rational,z0))
    W=sp.diag(*z); L=B*W*B.T
    a=sp.Matrix(list(map(sp.Rational,a0))); j=sp.Matrix(list(map(sp.Rational,j0)))
    v0=-B.T*L.inv()*j
    d0=a-B.T*L.inv()*B*W*a
    V=sp.diag(*[sp.sqrt(x) for x in z]); v=V*v0; d=V*d0
    P=sp.eye(len(e))-V*B.T*L.inv()*B*V
    assert (v.T*d)[0]==0
    first=sp.simplify(sum((v[i]-sp.I*d[i]/2)**4+3*P[i,i]*(v[i]-sp.I*d[i]/2)**2 for i in range(len(e)))/2)
    K=V*P*V
    assert B*K==sp.zeros(n-1,len(e))
    assert W==K+W*B.T*L.inv()*B*W
    phase=(j.T*L.inv()*B*W*a)[0]
    lim_re=-(a.T*K*a)[0]/4-(j.T*L.inv()*j)[0]
    return dict(first_real=str(sp.re(first)),first_imag=str(sp.im(first)),limit_real=str(lim_re),limit_phase=str(phase),joint_mixed_non_gaussian=sp.im(first)!=0)

def complexpair(z): return [float(z.real),float(z.imag)]

def main():
    K4=list(itertools.combinations(range(4),2))
    K3=list(itertools.combinations(range(3),2))
    controls=[
        ('equal K4',4,K4,[1]*6,['1/3','-1/4','1/6','2/5','-1/7','1/8'],['1/4','-1/3','1/7']),
        ('weighted K4',4,K4,[1,2,3,4,5,6],['1/5','-1/4','1/6','2/5','-1/7','1/8'],['1/4','-1/3','1/7']),
        ('weighted triangle',3,K3,[1,3,5],['1/3','1/5','-1/2'],['1/4','-1/7']),
    ]
    exact={}; rows=[]; comparisons=[]
    for name,n,e,z0,a0,j0 in controls:
        cert=exact_coeff(n,e,z0,a0,j0); exact[name]=cert
        assert cert['joint_mixed_non_gaussian']
        z=np.array(z0,float); a=np.array(list(map(float,map(sp.Rational,a0)))); j=np.array(list(map(float,map(sp.Rational,j0))))
        eta=np.arange(n-1)/13-.1; B=incidence(n,e)
        for l in (16,32,64,128,256):
            val,lim,first=fourier_joint(n,e,z,l,a,j,44)
            val2,_,_=fourier_joint(n,e,z,l,a,j,36)
            gauged,_,_=fourier_joint(n,e,z,l,a+B.T@eta,j,44)
            rev,_,_=fourier_joint(n,e,z,l,a,-j,44)
            assert abs(val-val2)<1e-6
            assert abs(gauged-val*np.exp(1j*j@eta))<2e-13
            assert abs(rev-val.conjugate())<2e-13
            assert abs(first.real-float(sp.Rational(cert['first_real'])))<1e-12
            assert abs(first.imag-float(sp.Rational(cert['first_imag'])))<1e-12
            err=l*(np.log(val)-lim)-first
            if l>=128: assert abs(err)<.025
            rows.append(dict(graph=name,ell=l,amplitude=complexpair(val),limit_log=complexpair(lim),first_prediction=complexpair(first),first_scaled=complexpair(l*(np.log(val)-lim)),error=abs(err),ward_residual=abs(gauged-val*np.exp(1j*j@eta)),reversal_residual=abs(rev-val.conjugate())))
            if l in (16,64):
                primal=primal_joint(n,e,z,l,a,j,30)
                assert abs(primal-val)<1e-6
                comparisons.append(dict(graph=name,ell=l,primal=complexpair(primal),dual=complexpair(val),residual=abs(primal-val)))
    # On a genuine cubic periodic lattice the projected link source has no k² magnetic dispersion.
    # D_2 is Fourier curl (all three plaquette directions): D_2^* D_2 = q P_T.
    lattice=[]
    for L in (4,8,16,32,64,128):
        for ks in ((1,0,0),(1,1,0),(1,2,3)):
            d=np.exp(2j*np.pi*np.array(ks)/L)-1
            q=float(np.vdot(d,d).real)
            assert q>0
            P=np.eye(3)-np.outer(d,d.conj())/q
            D2=np.array([[-d[1],d[0],0],[-d[2],0,d[0]],[0,-d[2],d[1]]])
            assert np.linalg.norm(D2.conj().T@D2-q*P)<1e-12
            # Coexact identification a=D2^dagger beta is a local derivative of a dual link field.
            D3=np.array([[d[2],-d[1],d[0]]])
            assert np.linalg.norm(D3@D2)<1e-12 and np.linalg.norm(P@D2.conj().T-D2.conj().T)<1e-12
            betaH=D2@P@D2.conj().T/4
            assert np.linalg.norm(betaH-D2@D2.conj().T/4)<1e-12
            assert np.linalg.norm(betaH@D3.conj().T)<1e-12
            eb=np.linalg.eigvalsh(betaH); assert abs(eb[-1]-q/4)<1e-12
            # Energy matrices use -log Z = a^* P a /4 and conventional unit plaquette cost ||D2 a||²/4.
            eg=np.linalg.eigvalsh(P/4); em=np.linalg.eigvalsh(D2.conj().T@D2/4)
            assert abs(eg[-1]-.25)<1e-12 and abs(em[-1]-q/4)<1e-12
            lattice.append(dict(L=L,momentum=ks,q=q,history_transverse_cost=float(eg[-1]),local_plaquette_cost=float(em[-1]),ratio=float(eg[-1]/em[-1]),coexact_dual_cost=float(eb[-1])))
    # And an exact growing ring bound: fixed total holonomy phi has cost phi²/(4N).
    ring=[]
    for N in (3,4,7,12,21,64):
        e=[(i,(i+1)%N) for i in range(N)]; z=np.ones(N); B,U=frame(N,e,z)
        a=np.zeros(N); a[0]=1
        cost=float(np.linalg.norm(U.T@a)**2)/4
        assert abs(cost-1/(4*N))<1e-12
        ring.append(dict(N=N,unit_holonomy_cost=cost))
    # Weighted finite cell: edge offset a=W^-1 D_2^T beta, BW a=0 exactly.
    B=incidence(4,K4); z=np.arange(1,7,dtype=float); _,U=frame(4,K4,z)
    face=list(itertools.combinations(range(4),3)); D2=np.zeros((4,6))
    for f,(i,j,k) in enumerate(face):
        D2[f,K4.index((i,j))]=1;D2[f,K4.index((j,k))]=1;D2[f,K4.index((i,k))]=-1
    assert np.linalg.norm(D2@B.T)==0
    Q=(D2/z)@D2.T/2
    R=U.T@((D2/np.sqrt(z)).T)
    assert np.linalg.norm(R.T@R/2-Q)<1e-12
    weighted_dual=[]
    for l in (16,64,256):
        _,cov,_=quadrature(4,K4,z,l,44,derivs=True)
        H=R.T@cov@R/2
        e1=np.linalg.eigvalsh(H-Q);e2=np.linalg.eigvalsh(l/(l-1.5)*Q-H)
        assert min(e1.min(),e2.min())>-1e-10
        weighted_dual.append(dict(ell=l,Hessian=H.tolist(),minimum_lower_eigenvalue=float(e1.min()),maximum_gap_lower=float(e1.max()),minimum_upper_eigenvalue=float(e2.min())))
    result=dict(weighted_coexact=weighted_dual,exact=exact,joint=rows,primal_dual=comparisons,lattice=lattice,ring=ring)
    (HERE/'joint_sources.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS joint charge and loop source, exact Ward and finite-depth phase;',len(rows),'configurations;',exact,'largest primal/dual discrepancy',max(r['residual'] for r in comparisons))
if __name__=='__main__': main()
