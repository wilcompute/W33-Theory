"""Exact coherent sector communication theorem and independent controls."""
from fractions import Fraction as F
from itertools import product
from math import prod, comb, sqrt
import json
import numpy as np
import sympy as sp

def sector_labels(local):
    return list(product(*[list(range(len(row))) for row in local]))
def words(local):
    return list(product(*[[(r,a) for r,m in enumerate(row) for a in range(m)] for row in local]))
def gram_weight(r,s,eta):
    return prod(eta[i]**abs(a-b) for i,(a,b) in enumerate(zip(r,s)))
def formula(local,allowed,eta,ds):
    return sum(gram_weight(r,s,eta)*prod(local[i][a] for i,a in enumerate(r))*prod(local[i][b] for i,b in enumerate(s))
               for r in allowed for s in allowed)/prod(d*d for d in ds)
def dense_certificate(local,allowed,eta,ds):
    ws=words(local); T=len(ws); sect=[tuple(r for r,a in w) for w in ws]
    valid=[j for j,r in enumerate(sect) if r in allowed]
    # Exact branch dimensions and individual projected-word amplitude.
    dims={r:sect.count(r) for r in allowed}
    # Numeric arbitrary local generalized Weyl matrices on the transmitted half.
    Ts=[sum(a) for a in local]
    max_res=0.; ncheck=0
    codes=list(product(*[list(product(range(t),repeat=2)) for t in Ts]))
    for labels in codes:
        U=np.array([[1.+0j]])
        for t,(a,b) in zip(Ts,labels):
            W=np.zeros((t,t),complex)
            k=np.arange(t); W[(k+a)%t,k]=np.exp(2j*np.pi*b*k/t)
            U=np.kron(U,W)
        # vec(U)/sqrt(T): matrix rows=transmitted, columns=remote.
        B=U/np.sqrt(T)
        amps={}
        for r in allowed:
            row=[j for j,x in enumerate(sect) if x==r]
            P=np.zeros_like(B); P[row]=B[row]
            amps[r]=np.vdot(B,P)
            max_res=max(max_res,float(abs(amps[r]-dims[r]/T)));ncheck+=1
        val=sum(complex(gram_weight(r,s,eta))*amps[r]*amps[s].conjugate() for r in allowed for s in allowed)
        target=sum(gram_weight(r,s,eta)*dims[r]*dims[s] for r in allowed for s in allowed)/T**2
        max_res=max(max_res,float(abs(val-float(target))))
        # On every forbidden source row reset transmitted state to allowed row j0.
        for j in set(range(T))-set(valid):
            Bfail=np.zeros_like(B); Bfail[valid[0]]=B[j]
            max_res=max(max_res,float(abs(np.vdot(B,Bfail))));ncheck+=1
    # Selected correction labels fraction T²/D², exactly.
    assert target*F(T*T,prod(d*d for d in ds))==formula(local,allowed,eta,ds)
    assert max_res<2e-12
    return dict(local=local,allowed=len(allowed),eta=list(map(str,eta)),dimension=T,valid_dimension=len(valid),
                local_targets=ds,fidelity=str(formula(local,allowed,eta,ds)),residual=max_res,checks=ncheck)

def iso(rows,cols,rng):
    X=rng.normal(size=(rows,cols))+1j*rng.normal(size=(rows,cols))
    return np.linalg.qr(X)[0]
