import json,math
from itertools import product,combinations
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr

DIR=[list(combinations(range(4),i)) for i in range(4)]
def cells(R,i):
    out=[]
    for I in DIR[i]:
        for x in product(*(range(R if a in I else R+1) for a in range(4))):
            out.append((x,I))
    return out
def inc(low,high):
    ix={k:i for i,k in enumerate(low)}
    row=[];col=[];val=[]
    for j,(x,I) in enumerate(high):
        for b,a in enumerate(I):
            J=I[:b]+I[b+1:]; y=list(x);y[a]+=1
            row.extend([j,j]);col.extend([ix[x,J],ix[tuple(y),J]])
            val.extend([(-1)**(b+1),(-1)**b])
    return coo_matrix((val,(row,col)),shape=(len(high),len(low))).tocsr()
def symbol(k,n):
    d=np.exp(1j*k)-1
    M=np.zeros((len(DIR[n+1]),len(DIR[n])),complex)
    for i,I in enumerate(DIR[n+1]):
        for j,a in enumerate(I):
            M[i,DIR[n].index(I[:j]+I[j+1:])]=(-1)**j*d[a]
    return M
def params(R):
    B=R-1
    A=(((1/np.tan(np.pi/(2*B)))**2/(B/2))/(R+1))**4
    dw=4*np.sin(np.pi/(2*B))**2
    return float(A),float(dw)
def test(R):
    E,F,C=[cells(R,i) for i in (1,2,3)]
    D=inc(E,F); T=inc(F,C); assert (T@D).nnz==0
    out=[]
    for k in [np.array(a) for a in ((.003,0,0,0),(.15,.25,0,0),(.7,.2,.4,0),(1.1,.8,.4,.3))]:
        d=symbol(k,1);t=symbol(k,2)
        _,ss,_=np.linalg.svd(d,full_matrices=True)
        U,ss,V=np.linalg.svd(d,full_matrices=True)
        lam=np.sum(abs(np.exp(1j*k)-1)**2)
        for u in U[:,3:].T:
            assert np.linalg.norm(d.conj().T@u)<1e-12
            t0=t@u/np.sqrt(lam); assert np.isclose(np.linalg.norm(t0),1)
            f=np.array([np.exp(1j*k@x)*u[DIR[2].index(I)] for x,I in F])
            def w(x):
                return np.prod(np.sin(np.pi*np.array(x)/(R-1))) if all(1<=a<=R-2 for a in x) else 0
            g=np.array([w(x)*np.exp(1j*k@x)*t0[DIR[3].index(I)] for x,I in C])
            v=T.conj().T@g
            assert np.linalg.norm(D.conj().T@v)<1e-10
            a,dw=params(R)
            expected=a*lam/(np.sqrt(lam)+np.sqrt(6*dw))**2
            norm=np.vdot(v,v).real
            cauchy=abs(np.vdot(v,f))**2/norm/(R+1)**4
            wsq=sum(w(x)**2 for x in product(range(R+1),repeat=4))
            assert norm<=(np.sqrt(lam)+np.sqrt(6*dw))**2*wsq*(1+1e-12)
            assert cauchy>=expected*(1-1e-11)
            gfit=lsmr(D,f,atol=1e-12,btol=1e-12,maxiter=1000)[0]
            pf=f-D@gfit
            assert np.linalg.norm(D.conj().T@pf)<2e-8
            actual=np.vdot(pf,pf).real/(R+1)**4
            assert actual>=cauchy*(1-1e-10)
            out.append([lam,expected,float(cauchy),float(actual)])
    return out
def radius(beta):
    R=max(0,int(np.floor(np.exp(np.pi**2*beta/12)/512**.25)-1))
    if R<3:return None
    kappa=1-4*np.sqrt(8*(R+1)**4*np.exp(-np.pi**2*beta/3))
    a,dw=params(R)
    return {'R':R,'kappa':float(kappa),'A':float(a),'d_w':float(dw),
            'bound_k_equal_1_over_R':float(kappa*a*(1/R**2)/(1/R+np.sqrt(6*dw))**2),
            'bound_k_equal_10_over_R':float(kappa*a*(100/R**2)/(10/R+np.sqrt(6*dw))**2),
            'derivative_coefficient':float(kappa*a/(6*dw))}
out={'exact_open_block_projection_checks':{R:test(R) for R in (3,4,5)},
     'fixed_beta_collective_radius':{str(beta):radius(beta) for beta in (4,6,8,12,16,20)}}
print(json.dumps(out,indent=2))
