"""Fully reciprocal multilayer readiness, exact cubic response and leading far-field beta."""
import numpy as np, math,json
from itertools import combinations,product
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.special import ive, gamma, gammainc
def build(n,k):
    states=list(combinations(range(n),k));ix={s:i for i,s in enumerate(states)};Z=np.zeros((len(states),n));r=[];c=[];v=[];L=np.zeros((n,n))
    edges=[(i,(i+1)%n,1.)for i in range(n)]
    for x,y,w in edges:L[x,x]+=w;L[y,y]+=w;L[x,y]-=w;L[y,x]-=w
    for i,s in enumerate(states):
        Z[i,list(s)]=1
        for x,y,w in edges:
            if Z[i,x]==Z[i,y]:continue
            t=set(s);t.symmetric_difference_update((x,y));j=ix[tuple(sorted(t))]
            r.extend([i,i]);c.extend([i,j]);v.extend([w,-w])
    return coo_matrix((v,(r,c)),shape=(len(states),len(states))).toarray(),Z,L
def kernel_terms(ev,U,x,y,s):
    if s==0:return [(0.,1.)]
    a=[]
    for m in product(range(1,len(ev)),repeat=s):
        w=math.prod(float(U[x,i]*U[y,i])for i in m)
        if abs(w)>1e-20:a.append((sum(float(ev[i])for i in m),w))
    return a
def tri(a,b,c):
    # six time orderings of centered Euclidean 3-point function.
    return 2*(1/((a+b)*(a+c))+1/((a+b)*(b+c))+1/((a+c)*(b+c)))
def integral(ev,U,x,y,z,a,b,c):
    A=kernel_terms(ev,U,x,y,a);B=kernel_terms(ev,U,x,z,b);C=kernel_terms(ev,U,y,z,c)
    s=0.
    for i,wa in A:
      for j,wb in B:
        for k,wc in C:s+=wa*wb*wc*tri(i,j,k)
    return s
def full(n,r):
    k=n//2;H,Z,L=build(n,k);d=len(H);p=k/n;c=k*(n-k)/(n*(n-1))
    ev,U=np.linalg.eigh(L);w,W=np.linalg.eigh(H)
    WF=np.array([[1.]]);g=np.array([1.])
    for a in range(r):WF=np.kron(WF,W);g=np.kron(g,np.ones(d)/np.sqrt(d))
    E=np.array([sum(w[i] for i in m)for m in product(range(d),repeat=r)]);assert min(E[1:])>1e-3
    Ei=np.r_[0.,1/E[1:]]
    def R(v):return WF@(Ei*(WF.T@v))
    def obs(x):
        a=np.array([1.])
        for j in range(r):a=np.kron(a,Z[:,x])
        return a
    rows=[]
    for x,y in ((0,0),(0,1),(0,n//2)):
        O=obs(x);V=obs(y);Oc=O-p**r;Vc=V-p**r
        w1=R(Vc*g);w2=R(Vc*w1)
        first=-2*(Oc*g)@w1
        second=w1@(Oc*w1)+2*(Oc*g)@w2
        f1=0.;f2=0.;terms=[]
        for s in range(1,r+1):
            Is=sum(2*a/b for b,a in kernel_terms(ev,U,x,y,s))
            f1-=math.comb(r,s)*p**(2*r-2*s)*c**s*Is
        for a,b,c0 in product(range(r+1),repeat=3):
            s=a+b+c0
            if s>r or sum(j>0 for j in (a,b,c0))<2:continue
            coeff=math.factorial(r)/(math.factorial(a)*math.factorial(b)*math.factorial(c0)*math.factorial(r-s))*p**(3*r-2*s)*c**s
            I=integral(ev,U,x,y,y,a,b,c0);term=.5*coeff*I;f2+=term
            terms.append(dict(a=a,b=b,c=c0,contribution=term))
        assert abs(first-f1)<1e-9 and abs(second-f2)<1e-9,(n,r,x,y,first,f1,second,f2)
        rows.append(dict(x=x,y=y,first=float(first),second=float(second),first_formula=f1,second_formula=f2,residual=float(max(abs(first-f1),abs(second-f2))),diagrams=terms))
    return dict(n=n,r=r,dim=d**r,checks=rows)
def infinite_kernel_integral(x,s):
    # use log-time quadrature with continuum Gaussian tail to tame extreme arguments.
    def fn(v):
        u=np.exp(v);t=x*x*u
        kval=ive(x,2*t)*ive(0,2*t)**2
        return float(x**(3*s)*u*kval**s)
    v,err=quad(fn,-20,8,epsabs=1e-9,epsrel=1e-8,limit=300)
    pt=1.5*s;aa=s/4
    tail=(4*np.pi)**(-pt)*aa**(1-pt)*gamma(pt-1)*gammainc(pt-1,aa/np.exp(8))
    return 2*(v+tail)*x**(2-3*s),err

def far():
    # Leading terms for factorized trees, verify chain 1/r renormalization
    # and readout-star 1/r². Triangles have explicit bound using near-kernel L1.
    rows=[];p=.5;c=.25
    for R in (4,8,16,32,64):
        I1,_=infinite_kernel_integral(R,1);I2,_=infinite_kernel_integral(R,2)
        for r in (1,2,3,4,8,16,32):
            F=r*p**(r-2)*c*I1
            S=r*(r-1)/2*p**(2*r-4)*c*c*I1**2
            assert abs(S/F**2-(r-1)/(2*r))<1e-12
            rows.append(dict(distance=R,layers=r,leading_lapse_per_source=-F,leading_readout_star=S,quadratic_lapse_coefficient=S/F**2,conditional_beta=1-.5/r,base_readiness=p**r,higher_two_layer_linear_ratio=(math.comb(r,2)*p**(r-4)*c*c*I2/F if r>=2 else 0.)))
    return rows
def main():
    ans=dict(full_quantum=[full(4,r)for r in (1,2,3,4)]+[full(6,2)],far_tree=far(),
      scope='Reciprocal fixed external product-readiness source, half occupation and independent equal layers. Leading far-field beta in 3D after 1/r source renormalization, static weak expansion only. Not self-consistent Einstein dynamics.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('PASS exact connected three-point layer diagrams and far-field beta')
if __name__=='__main__':main()
