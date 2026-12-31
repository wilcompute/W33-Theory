import json, math
from itertools import combinations, product
import numpy as np

def symbol(L):
    dirs=list(combinations(range(4),2))
    x=np.exp(2j*np.pi*np.arange(L)/L)-1
    grid=np.meshgrid(x,x,x,x,indexing='ij',sparse=True)
    d=np.zeros((L,L,L,L,6,4),complex)
    for a,(i,j) in enumerate(dirs):
        d[...,a,j]=grid[i]
        d[...,a,i]=-grid[j]
    lam=sum(abs(a)**2 for a in grid)
    safe=np.where(lam==0,1,lam)
    P=np.eye(6)-np.einsum('...pi,...qi->...pq',d,d.conj())/safe[...,None,None]
    return P
def kernel(L):
    P=symbol(L)
    Kc=np.fft.ifftn(P,axes=(0,1,2,3))
    assert np.max(abs(Kc.imag))<1e-13
    K=Kc.real
    origin=(0,)*4
    h=np.diag(K[origin]).copy()
    assert np.allclose(h,.5+.5/L**4)
    row_l1=abs(K).sum(axis=(0,1,2,3,5))-h
    row_l2=(K*K).sum(axis=(0,1,2,3,5))-h*h
    assert np.allclose(row_l2,h-h*h)
    A=K.copy()
    for i in range(6):A[origin+(i,i)]=0
    amax=float(abs(A).max())
    out={'offdiagonal_abs_row_sum':float(row_l1[0]),'offdiagonal_squared_row_sum':float(row_l2[0]),
         'max_offdiag':amax,'self_overlap':float(h[0]),'r':{}}
    for beta in (1,4,8):
        g=4*np.pi**2*beta
        diag=4*(2*np.sinh(g*A/2)**2).sum(axis=(0,1,2,3,5))-4
        nonlin=-4*(np.sinh(g*A)-g*A)
        B=np.fft.fftn(nonlin,axes=(0,1,2,3))-4*g*(P-np.diag(h))+np.diag(diag)
        # Exact Taylor coefficient of Cov(Ps).
        B=np.matmul(P,np.matmul(B,P))
        k1=(1,0,0,0); k2=(1,1,0,0)
        def val(k):
            return list(map(float,np.linalg.eigvalsh(B[k])[:]))
        bnorm=float(abs(np.linalg.eigvalsh(B.reshape(-1,6,6))).max())
        # |cosh gx -1| <= [cosh(g amax)-1] x²/amax²,
        # |sinh gx - gx| <= [sinh(g amax)-g amax] x²/amax².
        bound=4+4*g*max(h.max(),1-h.min())+4*max(row_l2)*(np.cosh(g*amax)-1+np.sinh(g*amax)-g*amax)/amax**2
        assert bnorm<bound*(1+1e-12)
        z=math.exp(-g*h[0]/2)
        out['r'][beta]={'coefficient_norm':bnorm,'uniform_projection_bound_for_this_amax':float(bound),
                      'physical_activity':z,'ratio_bound_second_term_to_2z':float(z*bnorm/2),
                      'first_momentum_coeff_eigenvalues':val(k1),'second_momentum_coeff_eigenvalues':val(k2)}
    return out
def tiny(beta=0.4):
    G=np.array([[.5,.125,-.05],[.125,.5,.15],[-.05,.15,.5]])
    g=4*np.pi**2*beta; A=G-np.diag(np.diag(G))
    B=-4*np.sinh(g*A)+np.diag(4*((np.cosh(g*A)-1).sum(axis=1)-1))
    S=np.array(list(product((-1,0,1),repeat=3)))
    C=[]
    for z in (1e-3,1e-4,1e-5,1e-6):
        w=z**np.count_nonzero(S,axis=1)*np.exp(-g/2*np.einsum('ni,ij,nj->n',S,A,S))
        w/=w.sum()
        approx=((S.T*w)@S-2*z*np.eye(3))/z**2
        C.append(float(np.max(abs(approx-B))))
    assert C[-1]<1e-3 and C[-1]<C[0]
    return C
def star(L=6):
    # anchor positive axis-0 links on a 3-spaced grid; stars have no shared plaquettes.
    seen=set();num=0
    for x in product(range(0,L,3),repeat=4):
        S=set()
        for j in (1,2,3):
            y=list(x); y[j]=(y[j]-1)%L
            S.add((x,(0,j)));S.add((tuple(y),(0,j)))
        assert len(S)==6 and not S&seen
        seen.update(S);num+=1
    # on Fourier symbols P D=0 -> each individual star pure gauge.
    P=symbol(L)
    x=np.exp(2j*np.pi*np.arange(L)/L)-1
    v=np.zeros((L,L,L,L,6),complex)
    for j in (1,2,3):
        v[...,j-1]=-x.reshape([L if k==j else 1 for k in range(4)])
    assert np.max(abs(np.einsum('...ij,...j->...i',P,v)))<1e-12
    return {'disjoint_stars':num,'log_gauge_multiplicity_lower':num*math.log(3)}
out={'tiny_second_order_check_errors':tiny(),'gauge_stars':star(),
     'torus':{L:kernel(L) for L in (4,6,8,12,16,24)}}
print(json.dumps(out,indent=2))
