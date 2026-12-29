"""Equal-magnitude signed complete graph kinetic identity from maximal real lines."""
import numpy as np,itertools,math,json
from pathlib import Path
from scipy.linalg import null_space
import sympy as sp
rng=np.random.default_rng(1512)
def lines(d):
    if d==2:
        return [sp.Matrix([1,0]),sp.Matrix([sp.Rational(1,2),sp.sqrt(3)/2]),sp.Matrix([-sp.Rational(1,2),sp.sqrt(3)/2])]
    if d==3:
        f=(1+sp.sqrt(5))/2
        return [sp.Matrix(v)/sp.sqrt(1+f*f) for v in [(0,1,f),(0,1,-f),(1,f,0),(1,-f,0),(f,0,1),(f,0,-1)]]
    if d==7:
        # ambient eight-dimensional hyperplane with rational exact line inner products
        return [(sp.eye(8)[:,i]+sp.eye(8)[:,j]-sp.ones(8,1)/4)/sp.sqrt(sp.Rational(3,2)) for i,j in itertools.combinations(range(8),2)]
def golay_lines():
    # binary [23,12,7] Golay cyclic polynomial: 253 weight-7 codewords form S(4,7,23).
    from collections import Counter
    poly=(1<<11)|(1<<9)|(1<<7)|(1<<6)|(1<<5)|(1<<1)|1
    def mul(a):
        w=0
        for k in range(12):
            if a>>k&1:w^=poly<<k
        return w
    words=[mul(i) for i in range(4096)]
    spectrum=Counter(w.bit_count() for w in words)
    assert spectrum=={0:1,7:253,8:506,11:1288,12:1288,15:506,16:253,23:1}
    masks=[w for w in words if w.bit_count()==7]
    blocks=[[i for i in range(23) if w>>i&1] for w in masks]
    subsets=Counter(c for b in blocks for c in itertools.combinations(b,4))
    assert len(subsets)==math.comb(23,4) and set(subsets.values())=={1}
    inter=Counter((a&b).bit_count() for a,b in itertools.combinations(masks,2));assert set(inter)=={1,3}
    b=(-1+3*sp.sqrt(3)/2)/23;c=(-7-sp.sqrt(3))/23
    assert sp.simplify(2*b+23*b*b-sp.Rational(1,4))==0
    assert sp.simplify(14*c+23*c*c+2)==0
    assert sp.simplify(c+7*b+23*b*c+sp.Rational(1,2))==0
    U=np.array([(np.eye(23)[i]+float(b))*2/np.sqrt(5) for i in range(23)]+[(np.array([1 if i in z else 0 for i in range(23)])+float(c))/np.sqrt(5) for z in blocks])
    assert np.max(abs((U@U.T)**2-(.96*np.eye(276)+.04)))<1e-13
    return U,dict(golay_weights=dict(spectrum),witt_blocks=len(blocks),four_subsets=len(subsets),block_intersections=dict(inter))
def main(d):
    extra={}
    if d==23:
        U,extra=golay_lines();N=len(U);ct=math.comb(N,2)
    else:
        vs=lines(d);N=len(vs);ct=0
        for i,j in itertools.combinations(range(N),2):
            assert sp.simplify((vs[i].dot(vs[j]))**2-sp.Rational(1,d+2))==0
            ct+=1
        U=np.array([np.array(v,dtype=float).ravel() for v in vs])
    assert N==d*(d+1)//2
    if d==7:U=U@null_space(np.ones((1,8)))
    PP=np.einsum('ai,aj->aij',U,U)
    err=float(np.max(abs(PP.sum(axis=0)-N/d*np.eye(d))));assert err<1e-12
    a=.5;G0=(1-a*N/(d*(N+1)))*np.eye(d);G=np.concatenate([G0[None,:,:],G0[None,:,:]+a*PP]);assert min(np.linalg.eigvalsh(G).ravel())>0
    assert np.max(abs(G.mean(axis=0)-np.eye(d)))<1e-12
    # signed edges: star negative, satellite clique positive, one magnitude
    W=np.ones((N+1,N+1));np.fill_diagonal(W,0);W[0,1:]=W[1:,0]=-1
    LA=np.diag(W.sum(axis=1))-W;ev=np.linalg.eigvalsh(LA)
    target=np.r_[-(N+1),0,np.full(N-1,N-1)]
    assert max(abs(ev-target))<1e-12
    maxerr=0;phaseerrs=[]
    for t in range(100):
        P=rng.normal(size=(d,d));P=(P+P.T)/2
        phi=a*np.einsum('aij,ij->a',PP,P)
        phi0=np.r_[0,phi]
        native=2/(a*a*(d*d-1))*phi0@LA@phi0
        dw=np.trace(P@P)-np.trace(P)**2/(d-1)
        maxerr=max(maxerr,abs(native-dw))
        assert abs(native-dw)<1e-9
        # actual bounded single-flag Hamiltonian at uniform probability:
        # H = c*(N+1)*LA, expectation at small phases = signed Dirichlet energy + O(phi^4)
        eps=.0005;z=np.exp(1j*eps*phi0)/np.sqrt(N+1)
        H=2*(N+1)/(a*a*(d*d-1))*LA
        res=float(abs(np.vdot(z,H@z).real/eps**2-dw));phaseerrs.append(res)
        assert res<1e-4
    return dict(d=d,N=N,flags=N+1,edges=N*(N+1)//2,exact_pair_checks=ct,tight_frame_error=err,min_metric_eig=float(min(np.linalg.eigvalsh(G).ravel())),kinetic_error=maxerr,max_finite_phase_error=max(phaseerrs),signed_laplacian_spectrum=ev.tolist(),**extra)
out=[main(d) for d in [2,3,7,23]]
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
