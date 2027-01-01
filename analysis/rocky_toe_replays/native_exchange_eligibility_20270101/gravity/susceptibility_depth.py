"""Finite-depth covariance expansion to second order; exact cubic nonlocal witness."""
import math,itertools,json
from pathlib import Path
import sympy as sp
import numpy as np
from scipy.special import logsumexp
from numpy.polynomial.hermite import hermgauss
from coexact_clock import mesh,coexact_symbol

def coeff(P):
    p=np.diag(P);S=np.diag(p)
    B1=.75*P@S@P
    M= -7.5*np.diag(p*p)+4.5*np.diag((P*P)@p)+4.5*S@P@S+3*P**3
    B2=.25*P@M@P
    return B1,B2

def frame(n,edges,z):
    B=np.zeros((n,len(edges)),float)
    for j,(u,v) in enumerate(edges):B[u,j]=-1;B[v,j]=1
    return np.linalg.qr(B[:-1].T*np.sqrt(z)[:,None],mode='complete')[0][:,n-1:]

def quadrature(U,l,order=40):
    g=U.shape[1];x,w=hermgauss(order)
    X=np.array(list(itertools.product(x,repeat=g)),float)
    logs=np.array([sum(math.log(t)-.5*math.log(math.pi)for t in ws)for ws in itertools.product(w,repeat=g)])
    Y=X@U.T
    logs=logs+np.sum(X*X,axis=1)-l*np.log1p(Y*Y/l).sum(1)
    probs=np.exp(logs-logsumexp(logs))
    return Y.T@(probs[:,None]*Y)

def exact_controls():
    out=[]
    graphs=[('cycle7',7,[(i,(i+1)%7) for i in range(7)],[1]*7),
            ('weighted_triangle',3,[(0,1),(1,2),(2,0)],[1,3,5]),
            ('tet',4,list(itertools.combinations(range(4),2)),[1]*6),
            ('weighted_tet',4,list(itertools.combinations(range(4),2)),[1,2,3,4,5,6]),
            ('theta',8,[(0,1),(1,2),(2,7),(0,3),(3,4),(4,7),(0,5),(5,6),(6,7)],[1]*9)]
    for name,n,es,z in graphs:
        U=frame(n,es,z);P=U@U.T;B1,B2=coeff(P)
        p=np.diag(P)
        if max(p)-min(p)<1.e-12:
            E2=.375*p[0]**2*P+.75*P@(P**3)@P
            assert np.max(abs(B2-E2))<1.e-11
        rows=[]
        for l in (16,32,64,128,256,512):
            Q=quadrature(U,l);pred=P/2+B1/l+B2/l**2
            err=float(np.linalg.norm(Q-pred));first_error=float(np.linalg.norm(Q-(P/2+B1/l)))
            assert err<first_error and l**2*err<.2
            rows.append({'ell':l,'second_order_error':err,'first_order_error':first_error,'scaled_second_error_ell2':l*l*err,
                         'scaled_second_error_ell3':l**3*err})
        assert rows[-1]['second_order_error']<1.e-7
        out.append({'graph':name,'cycle_rank':U.shape[1],'B1_norm':float(np.linalg.norm(B1)),
                    'B2_norm':float(np.linalg.norm(B2)),'rows':rows})
    return out

def exact_cubic(L=3):
    B,D,_=mesh(L,3);V=B.shape[0];E=D.shape[1];F=D.shape[0]
    b=sp.Matrix(B[:-1].toarray().tolist());G=(b*b.T).inv()
    P=sp.eye(E)-b.T*G*b
    assert P*P==P and P.trace()==E-V+1
    p=sp.Rational(E-V+1,E);assert all(P[i,i]==p for i in range(E))
    Q=P.multiply_elementwise(P).multiply_elementwise(P)
    A=D@D.T
    # calculate correction every local entry exact via 4x4 row supports
    supports=[(D.indices[D.indptr[i]:D.indptr[i+1]],D.data[D.indptr[i]:D.indptr[i+1]]) for i in range(F)]
    C={};witness=[]
    for i in range(F):
        ai,vi=supports[i]
        for j in range(i,F):
            aj,vj=supports[j]
            s=sum(int(v)*int(w)*Q[int(a),int(b)]for a,v in zip(ai,vi)for b,w in zip(aj,vj))
            C[i,j]=C[j,i]=s
            if A[i,j]==0 and s:
                witness.append((i,j,s))
    assert witness and len({x for x in C.values()})>4
    largest=max(witness,key=lambda x:abs(x[2]))
    i,j,s=largest
    q=sp.Rational(3,4)*s
    # Decode pair positions and orientation; exact witness where leading kernel is zero.
    def decode(k):
        x=list(itertools.product(range(L),repeat=3))[k//3];o=list(itertools.combinations(range(3),2))[k%3]
        return {'site':list(x),'directions':list(o)}
    return {'L':L,'n':V,'faces':F,'edge_leverage':str(p),'nonlocal_nonzero_upper_entries':len(witness),
            'strongest_exact_witness':{'face_i':i,'face_j':j,'i':decode(i),'j':decode(j),'A_entry':int(A[i,j]),
                                      'D_cubeP_Dt':str(s),'second_coefficient':str(q),'float':float(q)}}

def fourier_blocks(L):
    # Fourier projection P(k). Inverse FFT -> translation-invariant P(e,e'). Cube in real space.
    R=np.zeros((L,L,L,3,3),complex);p= (2*L**3+1)/(3*L**3)
    for n in itertools.product(range(L),repeat=3):
        d,_=coexact_symbol([2*np.pi*x/L for x in n]);x=float(np.vdot(d,d).real)
        R[n]=np.eye(3)-np.outer(d,d.conj())/x if x>1.e-12 else np.eye(3)
    real=np.fft.ifftn(R,axes=(0,1,2)).real
    assert np.max(abs(np.diag(real[0,0,0])-p))<1.e-11
    C=np.fft.fftn(real**3,axes=(0,1,2))
    samples=[]
    # Generic k choices; ratio to A for active transverse modes.
    for k in [(1,0,0),(1,1,0),(1,2,0),(1,1,1),(1,2,3),(L//2,0,0)]:
        n=tuple(a%L for a in k);d,D=coexact_symbol([2*np.pi*x/L for x in n]);lam=float(np.vdot(d,d).real)
        Q=D@C[n]@D.conj().T
        assert np.linalg.norm(Q-Q.conj().T)<1.e-10
        ev=np.linalg.eigvalsh(.375*p*p*(D@D.conj().T)+.75*Q)
        ev=ev[-2:]/lam
        samples.append({'momentum':list(n),'lambda':lam,'ratio_second_order':ev.tolist(),'split':float(ev[-1]-ev[0])})
    assert max(max(x['ratio_second_order'])for x in samples)-min(min(x['ratio_second_order'])for x in samples)>1.e-4
    return {'L':L,'p':p,'ratios':samples}

if __name__=='__main__':
    results=exact_controls();cubic=exact_cubic(3);blocks=[fourier_blocks(L)for L in (4,8,16,32)]
    out={'quadrature':results,'exact_cubic':cubic,'cubic_symbol':blocks}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',sum(len(x['rows'])for x in results),'quadratures; exact cubic witness',cubic['strongest_exact_witness'])
