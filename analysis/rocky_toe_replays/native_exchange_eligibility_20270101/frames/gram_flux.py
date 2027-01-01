"""Sharp native overlap flux bound and spectral majorization controls."""
import itertools as it,json,math
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

def ring(L,phi):
    # cyclic mean of overlap phases is radial intersection of regular polygon.
    a=abs(phi)/L
    r=math.cos(math.pi/L)/math.cos(math.pi/L-a)
    # mix the two adjacent characters; charge conjugate for negative phi.
    p=r*math.sin(a)/math.sin(2*math.pi/L)
    n=np.array([[math.sqrt(1-p),math.sqrt(p)*np.exp(2j*math.pi*j/L)]for j in range(L)])
    if phi<0:n=n.conj()
    G=n.conj()@n.T; z=np.array([G[j,(j+1)%L]for j in range(L)])
    assert np.max(abs(abs(z)-r))<1e-12 and abs(np.prod(z)-r**L*np.exp(1j*phi))<1e-10
    return r
def gamma_cube(d):
    N=2**d
    C=np.zeros((N,N),int)
    for v in range(N):
        for j in range(d):
            s=(-1)**sum((v>>i)&1 for i in range(j));C[v,v^(1<<j)]=s
    assert np.array_equal(C@C,d*np.eye(N))
    G=np.eye(N)+C/np.sqrt(d)
    w,U=np.linalg.eigh(G);p=U[:,w>1e-8]*np.sqrt(w[w>1e-8])
    assert np.max(abs(p@p.T-G))<1e-12
    for v in range(N):
        for j,k in it.combinations(range(d),2):
            a=v^(1<<j);b=a^(1<<k);c=v^(1<<k)
            assert C[v,a]*C[a,b]*C[b,c]*C[c,v]==-1
    return C,G,p
def torus_energies(d,L):
    k=2*np.pi*np.arange(L)/L
    cs=np.meshgrid(*([np.cos(k)]*d),indexing='ij')
    # per physical site for half filling: trace norm/2.
    return float(-np.mean(np.abs(sum(cs)))),float(-np.mean(np.sqrt(sum(x*x for x in cs))))
def free_energy(e,beta,mu=0):
    return float(-np.logaddexp(0,-beta*(e-mu)).sum()/beta)
def main():
    loops=[{'L':L,'phi':float(phi),'maximum_uniform_overlap':ring(L,phi)} for L in range(3,13)for phi in np.linspace(-np.pi,np.pi,9)]
    cubes=[]
    for d in range(2,7):
        C,G,P=gamma_cube(d)
        n=2**d
        # The signed cube is the doubled-edge period-two magnetic block.
        vals=dict(d=d,rank=P.shape[1],maximal_average_overlap=float(1/np.sqrt(d)),gram_residual=float(np.max(abs(P@P.T-G))))
        if d<=4:
            z,p=torus_energies(d,32)
            vals.update(zero_flux_sea=z,unit_pi_flux_sea=p,gram_pi_flux_sea=p/np.sqrt(d))
            assert p/np.sqrt(d)>=z-1e-12
        cubes.append(vals)
    # Random graph and rank-r orbital isometries: actual complete spectrum
    # compression versus r repeated original eigenvalues; every filling.
    rng=np.random.default_rng(20270101);checks=0;worst=0.;thermal=0.; controls=[]
    for N in (5,8,13,24):
        for rank in (1,2,3):
            for trial in range(8):
                t=.25
                A=rng.normal(size=(N,N));A=np.triu(A,1);A=A+A.T
                A*=t;M=np.linalg.norm(A,2)
                Q=[]
                for j in range(N):
                    Z=rng.normal(size=(8,rank))+1j*rng.normal(size=(8,rank))
                    V=np.linalg.qr(Z)[0];Q.append(V)
                H=np.block([[A[i,j]*(Q[i].conj().T@Q[j]) for j in range(N)]for i in range(N)])
                h=eigh(H,eigvals_only=True);a=np.repeat(eigh(A,eigvals_only=True),rank)
                p=np.cumsum(h)-np.cumsum(a)
                checks+=len(p);worst=max(worst,float(np.max(-p)))
                assert np.min(p)>-1e-10 and abs(p[-1])<1e-10
                for beta in (.1,1,3):
                    # Strict finite-temperature penalty relative to aligned copies.
                    d2=float(np.sum(a*a)-np.sum(h*h))
                    lb=beta/(8*np.cosh(beta*M/2)**2)*d2
                    penalty=free_energy(h,beta)-free_energy(a,beta)
                    assert penalty>=lb-1e-10
                    thermal=max(thermal,float(lb-penalty))
                if trial==0:controls.append({'N':N,'rank':rank,'half_filling_delta':float(p[len(p)//2-1]),'filling_checks':len(p)})
    data={'loops':loops,'cubic_saturations':cubes,'sorting_checks':checks,'worst_majorization_violation':worst,'thermal_bound_violation':thermal,'random_controls':controls}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS',len(loops),'sharp loops,',checks,'all-filling comparisons',cubes)
if __name__=='__main__':main()
