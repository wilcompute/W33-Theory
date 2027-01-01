"""Local series exchange Gaussianizes each edge, unlike whole-field CLT.
Exact theta chain coefficients; normalized core determinant numerical limit."""
from fractions import Fraction as F
import math,itertools,json
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.special import gammaln,logsumexp
from numpy.polynomial.hermite import hermgauss
P=Path(__file__).resolve().parent

def laplace_poly(l):
    # K_l = exp(-abs t) P_l(abs t), unnormalized l-fold convolution of e^-|t|.
    a=[F(0)]*l
    for j in range(l):
      a[l-1-j]=F(math.factorial(l-1+j),math.factorial(j)*math.factorial(l-1-j)*math.factorial(l-1)*2**j)
    return a
def conv(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):z[i+j]+=x*y
    return z
def theta(r,l):
    u=[F(1)];p=laplace_poly(l)
    for _ in range(r):u=conv(u,p)
    C=2*sum(x*F(math.factorial(i),r**(i+1)) for i,x in enumerate(u))
    T=r*l**(r-1);d=r*(l-1)+1
    # normalized C*T / 2^d / sqrt(T/pi^g) tends one
    a=float(C*T/F(2**d))/math.sqrt(T/math.pi**(r-1))
    return dict(paths=r,serial_edges=l,coefficient=str(C) if l<=6 else None,treepoly=T,normalized_mahler_ratio=a)

def log_g(l,J,y):
    x=J*math.sqrt(l)*abs(y);j=np.arange(l,dtype=float);k=l-1-j
    a=gammaln(l+j)-gammaln(j+1)-gammaln(l-j)-gammaln(l)-j*math.log(2)
    out=np.empty(len(x))
    # chunk so memory stays small and powers at x=0 are treated exactly.
    for j0 in range(0,len(x),1000):
      xx=x[j0:j0+1000]
      logs=np.log(np.maximum(xx,np.finfo(float).tiny))
      v=logs[:,None]*k[None,:]+a[None,:]
      if np.any(xx==0):v[xx==0,:-1]=-np.inf
      out[j0:j0+len(xx)]=math.log(J*math.sqrt(l))-l*math.log(2)-xx+logsumexp(v,axis=1)
    return out

def gauss_core(n,edges,Js,l,order):
    # y variables are pinned scaled vertex heights. The limiting density is
    # proportional to exp(- y^T L(J²) y/4), covariance 2 L^-1.
    D=np.array([[int(i==u)-int(i==v) for u,v in edges] for i in range(n-1)],float)
    L=(D*(Js**2))@D.T;T=float(np.linalg.det(L))
    C=np.linalg.cholesky(2*np.linalg.inv(L))
    x,w=hermgauss(order);pts=np.array(list(itertools.product(x,repeat=n-1)))
    logs=np.array([sum(math.log(wj)-.5*math.log(math.pi) for wj in ws) for ws in itertools.product(w,repeat=n-1)])
    Y=math.sqrt(2)*pts@C.T
    for j,J in enumerate(Js):
      delta=Y@D[:,j]
      loglim=math.log(J)-.5*math.log(4*math.pi)-J**2*delta**2/4
      logs+=log_g(l,J,delta)-loglim
    ratio=math.exp(logsumexp(logs))
    # stripped inverse square determinant relative to exact determinant
    return ratio,ratio**-2,T

def main():
    theta_rows=[theta(r,l) for r in (2,3,4) for l in (1,2,3,4,8,16,32)]
    r=next(x for x in theta_rows if x['paths']==3 and x['serial_edges']==3)
    assert r['coefficient']=='2270/243' and r['treepoly']==27
    E=list(itertools.combinations(range(4),2))
    rows=[]
    for Jnames in ([1.]*6,[.7,.9,1.1,1.3,1.5,1.8],[.5,2.,1.,.75,1.25,2.5]):
      J=np.array(Jnames)
      for l in (4,8,16,32,64,128,256):
        a,b,T=gauss_core(4,E,J,l,12)
        q,r,T2=gauss_core(4,E,J,l,18)
        assert abs(T-T2)<1e-10
        rows.append(dict(weights=Jnames,serial_edges=l,ratio=q,reconstructed_tree_over_exact=r,treepoly_squared_weights=T,quadrature_comparison=abs(a-q)))
      assert abs(rows[-1]['reconstructed_tree_over_exact']-1)<.01
      assert rows[-1]['quadrature_comparison']<1e-9
    out=dict(theta=theta_rows,tetra=rows)
    (P/'subdivision_limit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS theta',theta_rows[-1], 'tetra',rows[-1])
if __name__=='__main__':main()
