"""Joint cyclic regulator/weak coupling crossover. Reproduce with OPENBLAS_NUM_THREADS=1."""
import numpy as np
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
import json
def continuum(L,M):
    n=np.arange(-M,M+1);d=n[:,None]-n[None,:];a=np.zeros_like(d,dtype=float);mask=d!=0
    a[mask]=L*L*(-1.)**d[mask]/(np.pi*d[mask])**2
    a[np.diag_indices_from(a)]=2*np.pi**2*n*n/L**2+L*L/6
    e,v=eigh(a,subset_by_index=[0,0]);rho=float((v[:,0]@((-1.)**n))**2)
    return float(e[0]),rho,.375*(1-rho)
def fh(N,L,k):
    r=(L/N)**2;n=np.arange(N)-N//2;shift=(n+1+N//2)%N-N//2;d=shift**2-n*n
    H=np.diag(1/r+2*r*n*n)+np.diag(np.full(N-1,-.5/r),1)+np.diag(np.full(N-1,-.5/r),-1);H[0,-1]=H[-1,0]=-.5/r
    nodes,weights=leggauss(8);s=0.
    for x,w in zip(nodes,weights):
        t=k*(1+x)/2;A=H.copy();A[np.diag_indices(N)]+=r*t*d/2
        e,v=eigh(A,subset_by_index=[0,0]);s+=w*(d@(v[:,0]**2))/2
    return float(s*k/2)
def main():
    rows=[]
    for L in [.5,1,2,3,4,6,8]:
        cs=[continuum(L,M) for M in [32,64,128,256]]
        rec={'lambda':L,'continuum_boundary':cs[-1][1],'continuum_ratio':cs[-1][2],'spectral_difference_128_256':abs(cs[-1][2]-cs[-2][2]),'finite':[]}
        for N in [27,81,243,729]:
            adj=fh(N,L,1);opp=fh(N,L,2);rec['finite'].append({'N':N,'adjacent':adj,'opposite':opp,'ratio_error':abs(adj-cs[-1][2])})
        rows.append(rec)
    return rows
if __name__=='__main__':print(json.dumps(main(),indent=2))
