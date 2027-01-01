"""Exchangeable real references: exact moment shadows, scalable alignment and unknown J."""
import math,json,itertools as it
from pathlib import Path
from fractions import Fraction as F
import numpy as np
R=np.random.default_rng(349721)
J2=np.array([[0,-1],[1,0]],dtype=np.int64)
I2=np.eye(2,dtype=np.int64)
def kron(xs):
    a=np.ones((1,1),dtype=np.int64)
    for x in xs:a=np.kron(a,x)
    return a
def f(n,t):
    return sum((F(math.comb(n,2*j),2**(n-1))*t**j for j in range(n//2+1)),F(0))
def moments(mu,m):return [sum((p*t**j for t,p in mu),F(0)) for j in range(m+1)]
def rho_num(n,mm):
    # common exact denominator, all Pauli coefficients real
    D=math.lcm(*[a.denominator for a in mm]);A=np.zeros((2**n,2**n),dtype=np.int64)
    for bits in it.product(range(2),repeat=n):
        k=sum(bits)
        if k%2:continue
        w=mm[k//2]*D*(-1)**(k//2);assert w.denominator==1
        A+=int(w)*kron([J2 if b else I2 for b in bits])
    return A,D*2**n
def audit_shadow():
    rows=[]
    eps=F(1,20)
    for m in range(1,17):
        nodes=[1-eps+eps*F(j,m+1) for j in range(m+2)]
        p=[F(math.comb(m+1,j),2**m) for j in range(m+2)]
        mu=[(nodes[j],p[j]) for j in range(m+2) if j%2==(m+1)%2] # includes endpoint
        nu=[(nodes[j],p[j]) for j in range(m+2) if j%2!=(m+1)%2]
        assert sum(x[1] for x in mu)==sum(x[1] for x in nu)==1
        aa=moments(mu,m+1);bb=moments(nu,m+1)
        assert aa[:-1]==bb[:-1] and aa[-1]!=bb[-1]
        assert aa[-1]-bb[-1]==F(math.factorial(m+1),2**m)*(eps/F(m+1))**(m+1)
        matrix_checked=False
        if m<=3:
            n=2*m+1
            A,den=rho_num(n,aa[:-1]);B,denb=rho_num(n,bb[:-1])
            assert den==denb and np.array_equal(A,B)
            assert np.trace(A)==den and np.array_equal(A,A.T)
            assert np.linalg.eigvalsh(A.astype(float)/den)[0]>-1e-12
            matrix_checked=True
        trace_distance=(aa[-1]-bb[-1])/2
        rows.append(dict(audit_horizon=2*m+1,m=m,pair_r=str(aa[1]),scalable_aligned_mass=str(F(1,2**m)),
                         alternate_mass="0",first_distinguishable_n=2*m+2,trace_distance=str(trace_distance),full_density_checked=matrix_checked))
    return rows
def bounds_test():
    c=0;mindiff=F(10);maxdiff=F(0);rows=[]
    for n in range(2,35):
        for k in range(20):
            t=[F(int(x),100) for x in R.integers(0,101,6)]
            aa=R.integers(1,10,6);p=[F(int(a),int(sum(aa))) for a in aa]
            r=sum(a*b for a,b in zip(t,p))
            v=sum(f(n,a)*b for a,b in zip(t,p))
            lo=f(n,r);hi=r+(1-r)*F(1,2**(n-1))
            assert lo<=v<=hi;c+=1
            mindiff=min(mindiff,v-lo);maxdiff=max(maxdiff,hi-v)
    for r in [0.9,.99,.999,.9999]:
        for n in [10,100,1000,10000]:
            a=math.sqrt(r)
            lo=((1+a)/2)**n+((1-a)/2)**n;hi=r+(1-r)*2.**(1-n)
            rows.append(dict(pair_r=r,n=n,minimum=lo,maximum=hi))
    return dict(exact_random_convex_checks=c,examples=rows)
def pair_list(d):return list(it.combinations(range(d),2))
def matching(vertices):
    if not vertices:yield [];return
    a=vertices[0]
    for b in vertices[1:]:
        for t in matching([i for i in vertices if i not in (a,b)]):yield [(a,b)]+t
def all_partial_J(d):
    lefts=[-1] if d%2==0 else range(d)
    for left in lefts:
        for pairs in matching([i for i in range(d) if i!=left]):
            for signs in it.product([-1,1],repeat=len(pairs)):
                B=np.zeros((d,d),dtype=np.int64)
                for (a,b),s in zip(pairs,signs):B[a,b]=s;B[b,a]=-s
                yield B
def orbit_tests():
    rows=[]
    for d in range(2,9):
        pairs=pair_list(d);N=len(pairs);Cov=np.zeros((N,N),dtype=np.int64);n=0
        for B in all_partial_J(d):
            b=np.array([B[a,c] for a,c in pairs],dtype=np.int64)
            Cov+=np.outer(b,b);n+=1
            assert np.trace(B.T@B)==2*(d//2)
        factor=d-1 if d%2==0 else d
        assert np.array_equal(Cov*factor,n*np.eye(N,dtype=np.int64))
        sw=np.zeros((d*d,d*d),dtype=np.int64)
        for i,j in it.product(range(d),repeat=2):sw[i*d+j,j*d+i]=1
        vec=np.eye(d,dtype=np.int64).ravel()
        # rho_pair=(I+(F-OO^T)/factor)/d^2
        num=factor*np.eye(d*d,dtype=np.int64)+sw-np.outer(vec,vec)
        assert np.trace(num)==factor*d*d
        # eigenspaces: scalar |Omega>, symmetric traceless, antisymmetric
        eig=np.linalg.eigvalsh(num.astype(float))
        values=[(factor+1-d,1),(factor+1,d*(d+1)//2-1),(factor-1,d*(d-1)//2)]
        expected=np.array(sorted([a for a,m in values for _ in range(m)]))
        assert np.max(abs(eig-expected))<1e-10 and eig[0]>-1e-10
        # Real local symmetric Pauli-like basis expectations all product.
        basis=[np.eye(d,dtype=np.int64)]
        for i in range(d-1):
            x=np.zeros((d,d),dtype=np.int64);x[i,i]=1;x[-1,-1]=-1;basis.append(x)
        for i,j in pairs:
            x=np.zeros((d,d),dtype=np.int64);x[i,j]=x[j,i]=1;basis.append(x)
        for a,b in it.product(basis,repeat=2):
            assert np.sum(num*kron([a,b]).T)==factor*np.trace(a)*np.trace(b)
        rows.append(dict(d=d,signed_permutation_orbit_size=n,hidden_pair_witness_max=str(F(4*(d//2),d*d)),
                         pair_moment_diag=str(F(1,factor)),pair_eigen_numerators_and_mult=values,pair_eigen_denominator=factor*d*d,
                         product_effect_basis_checks=len(basis)**2))
    return rows
def tomography():
    rows=[]
    for d in [4,6,8]:
        pairs=pair_list(d);N=len(pairs)
        O=np.linalg.qr(R.normal(size=(d,d)))[0]
        B=O@kron([np.eye(d//2),J2])@O.T
        b=np.array([B[a,c] for a,c in pairs])
        M=np.outer(b,b)
        w,v=np.linalg.eigh(M);rec=v[:,-1]*np.sqrt(w[-1])
        err=min(np.linalg.norm(rec-b),np.linalg.norm(rec+b))
        assert err<1e-10
        for samples in [1000,10000,100000]:
            Q=np.zeros((N,N));scale=4/d**2
            for i in range(N):
                for j in range(i,N):
                    mean=scale*M[i,j];prob=np.array([(scale+mean)/2,(scale-mean)/2,1-scale])
                    prob=np.maximum(prob,0);prob/=prob.sum()
                    x=R.multinomial(samples,prob)
                    Q[i,j]=Q[j,i]=(x[0]-x[1])/samples/scale
            w,v=np.linalg.eigh(Q);est=v[:,-1]*np.sqrt(max(0,w[-1]))
            A=np.zeros((d,d))
            for z,(a,c) in zip(est,pairs):A[a,c]=z;A[c,a]=-z
            U,_,W=np.linalg.svd(A);Bj=U@W
            assert np.max(abs(Bj+Bj.T))<1e-8 and np.max(abs(Bj@Bj+np.eye(d)))<1e-8
            err2=min(np.linalg.norm(Bj-B),np.linalg.norm(Bj+B))/np.sqrt(d)
            rows.append(dict(d=d,samples_per_pair_observable=samples,observables=N*(N+1)//2,normalized_J_fit_error=err2))
    return rows
def main():
    return dict(moment_shadow=audit_shadow(),alignment_bounds=bounds_test(),isotropic_orbit=orbit_tests(),orientation_pair_tomography=tomography())
if __name__=='__main__':
    x=main();Path(__file__).with_suffix('.json').write_text(json.dumps(x,indent=2)+'\n')
    print('PASS',len(x['moment_shadow']),x['alignment_bounds']['exact_random_convex_checks'],len(x['isotropic_orbit']),len(x['orientation_pair_tomography']))
