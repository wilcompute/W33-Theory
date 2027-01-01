"""O(d)-invariant swap/contraction parent; exact real phase selection in triangles."""
from pathlib import Path
import itertools as it, math,json
from fractions import Fraction as F
import numpy as np
R=np.random.default_rng(83041)
def kron(xs):
    a=np.ones((1,1))
    for x in xs:a=np.kron(a,x)
    return a
I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=np.array([[0,-1j],[1j,0]])
def pair(d,l):
    S=np.zeros((d*d,d*d))
    for i,j in it.product(range(d),repeat=2):S[i*d+j,j*d+i]=1
    w=np.eye(d).ravel();Q=np.outer(w,w)
    return ((1-l)*S+(1+l)*Q)/2
def H_y(n,edges,l):
    # diagonal Y-eigenbasis: adjacent opposite signs swap amplitude 1.
    H=np.zeros((2**n,2**n))
    for s in range(2**n):
        diag=0.
        for i,j in edges:
            different=((s>>i)^(s>>j))&1
            diag+=(1-l*(1-2*different))/2
            if different:H[s,s^(1<<i)^(1<<j)]+=1
        H[s,s]+=diag
    return H
def H_real(n,edges,l):
    H=np.zeros((2**n,2**n),complex)
    for i,j in edges:
        for P,c in [(I,.5),(X,.5),(Y,-l/2),(Z,.5)]:
            H+=c*kron([P if k in (i,j) else I for k in range(n)])
    assert np.max(abs(H.imag))==0
    return H.real
def complete_test():
    rows=[]
    for n in range(2,9):
        edges=list(it.combinations(range(n),2))
        jmin=F(n%2,2);jmax=F(n,2);lc=1/(jmin+jmax)
        for l in [.15,.35,.5,.7,.9]:
            H=H_y(n,edges,l);eig=np.linalg.eigvalsh(H)
            spec=[]
            off=len(edges)/2-n*(2-l)/4
            for jj in range(n%2,n+1,2):
                j=jj/2;k=(n-jj)//2
                mult=math.comb(n,k)-(math.comb(n,k-1) if k else 0)
                for mm in range(-jj,jj+1,2):
                    m=mm/2;spec.extend([off+j*(j+1)-(1+l)*m*m]*mult)
            err=np.max(abs(eig-np.sort(spec)));assert err<1e-10
            E0=len(edges)*(1-l)/2
            ground=int(sum(abs(eig-eig[0])<1e-9))
            if l>float(lc)+1e-8:assert ground==2 and abs(eig[0]-E0)<1e-9
            if l<float(lc)-1e-8:assert eig[0]<E0-1e-8
            rows.append(dict(n=n,lambda_=l,critical=str(lc),ground_energy=float(eig[0]),aligned_energy=E0,ground_dimension=ground,spectrum_residual=float(err)))
    v=np.array([[1,1],[1j,-1j]])/np.sqrt(2)
    for l in [.4,.6,.9]:
        E=list(it.combinations(range(3),2));real=H_real(3,E,l)
        V=kron([v]*3);y=V.conj().T@real@V
        assert np.max(abs(y-H_y(3,E,l)))<1e-12
    return rows
def local_test():
    rows=[]
    for T in range(1,5):
        # chain of corner-sharing triangles: vertices (2t,2t+1,2t+2)
        n=2*T+1;tri=[(2*t,2*t+1,2*t+2) for t in range(T)]
        E=[e for V in tri for e in it.combinations(V,2)]
        for l in [.51,.6,.75,.95]:
            H=H_y(n,E,l);E0=len(E)*(1-l)/2;delta=2*l-1;M=2*(1+l)
            eig=np.linalg.eigvalsh(H)-E0
            assert max(abs(eig[:2]))<1e-9 and eig[2]>=delta-1e-9
            C=np.array([sum(len({(s>>i)&1 for i in V})>1 for V in tri) for s in range(2**n)])
            counts=np.bincount(C,minlength=T+1)
            assert np.array_equal(counts,[2*math.comb(T,j)*3**j for j in range(T+1)])
            vv=np.sort(C)
            assert np.min(eig-delta*vv)>-1e-9 and np.min(M*vv-eig)>-1e-9
            table=[]
            for beta in [.5,1,2,4,8]:
                p=2/np.exp(-beta*eig).sum()
                a=(1+3*np.exp(-beta*delta))**(-T);b=(1+3*np.exp(-beta*M))**(-T)
                assert a-1e-10<=p<=b+1e-10
                table.append(dict(beta=beta,lower=float(a),actual=float(p),upper=float(b)))
            rows.append(dict(triangles=T,vertices=n,lambda_=l,gap_lower=delta,gap=float(eig[2]),therm=table))
    return rows
