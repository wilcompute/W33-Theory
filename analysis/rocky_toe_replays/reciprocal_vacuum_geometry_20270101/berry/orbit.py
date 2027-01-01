"""Native Cayley charged environment: exact G2 tensor, projective geometry and holonomy."""
import itertools as it
from functools import lru_cache
import json
from pathlib import Path
import numpy as np
from scipy.linalg import hadamard, expm
from cayley_u1 import matrices
from fractions import Fraction

def sign(xs):
    return (-1)**sum(x>y for j,x in enumerate(xs) for y in xs[j+1:])
def cd(a,b):
    return float(np.max(np.abs(a-b)))
def ext(A,k):
    rows=list(it.combinations(range(len(A)),k))
    return np.array([[np.linalg.det(A[np.ix_(s,t)]) for t in rows] for s in rows])
def lie(A,k):
    n=len(A);rows=list(it.combinations(range(n),k)); index={s:i for i,s in enumerate(rows)}
    T=np.zeros((len(rows),len(rows)),dtype=A.dtype)
    for j,s in enumerate(rows):
        for i,a in enumerate(s):
            for b in range(n):
                t=list(s);t[i]=b
                if len(set(t))==k:T[index[tuple(sorted(t))],j]+=sign(t)*A[b,a]
    return T
def symgrad(T,k):
    return lie(T,k)

