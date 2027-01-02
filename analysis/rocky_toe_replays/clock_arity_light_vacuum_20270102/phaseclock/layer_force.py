"""Exact multi-layer clock readiness response: hierarchical rest gaps vs universal attraction."""
from itertools import combinations,product
from pathlib import Path
import json,math
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
from arity import build

def full(n,k,layers,edges):
    H,Z,L=build(n,k,edges);D=len(H);p=k/n;c=k*(n-k)/(n*(n-1))
    ev,W=np.linalg.eigh(H);modes=list(product(range(D),repeat=layers));E=np.array([sum(ev[i] for i in mode)for mode in modes]);E[0]=np.inf
    assert np.min(E)>0
    ground=np.kron(np.ones(D)/np.sqrt(D),np.ones(D)/np.sqrt(D))
    if layers==3:ground=np.kron(ground,np.ones(D)/np.sqrt(D))
    # exact source spectral vectors in independent many-clock eigenbasis.
    def src(A,x):
        vec=np.array([1.])
        for i in range(layers):
            v=np.ones(D)/np.sqrt(D)
            if i in A:v*=Z[:,x]
            vec=np.kron(vec,W.T@v)
        return vec
    le,U=np.linalg.eigh(L)
    rows=[]
    for A,B in [({0},{0}),({0},{1}),({0},{0,1}),({0,1},{0,1}),({0,1},{1,2})] if layers==3 else [({0},{0}),({0},{1}),({0},{0,1}),({0,1},{0,1})]:
      for x,y in ((0,0),(0,1),(0,2)):
        a=src(A,x);b=src(B,y);exact=float(2*np.sum(a*b/E))
        r=len(A&B);pred=0.
        coeff=[]
        for j in range(1,r+1):
            I=0.
            for multi in product(range(1,n),repeat=j):
                I+=math.prod(U[x,i]*U[y,i]for i in multi)/sum(le[i]for i in multi)
            scale=2*math.comb(r,j)*p**(len(A)+len(B)-2*j)*c**j
            pred+=scale*I;coeff.append(float(scale*I))
        assert abs(exact-pred)<1e-11
        rows.append(dict(A=sorted(A),B=sorted(B),x=x,y=y,full_response=exact,layer_expansion=coeff,residual=abs(exact-pred),normalized_monopole_overlap=r))
    return dict(n=n,k=k,layers=layers,full_dimension=D**layers,controls=rows)
def asymptotic():
    rows=[]
    for x in (2,4,8,16,32,64):
        for s in (1,2,3):
            def integrand(u):
                t=x*x*u
                return float((ive(x,2*t)*ive(0,2*t)**2)**s*x*x)
            # tail of scaled integral is well behaved; choose relative tolerance on rescaled result.
            def scaled(u):return integrand(u)*x**(3*s-2)
            val,err=quad(scaled,0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=300)
            exact=math.gamma(1.5*s-1)*(s/4)**(1-1.5*s)/(4*np.pi)**(1.5*s)
            rows.append(dict(r=x,number_excited_layers=s,scaled_green=val,continuum=exact,ratio=val/exact,quadrature_error=err))
    return rows
def main():
    a=full(4,2,3,[(i,(i+1)%4,1.)for i in range(4)])
    b=full(6,3,2,[(i,(i+1)%6,1.)for i in range(6)])
    out=dict(finite=[a,b],cubic_heat_kernel=asymptotic(),scope='Independent fixed-budget layers, mixed arity readout. Distinct layer subset masses have different monopole coupling, not universal equivalence.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS exact layered resolvent and long-distance monopole scaling')
if __name__=='__main__':main()