def graph_test():
    graphs={}
    for n in [4,6,8,10]:
        graphs['ring'+str(n)]=(n,[(i,(i+1)%n) for i in range(n)])
    # Heawood incidence graph Fano difference-set model.
    graphs['Heawood']=(14,[(i,7+((i+d)%7)) for i in range(7) for d in [0,1,3]])
    graphs['tetrahedron']=(4,list(it.combinations(range(4),2)))
    graphs['Csaszar_K7']=(7,list(it.combinations(range(7),2)))
    out=[]
    for name,(n,E) in graphs.items():
        A=np.zeros((n,n))
        for i,j in E:A[i,j]+=1;A[j,i]+=1
        D=np.diag(A.sum(1))
        for l in [.4,.6,.9]:
            z=np.linalg.eigvalsh(A+l*D)
            if n<=10:
                H=H_y(n,E,l);idx=[1<<i for i in range(n)];B=H[np.ix_(idx,idx)]-len(E)*(1-l)/2*np.eye(n)
                assert np.max(abs(B-(A+l*D)))<1e-10
            out.append(dict(graph=name,n=n,lambda_=l,min_magnon_relative_energy=float(z[0])))
    return out
def hartree_tests():
    cases=[]
    for d in [2,4,6,8]:
        for l in [.25,.5,.9,1.,1.2,2.]:
            O=np.linalg.qr(R.normal(size=(d,d)))[0]
            B=O@np.kron(np.eye(d//2),np.array([[0,1],[-1,0]]))@O.T
            full=(np.eye(d)+1j*B)/d
            z=(O[:,0]+1j*O[:,1])/np.sqrt(2);pure=np.outer(z,z.conj())
            def energy(s):
                x=np.sum(s.real**2);y=np.sum(s.imag**2);e=x-l*y
                h=pair(d,l);assert abs(np.trace(h@np.kron(s,s)).real-e)<1e-10
                assert y<=x+1e-10 and x+y<=1+1e-10
                return float(e)
            f,p=energy(full),energy(pure);bound=(1-l)/d if l<=1 else (1-l)/2
            assert abs(min(f,p)-bound)<1e-10
            for _ in range(20):
                T=R.normal(size=(d,d))+1j*R.normal(size=(d,d));s=T@T.conj().T;s/=np.trace(s)
                assert energy(s)>=bound-1e-10
            cases.append(dict(d=d,lambda_=l,exact_Hartree_min=bound,full_frame_energy=f,pure_plane_energy=p))
    return cases
def main():
    h=pair(2,.7);O=np.linalg.qr(R.normal(size=(2,2)))[0];V=np.kron(O,O)
    assert np.max(abs(V@h@V.T-h))<1e-12
    assert np.max(abs(h-(np.kron(I,I)+np.kron(X,X)+np.kron(Z,Z)-.7*np.kron(Y,Y))/2))<1e-12
    return dict(complete_spectra=complete_test(),triangle_cactus=local_test(),magnon_graphs=graph_test(),meanfield=hartree_tests())
if __name__=='__main__':
    x=main();Path(__file__).with_suffix('.json').write_text(json.dumps(x,indent=2)+'\n')
    print('PASS',[len(v) for v in x.values()])
