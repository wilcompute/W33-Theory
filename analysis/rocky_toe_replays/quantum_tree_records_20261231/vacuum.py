"""Permutation-record bifundamental vacuum selector, finite comparator."""
import itertools as it
import json
import numpy as np
from pathlib import Path
from scipy.optimize import minimize

W=np.exp(2j*np.pi/3)
I=np.eye(3); X=np.roll(I,1,axis=0)
RAYS=np.array([W**((p*np.arange(3)**2+k*np.arange(3))%3)/np.sqrt(3) for p,k in it.product((1,2),range(3))])
def reductions(H):
    return [M@M.conj().T for M in (H.reshape(3,9),H.transpose(1,0,2).reshape(3,9),H.transpose(2,0,1).reshape(3,9))]
def e(r):
    # elementary symmetric polynomials; derivatives w.r.t. normalized rho, valid on trace one
    return ((1-np.trace(r@r).real)/2,np.linalg.det(r).real)
def score(H):
    f,l,r=reductions(H)
    a,b=e(l);c,d=e(r)
    return a+c-3*(b+d)-5*a*c - np.sum((f.diagonal().real-1/3)**2)-abs(np.trace(X@f))**2
def gens():
    for i,j in it.combinations(range(3),2):
        t=np.zeros((3,3));t[i,j]=1
        yield (t+t.T)/2
        yield (t-t.T)*.5j
    yield np.diag([1,-1,0])/2
    yield np.diag([1,1,-2])/np.sqrt(12)
G=np.array(list(gens()))
def gauge(H):
    M=np.concatenate([np.einsum('aij,pjk->apik',G,H).reshape(8,27), -np.einsum('pij,ajk->apik',H,G).reshape(8,27)],axis=0)
    return np.linalg.svd(np.hstack([M.real,M.imag]),compute_uv=False)
def candidate(h,flip=False):
    # rank-two maximally correlated state on F and R, left pure
    _,_,vh=np.linalg.svd(h.conj()[None,:],full_matrices=True)
    b=vh[1:].conj().T
    H=np.zeros((3,3,3),complex); H[:,0,:2]=b/np.sqrt(2)
    return H.transpose(0,2,1) if flip else H
def sea(H,y):
    # Locked cubic family texture and sea energy per Pass13176, cutoff 1.
    q=np.array([np.einsum('ijp,pab->iajb',Y,H).reshape(9,9) for Y in [YLOCK]])[0]
    t=np.einsum('ijp,ace,bdf,pef->iabjcd',YLOCK,E3,E3,H).reshape(27,27)
    return 1.5*integral(gauge(H)).sum()-6*integral(y*np.linalg.svd(q,compute_uv=False)).sum()-integral(y*np.linalg.svd(t,compute_uv=False)).sum()
E3=np.zeros((3,3,3))
for p in it.permutations(range(3)):
    E3[p]=(-1)**sum(p[i]>p[j] for i,j in it.combinations(range(3),2))
YLOCK=np.einsum('ij,jk->ijk',I,I)+abs(E3)
x,w=np.polynomial.legendre.leggauss(40);x=(x+1)/2;w=w/2
def integral(s):return np.sum(w*x*x*(np.sqrt(x*x+s[:,None]**2)-x),axis=1)

def test():
    rng=np.random.default_rng(13177)
    # integer simplex proof of Schur bound and nonnegative f on 5151 points
    count=0
    for i in range(101):
        for j in range(101-i):
            k=100-i-j; a,b,c=i*j+i*k+j*k,i*j*k,100
            assert 4*a*c-9*b<=c**3 and a*c>=3*b
            count+=1
    opts=[]
    for h,flip in it.product(RAYS,[False,True]):
        H=candidate(h,flip)
        assert np.isclose(score(H),.25)
        red=reductions(H)
        assert np.allclose(red[0],(I-np.outer(h,h.conj()))/2)
        assert sum(gauge(H)>1e-8)==12 # 16-12+8=12 total unbroken
        opts.append(H)
    diagonal=np.zeros((3,3,3),complex);diagonal[0]=I/np.sqrt(3)
    assert sum(gauge(diagonal)>1e-8)==8
    maxrandom=-1e9
    for i in range(2000):
        H=rng.normal(size=(3,3,3))+1j*rng.normal(size=(3,3,3)); H/=np.linalg.norm(H)
        maxrandom=max(maxrandom,score(H)); assert score(H)<=.25+1e-10
    # Gauge and phase controls for rank2 missing a Fourier ray, same spectral geometry
    controls=[]
    for h in [I[:,0],np.ones(3)/np.sqrt(3)]:
        H=candidate(h);controls.append(dict(score=score(H),unbroken=24-int(sum(gauge(H)>1e-8))))
    # competing supplied sea, exact energy on representatives; no claim global minimum.
    rows=[]
    for y in [0,.3,.7,1.5]:
        vals=[sea(H,y) for H in opts]
        es=sea(diagonal,y)
        sd=score(diagonal);gap=.25-sd
        rows.append(dict(y=y,SM_min=float(min(vals)),SM_max=float(max(vals)),diagonal=es,record_diagonal_score=sd,
                         representative_crossing=max(0,float((min(vals)-es)/gap))))
    return dict(simplex_checks=count,random_checks=2000,largest_random_score=maxrandom,exact_target_branches=len(opts),unbroken_target=12,unbroken_diagonal=16,phase_controls=controls,sea_comparison=rows)
if __name__=='__main__':
    result=test(); print(json.dumps(result,indent=2))
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
