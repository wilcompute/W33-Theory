"""Actual finite-spin link plaquette oscillator and rigorous two-loop spectral cutoff."""
from pathlib import Path
import json,math
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def ratios(eps,S):
    k=6/49*eps**2/(S+.5)**2;K=33/235298*eps**4
    return k,K,math.sqrt(2*k*K),(K/(2*k))**.25

def one(eps,S):
    k,K,c,l=ratios(eps,S)
    p=np.arange(-S,S+1,dtype=float)
    d=(4*k*p*p+K)/c
    a=(1-((p[:-1]+.5)/(S+.5))**2)**2
    off=-K/2/c*a
    ev=eigh_tridiagonal(d,off,select='i',select_range=(0,5),check_finite=False)[0]
    return dict(eps=eps,S=S,full_dim=len(p),electric_width=l,normalized_gap=(ev-ev[0]).tolist(),oscillator_error=float(max(abs((ev-ev[0])-2*np.arange(6)))))

def two(eps,S):
    k,K,c,l=ratios(eps,S)
    M=max(5,int(math.ceil(5*l)))
    assert 2*M+2<S
    # Interior square in exact two-plaquette circulation coordinates.
    axis=np.arange(-M,M+1);D=len(axis)
    xs=np.array([(x,y)for x in axis for y in axis],float);N=len(xs)
    # H+2K I = positive graph gradient + potential.
    dia=(k/c)*(4*xs[:,0]**2+4*xs[:,1]**2-2*xs[:,0]*xs[:,1])+2*K/c
    neumann=dia.copy();rows=[];cols=[];data=[]
    def idx(x,y):return (x+M)*D+y+M
    def amplitude(x,y,j,s):
        u=(x+s*.5)if j==0 else (y+s*.5)
        shared=x-y+s*.5*(1 if j==0 else -1)
        return (1-(u/(S+.5))**2)**1.5*math.sqrt(1-(shared/(S+.5))**2)
    for i,(x,y) in enumerate(xs.astype(int)):
        for j,s in ((0,1),(0,-1),(1,1),(1,-1)):
            xx=x+(s if j==0 else 0);yy=y+(s if j==1 else 0)
            a=K/(2*c)*amplitude(x,y,j,s)
            if max(abs(xx),abs(yy))<=M:
                rows.append(i);cols.append(idx(xx,yy));data.append(-a)
            else:neumann[i]-=a
    def eig(d):
        H=coo_matrix((np.r_[data,d],(np.r_[rows,np.arange(N)],np.r_[cols,np.arange(N)])),shape=(N,N)).tocsr()
        err=max(abs((H-H.T).data),default=0.);assert err<1e-12
        return np.sort(eigsh(H,k=8,which='SA',tol=1e-10,v0=np.sin(np.arange(N)*.318+.13),return_eigenvectors=False))
    lo=eig(neumann);hi=eig(dia)
    exterior=3*k/c*(M+1)**2
    assert exterior>hi[-1] and np.all(lo<=hi+1e-8)
    exact_osc=np.sort([math.sqrt(3)*(i+.5)+math.sqrt(5)*(j+.5)for i in range(8)for j in range(8)])[:8]
    return dict(eps=eps,S=S,full_dim=3*S*S+3*S+1,cutoff_M=M,retained_dim=N,electric_width=l,exterior_lower_bound_normalized=exterior,eigenvalue_lower=lo.tolist(),eigenvalue_upper=hi.tolist(),max_bracket_width=float(max(hi-lo)),harmonic_levels_normalized=exact_osc.tolist(),max_error_to_harmonic_upper_bound=float(max(np.maximum(abs(hi-exact_osc),abs(lo-exact_osc)))))

if __name__=='__main__':
    one_rows=[one(e,S)for e,S in ((.3,128),(.15,2048),(.05,32768),(.01,131072),(.003,524288))]
    two_rows=[two(e,S)for e,S in ((.3,500),(.15,5000),(.05,50000),(.02,300000),(.01,1200000))]
    r=dict(scope='Genuine finite-spin circulation Hamiltonians from the supplied second/fourth-order native coefficients, exact finite-cell convergence not full microscopic higher orders or thermodynamic photons.',one_plaquette=one_rows,two_plaquettes=two_rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS finite spin oscillator',[(x['S'],x['retained_dim'],x['max_bracket_width'],x['max_error_to_harmonic_upper_bound'])for x in two_rows])