def randomized(seed=13155,ncases=64):
    rng=np.random.default_rng(seed); mx=0.; minslack=1.; gramerr=0.
    # 2 fresh qubits, arbitrary initial sender/remote 4 x 4 pure state,
    # coherent signal in {|00>,|01>,|10>}; arbitrary local unitary decoders with environments.
    D=T=4; allowed=[0,1,2]; patterns=[(0,0),(0,1),(1,0)]
    h=6
    for _ in range(ncases):
        shared=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));shared/=np.linalg.norm(shared)
        # encoder on input and sender resource, output allowed signal plus six-dimensional environment
        V=iso(3*h,16,rng).reshape(3,h,4,4)
        initial=np.einsum('aeis,sb->rieab',V,shared) if False else np.einsum('aeis,sb->iabe',V,shared)/2
        # state R=i, signal=a, remote=b, sender environment=e
        A=iso(4,4,rng).reshape(2,2,2,2);B=iso(4,4,rng).reshape(2,2,2,2)
        vals=[]
        for label in allowed:
            sig=np.zeros((4,4,4,h),complex); sig[:,label,:,:]=initial[:,allowed.index(label),:,:]
            sig=sig.reshape(2,2,2,2,2,2,h)
            # R=r,s signal=a,b resource=c,d environment=e
            out=np.einsum('oxac,p y b d,rsabcde->rsopxye',A,B,sig,optimize=True) if False else np.einsum('oxac,pybd,rsabcde->rsopxye',A,B,sig,optimize=True)
            amp=np.einsum('rsrsxye->xye',out)/2
            vals.append(amp.ravel())
        C=np.array(vals)@np.array(vals).conj().T
        eta=[float(rng.uniform()),float(rng.uniform())]
        G=np.array([[float(gram_weight(r,s,eta)) for s in patterns] for r in patterns])
        val=float(np.sum(C*G).real); cap=float(np.sum(G)/16)
        mx=max(mx,float(np.max(np.diag(C).real-1/16)))
        minslack=min(minslack,cap-val);gramerr=max(gramerr,abs(np.trace(C).imag),max(0,-np.linalg.eigvalsh(C)[0]))
        assert val<=cap+1e-12 and np.max(np.diag(C).real)<=1/16+1e-12
    return dict(ncases=ncases,max_diagonal_excess=mx,min_slack=minslack,gram_error=gramerr)

def path_tests():
    checks=0; rows=[]
    for eta in [F(0),F(1,4),F(1,2),F(3,4),F(1)]:
        for n in range(1,11):
            pats=[s for s in product((0,1),repeat=n) if not any(s[i]*s[i+1] for i in range(n-1))]
            direct=sum(eta**sum(a!=b for a,b in zip(s,t)) for s in pats for t in pats)
            # 4-state transfer, pair of independent exclusion replicas
            st=list(product((0,1),repeat=2)); w=[eta**(a!=b) for a,b in st]; v=w[:]
            for _ in range(n-1):
                v=[w[j]*sum(v[i] for i,s in enumerate(st) if all(a*b==0 for a,b in zip(s,t))) for j,t in enumerate(st)]
            assert sum(v)==direct; checks+=1
            if eta==0: assert direct==len(pats)
            if eta==1: assert direct==len(pats)**2
            if n==10: rows.append((str(eta),str(direct),len(pats)))
    x,e=sp.symbols('x e'); Q=sp.Matrix([[1,2*e,1],[1,e,0],[1,0,0]])
    poly=x**3-(1+e)*x**2-(1+e)*x+e
    assert sp.expand(Q.charpoly(x).as_expr()-poly)==0
    phi=(1+sqrt(5))/2
    eig=[max(np.linalg.eigvals(np.array(Q.subs(e,float(t)),float)).real) for t in [0,.25,.5,.75,1]]
    assert abs(eig[0]-phi)<1e-12 and abs(eig[-1]-phi**2)<1e-12
    return dict(exact_checks=checks,rows=rows,matrix_characteristic=str(poly),growth=eig)
def main():
    cases=[]
    for local,ds,budget in [([[1,1],[1,1]],[2,2],1),([[1,2],[1,2]],[3,3],1),([[1,2],[1,1]],[4,3],1),
                            ([[1,1,1],[1,1,1]],[3,3],2),([[1,2,3]],[6],2),([[1,1],[1,1],[1,1]],[2,2,2],1)]:
        allpat=sector_labels(local)
        for eta0 in [F(0),F(1,2),F(1)]:
            allowed=[s for s in allpat if sum(s)<=budget]
            cases.append(dense_certificate(local,allowed,[eta0]*len(local),ds))
    # Exactly-one excitation, no vacuum in allowed support.
    cases.append(dense_certificate([[1,2],[1,2]],[(0,1),(1,0)],[F(2,3),F(2,3)],[3,3]))
    print(json.dumps(dict(cases=cases,total_projector_checks=sum(r["checks"] for r in cases),
                          controls=randomized(),path=path_tests()),indent=2))
if __name__=='__main__':main()
