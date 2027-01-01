"""Actual two-polarization Gowdy-Ernst relational probes generate unbounded rank.
Exact derivative polynomials and Vandermonde certificate; smooth plateau trajectory.
"""
from pathlib import Path
import numpy as np,json,math

def deriv_coeffs(order):
    # F(u) = -log cosh(u) + constant. F'=-tanh u.
    p=[0,-1];out={1:p[0]}
    for n in range(2,order+1):
        d=[k*p[k]for k in range(1,len(p))]
        nxt=[0]*(len(d)+2)
        for k,c in enumerate(d):nxt[k]+=c;nxt[k+2]-=c
        p=nxt;out[n]=p[0]
    assert all(out[n]==0 for n in range(1,order+1,2))
    assert all(out[n]!=0 for n in range(2,order+1,2))
    return out

def det_mod(A,p):
    A=[[x%p for x in r]for r in A];ans=1
    for j in range(len(A)):
        k=next((i for i in range(j,len(A))if A[i][j]),None)
        if k is None:return 0
        if k!=j:A[k],A[j]=A[j],A[k];ans=-ans
        v=A[j][j];ans=ans*v%p;inv=pow(v,-1,p)
        for i in range(j+1,len(A)):
            d=A[i][j]*inv%p
            for k in range(j+1,len(A)):A[i][k]=(A[i][k]-d*A[j][k])%p
    return ans%p

def certificates():
    D=deriv_coeffs(128);rows=[];p=170141183460469231731687303715884105727 # 2^127-1 prime
    for m in [1,2,4,8,16,32,64]:
        # choose x_i=i/[4(m+1)], so g_i=x_i². Gradient n=2j+1 at x_i,
        # scaled by denominator^(4j+2), equals F^(2j+2)(0) i^(4j+2).
        A=[[D[2*j+2]*i**(4*j+2)for i in range(1,m+1)]for j in range(m)]
        formula=(math.prod(D[2*j+2]for j in range(m))*math.prod(i*i for i in range(1,m+1))*math.prod(j**4-i**4 for i in range(1,m+1)for j in range(i+1,m+1)))
        assert formula!=0
        v=det_mod(A,p);assert v==formula%p and v!=0
        rows.append(dict(independent_commuting_gradients=m,largest_bracket_depth=2*m-1,
                         minimum_continuous_canonical_pairs=m,exact_determinant_bit_length=abs(formula).bit_length(),det_mod_prime=v))
    return dict(first_even_derivatives={str(n):D[n]for n in range(2,16,2)},prime=str(p),rows=rows)

def bump(x,m,w):
    z=(x-m)/w;out=np.zeros_like(x);k=abs(z)<1
    out[k]=np.exp(1-1/(1-z[k]**2));return out

def step(x):
    y=np.clip(x,0,1);v=np.zeros_like(y);v[y>=1]=1;sel=(y>0)&(y<1);z=y[sel]
    a=np.exp(-1/z);b=np.exp(-1/(1-z));v[sel]=a/(a+b);return v

def run():
    D=deriv_coeffs(24);N=32768;x=-np.pi+(np.arange(N)+.5)*2*np.pi/N;dx=2*np.pi/N
    cut=1-step((abs(x)-.25)/(.48-.25));f=cut
    extra=bump(x,.66,.10)+bump(x,-.66,.10)
    gp=x*x*cut
    g=gp-np.sum(gp)/np.sum(extra)*extra
    assert abs(np.sum(g)*dx)<1e-12
    assert np.all(g[abs(x)<.25]==x[abs(x)<.25]**2)
    c=1.3;P0=-np.log(c);q=P0+.4*(bump(x,1.0,.1)+bump(x,-1.0,.1));pi=np.zeros_like(q)
    # Actual global translation constraint is satisfied, and first cosine harmonic nonzero.
    assert np.all(q[f>0]==P0)
    q0=np.sum(q)*dx/np.sqrt(2*np.pi)
    moments={n:float(np.sum(f*g**n)*dx)for n in range(2,25,2)}
    A0=float(np.sum(f*(-np.log(2*c)))*dx);rows=[]
    for tau in [-1.,-.3,-.1,0.,.1,.3,1.]:
        U=q+tau*g;theta=np.arctan2(np.sum(U*np.sin(x)),np.sum(U*np.cos(x)))
        assert np.sum(U*np.cos(x))>0 and abs(theta)<1e-12
        Q0=np.sum(U)*dx/np.sqrt(2*np.pi)
        assert abs(Q0-q0)<1e-12 and np.max(abs(pi))==0.
        actual=float(np.sum(f*(-np.log(2*c)-np.log(np.cosh(U+np.log(c)))))*dx)
        predicted=A0+sum(D[n]*moments[n]*tau**n/math.factorial(n)for n in moments)
        err=abs(actual-predicted);assert err<1e-12
        rows.append(dict(tau=tau,phase=theta,zero_mode_residual=float(abs(Q0-q0)),A=float(actual),Taylor_residual=err))
    return dict(exact=certificates(),smooth_relational_trajectory=rows,
                constraints='p=0, zero integrated p, even q and nonzero first cosine mode; phase/translation and zero mean q displacement preserved',
                probe_A='integral of true local Ernst field Ptilde times f',
                probe_B='integral of seed canonical momentum times g = - integral Qtilde_x*g/(2c), so both actual metric-polarization readouts',
                scope='No finite smooth factorization of entire Poisson word algebra on arbitrary nearby physical continuum data. Not an obstruction to finite selected coarse probes.')
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out)