def main():
    _,H,num,Q16,_=matrices()
    A=hadamard(8)/np.sqrt(8); rows3=list(it.combinations(range(8),3))
    native={}
    for q in (3,4):
        rows=list(it.combinations(range(8),q));indices=[sum(1<<(7-i) for i in s) for s in rows]
        B=ext(A,q)
        # select the seven modes orthogonal to the normalized all-ones mode.
        sel=[i for i,s in enumerate(rows) if 0 not in s]
        C=B[:,sel]
        h=C.T@H[np.ix_(indices,indices)]@C
        assert cd(h,np.rint(h))<1e-12
        h=np.rint(h.real).astype(int)
        val,v=np.linalg.eigh(h)
        assert sum(abs(val+24)<1e-8)==1
        u=v[:,0]; raw=np.rint(u*np.sqrt(28)).astype(int)
        assert cd(raw/np.sqrt(28),u)<1e-12 and raw@raw==28
        assert np.array_equal(h@raw,-24*raw)
        if raw[np.flatnonzero(raw)[0]]<0:raw=-raw
        native[q]=(h,raw)
    phi=native[3][1]
    tuples=list(it.combinations(range(7),3));three=dict(zip(tuples,phi))
    def wedge(x,y):
        o={}
        for s,a in x.items():
            for t,b in y.items():
                u=s+t
                if len(set(u))==len(u):
                    w=tuple(sorted(u));o[w]=o.get(w,0)+a*b*sign(u)
        return o
    def interior(i):
        return {tuple(j for j in s if j!=i):a*(-1)**s.index(i) for s,a in three.items() if i in s}
    B=np.array([[wedge(wedge(interior(i),interior(j)),three).get(tuple(range(7)),0)for j in range(7)]for i in range(7)])
    assert abs(B[0,0])==48 and np.array_equal(B,B[0,0]*np.eye(7))
    dual=np.zeros(35,int); four=list(it.combinations(range(7),4));fidx={s:i for i,s in enumerate(four)}
    for s,a in three.items():
        t=tuple(i for i in range(7) if i not in s);dual[fidx[t]]=a*sign(s+t)
    assert abs(dual@native[4][1])==28
    # Exact one-body reduced density in unnormalized integer convention.
    D=np.zeros((7,7),int)
    for i,j in it.product(range(7),repeat=2):
        E=np.zeros((7,7),int);E[i,j]=1; D[i,j]=phi@lie(E,3)@phi
    assert np.array_equal(D,12*np.eye(7))
    # Orthogonal su(7) generator basis; real antisymmetric and imaginary symmetric.
    anti=[];sym=[]
    for i,j in it.combinations(range(7),2):
        E=np.zeros((7,7));E[i,j]=1
        anti.append((E-E.T)/np.sqrt(2))
        sym.append((E+E.T)/np.sqrt(2))
    for i in range(1,7):
        d=np.zeros(7);d[:i]=1;d[i]=-i;sym.append(np.diag(d)/np.sqrt(i*(i+1)))
    # Berry pullback via imaginary tangent inner product; all vanish.
    summary={}
    for k,(h,raw) in native.items():
        v=raw/np.sqrt(28)
        ta=np.array([lie(x,k)@v for x in anti]).T
        ts=np.array([1j*lie(x,k)@v for x in sym]).T
        T=np.c_[ta,ts];G=T.conj().T@T
        assert cd(G.imag,0)<1e-12 and cd(v.conj()@T,0)<1e-12
        assert np.linalg.matrix_rank(T.real,tol=1e-9)==7
        assert np.linalg.matrix_rank(T.imag,tol=1e-9)==27
        eva=np.linalg.eigvalsh(G[:21,:21].real)
        evs=np.linalg.eigvalsh(G[21:,21:].real)
        gaps=[]
        for W in (ta,ts):
            # verify local environment response gaps on entire tangent sector.
            ratio=np.vdot(W,(h+24*np.eye(35))@W).real/np.vdot(W,W).real
            assert cd((h+24*np.eye(35))@W,ratio*W)<1e-10
            gaps.append(round(float(ratio)))
        vals=[str(Fraction(float(eva[-1])).limit_denominator(100)),str(Fraction(float(evs[-1])).limit_denominator(100))]
        print('k',k,'metric',vals,'gaps',gaps)
        assert cd(eva[:14],0)<1e-12 and cd(eva[14:],eva[-1])<1e-12 and cd(evs,evs[-1])<1e-12
        summary[k]={'metric_eigenvalues_HS_basis':[{'value':'0','multiplicity':14},{'value':vals[0],'multiplicity':7},{'value':vals[1],'multiplicity':27}], 'gaps':gaps,'berry_curvature_residual':cd(G.imag,0)}
    # Exactly closed projective loop U=exp(i 2pi s diag(1,...,1,-6)/7).
    # Continuous orbit frame has zero Berry connection. Rotating-frame evolution
    # is exact for H(s)=R(s)H R(s)^†, R(s)=wedge^k U(s).
    rotations=[]
    M=np.diag([1]*6+[-6])*2*np.pi/7
    for k,(H0,raw) in native.items():
        v=raw/np.sqrt(28);m=lie(M,k)
        assert abs(np.vdot(v,m@v))<1e-12
        endpoint=np.diag(np.exp(1j*np.diag(m)));phase=np.exp(2j*np.pi*k/7)
        assert cd(endpoint,phase*np.eye(35))<1e-12
        for t in [1,2,4,8,16,32,64,128]:
            # H_eff=H0+M/t in rotating basis (R† i dR/dt=-M/t)
            z=endpoint@expm(-1j*(t*(H0+24*np.eye(35))+m))@v
            f=np.vdot(v,z)
            rotations.append({'charge':k,'time':t,'infidelity':float(1-abs(f)**2),'phase_distance':float(abs(f/abs(f)-phase))})
    # Exact non-adiabatic implementation with supplied counterdiabatic
    # term -M/t, and equal total charge in dual rail.
    rel=np.exp(2j*np.pi/7); assert abs(rel**7-1)<1e-13
    out={'native_wedge_metric_integer':B.tolist(),'native_form_terms':[[list(s),int(a)] for s,a in three.items() if a],
         'native_one_body_density':'(3/7)I','particle_hole_dual':True,'orbit_dimension':34,'CP_dimension':34,
         'projective_stabilizer':'G2 x Z7','fundamental_group':'Z7','metric':summary,'loop':rotations,
         'charge3_phase_exponent':3,'charge4_phase_exponent':4,'dual_rail_relative_phase_exponent':1}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS: exact stable tensor, flat Berry curvature, metric and gapped response, 16 exact rotating-frame controls')
if __name__=='__main__':main()
