"""Exact fixed-activity quantum swap response: scalar mass attraction from a clock budget."""
import numpy as np
from itertools import combinations,product
from pathlib import Path
import json
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh

def graph(n,edges):
    L=np.zeros((n,n))
    for x,y,w in edges:
        L[x,x]+=w;L[y,y]+=w;L[x,y]-=w;L[y,x]-=w
    return L

def cube(L):
    pts=list(product(range(L),repeat=3));ix={x:i for i,x in enumerate(pts)}
    E=set()
    for x in pts:
        for k in range(3):
            y=tuple((a+(j==k))%L for j,a in enumerate(x))
            E.add(tuple(sorted((ix[x],ix[y]))))
    return pts,[(i,j,1.) for i,j in sorted(E)]

def sector(n,k,edges):
    S=list(combinations(range(n),k));ix={s:i for i,s in enumerate(S)}
    Z=np.zeros((len(S),n));r=[];c=[];v=[]
    for i,s in enumerate(S):
        Z[i,list(s)]=1
        for x,y,w in edges:
            if Z[i,x]==Z[i,y]:continue
            t=set(s);t.symmetric_difference_update((x,y));j=ix[tuple(sorted(t))]
            r += [i,i];c += [i,j];v += [w,-w]
    return coo_matrix((v,(r,c)),shape=(len(S),len(S))).tocsr(),Z

def ccoef(n,k):return k*(n-k)/(n*(n-1))
def dcoef(n,k):return k*(n-k)*(n-2*k)/(n*(n-1)*(n-2))
def test(n,k,edges,seed):
    L=graph(n,edges);G=np.linalg.pinv(L,hermitian=True)
    H,Z=sector(n,k,edges);N=len(Z);p=k/n
    T=(Z-p)/np.sqrt(N);P=np.eye(n)-np.ones((n,n))/n
    c=ccoef(n,k);d=dcoef(n,k)
    e1=np.max(abs(H@T-T@L));e2=np.max(abs(T.T@T-c*P))
    assert e1<1e-12 and e2<1e-12
    rng=np.random.default_rng(seed);m=rng.normal(size=n);m-=m.mean()
    a=G@m;V=Z@m
    src=V/np.sqrt(N);w=T@a
    assert np.linalg.norm(H@w-src)<1e-10
    E2=-src@w;E3=w@(V*w)
    pred2=-c*m@a;pred3=d*np.sum(m*a*a)
    assert abs(E2-pred2)<1e-10 and abs(E3-pred3)<1e-10
    # Direct ED check of second and third coefficients. Use opposite fields.
    H=H.toarray();rows=[]
    for e in (0.01,0.005,0.0025):
        ep=eigh(H+e*np.diag(V),subset_by_index=[0,0],eigvals_only=True)[0]
        em=eigh(H-e*np.diag(V),subset_by_index=[0,0],eigvals_only=True)[0]
        E2fd=(ep+em)/(2*e*e);E3fd=(ep-em)/(2*e**3)
        rows.append(dict(epsilon=e,second=float(E2fd),third=float(E3fd)))
        assert abs(E2fd-E2)<0.01 and abs(E3fd-E3)<0.01
    # Actual dynamical source sector: all matrix element spectral weight on one-body graph Laplacian.
    la,U=np.linalg.eigh(L)
    for j in range(1,n):
        v=T@U[:,j];assert np.linalg.norm(H@v-la[j]*v)<1e-10
    # Uniform positive sources: free budget minimizer is all inactive, energy zero.
    return dict(vertices=n,budget=k,states=N,commutator_error=float(e1),gram_error=float(e2),second=float(E2),third=float(E3),central_c=c,central_d=d,graph_gap=float(la[1]),response=rows)

def physical_sources():
    # Prior ternary Gaussian-Pascal and signed tetrahedral light comparators; derive here directly.
    ws=[[],[12,12],[40,52,52,40]]
    masses=[float(np.linalg.svd(np.eye(len(w)+1)+np.diag(np.sqrt(w),-1) if w else np.eye(1),compute_uv=False)[-1]) for w in ws]
    # Use a weighted ring with n=8 and k=4. Full clock Hilbert, carrier energy eigenvalues enter as onsite operators n_x H_x.
    n=8;k=4;edges=[(i,(i+1)%n,1.) for i in range(n)]
    H,Z=sector(n,k,edges);H=H.toarray();G=np.linalg.pinv(graph(n,edges),hermitian=True);c=ccoef(n,k)
    rows=[]
    for x,y in ((0,1),(0,2),(0,3)):
      for a,b in ((masses[0],masses[1]),(masses[1],masses[2]),(masses[0],masses[2])):
        # use exact second coefficient (not subtract nearly equal tiny ED energies)
        ma=np.zeros(n);mb=np.zeros(n);ma[x]=a;mb[y]=b
        interaction=-c*((ma+mb)@G@(ma+mb)-ma@G@ma-mb@G@mb)
        pred=-2*c*a*b*G[x,y];assert abs(interaction-pred)<1e-15
        rows.append(dict(separation=y-x,masses=[a,b],pair_coefficient=float(interaction),normalized_weight=float(pred/(a*b))))
    return dict(masses=masses,rows=rows)

def green():
    # Zero-mean Green function on periodic cubic graph. At fixed r and L->infinity it tends to lattice Coulomb.
    rows=[]
    for L in (16,32,64,128):
        k=2*np.pi*np.arange(L)/L;den=2*(3-np.cos(k[:,None,None])-np.cos(k[None,:,None])-np.cos(k[None,None,:]))
        den[0,0,0]=np.inf;G=np.fft.ifftn(1/den).real
        # On a finite torus, constant-offset correction by infinite-volume G(0) from standard Watson integral is not assumed.
        # Local force coefficient G(r)-G(r+1) robust to additive constant; compare 4pi*r*(r+1)*difference to 1.
        sep=[r for r in (1,2,4,8,12,16) if r+1<L//2]
        rows.append(dict(L=L,zero_mode=float(G.mean()),origin=float(G[0,0,0]),force=[dict(r=r,green=float(G[r,0,0]),normalized_shell_force=float(4*np.pi*r*(r+1)*(G[r,0,0]-G[r+1,0,0]))) for r in sep],min_green=float(G.min()),gap=float(2*(1-np.cos(2*np.pi/L)))))
        assert abs(G.mean())<1e-12
    return rows

def main():
    rows=[]
    for n in (4,6,8,10):
        edges=[(i,(i+1)%n,1.+(i%3)/4)for i in range(n)]+[(0,n//2,.7)]
        for k in sorted({1,n//2,n-1}):rows.append(test(n,k,edges,333+n+k))
    pts,E=cube(2)
    rows.append(test(len(pts),4,E,42))
    z=dict(exact_full_quantum=rows,prior_mass_sources=physical_sources(),periodic_coulomb=green(),scope='Static weak sources, fixed activity count, full quantum exclusion swap. No imposed scalar potential; mass conditioning supplied, host graph and clock rate/sector supplied. Quadratic dynamic pole, not Einstein graviton.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2)+'\n')
    print('PASS',len(rows),'quantum sector checks; fixed clock budget and exact third-order source response')
if __name__=='__main__':main()
