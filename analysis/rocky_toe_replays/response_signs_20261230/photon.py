"""Charge-one Villain-Higgs unwrapping and finite-coupling clustering certificate.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
Requires numpy. Finite-volume sums are cut off, not claimed exact.
"""
import numpy as np
import itertools as it
import json
from math import pi, exp, log

def ladder(n):
    # n plaquettes in a 2D open strip (or embedded in the 4D lattice).
    edges=[((i,j),(i+1,j)) for i in range(n) for j in range(2)]
    edges += [((i,0),(i,1)) for i in range(n+1)]
    ix={e:i for i,e in enumerate(edges)}
    D=np.zeros((n,len(edges)))
    for i in range(n):
        for a,b in [((i,0),(i+1,0)),((i+1,0),(i+1,1)),
                    ((i+1,1),(i,1)),((i,1),(i,0))]:
            if (a,b) in ix: D[i,ix[a,b]]=1
            else: D[i,ix[b,a]]=-1
    return D

def exact_gaussian_integer(D,beta,kappa,m):
    P,E=D.shape
    A=kappa*np.eye(E)+beta*D.T@D
    B=np.linalg.inv(np.eye(P)+beta/kappa*D@D.T)
    G=D@np.linalg.solve(A,D.T)
    K=beta*B
    ns=np.array(list(it.product(range(-m,m+1), repeat=P)),dtype=float)
    logp=-2*pi*pi*np.einsum('ni,ij,nj->n',ns,K,ns)
    w=np.exp(logp-logp.max());w/=w.sum()
    covn=(ns.T*w)@ns
    covF=G+4*pi*pi*B@covn@B
    # Wilson loop around the whole strip, oriented equally.
    j=D.T@np.ones(P); mu=-2*pi*beta*np.linalg.solve(A,D.T)
    wloop=np.exp(-j@np.linalg.solve(A,j)/2)*np.dot(w,np.cos(ns@(mu.T@j)))
    lower=np.exp(-j@j/(2*kappa))
    # Moment identity from direct differentiation: precise covariance PSD upper.
    err=float(np.max(abs(G-(np.eye(P)-B)/beta)))
    assert err<2e-12
    assert np.linalg.eigvalsh(np.eye(P)/beta-covF).min()>-1e-10
    assert wloop>=lower-1e-12
    return dict(cov_n=covn,cov_F=covF,W=float(wloop),lower=float(lower),error=err,
                partition_ratio=float(np.exp(logp-logp.max()).sum()))

def theorem_bound(beta,kappa,mu=log(2)):
    # Worst-case 4D cubical plaquette weighted row norm of DD^T.
    lam=4+20*np.exp(mu)
    q=lam*beta/kappa
    assert q<1
    a=4*pi*pi*beta/(1+24*beta/kappa)
    z=np.exp(-a/2)
    V=.25+4*z/(1-z)**3 # uniform conditional variance
    c=4*pi*pi*beta*V*q/(1-q)
    assert c<1
    Fbound=q/(beta*(1-q))+4*pi*pi*V/((1-q)**2*(1-c))
    return dict(beta=beta,kappa=kappa,weighted_neumann=q,amin=a,variance_bound=V,
                weighted_dobrushin=c,covariance_row_bound=Fbound,
                monopole_path_factor=14*np.exp(-pi*pi*beta/7),
                elementary_monopole_bound=2*np.exp(-pi*pi*beta/3),
                Wilson_per_link_lower=np.exp(-1/(2*kappa)))

def uniform_variance_check():
    # Verify exact conditional derivative d mean/d theta = a Var.
    largest_ratio=0.;deriv_err=0.; count=0
    for a in [.2,.5,1,2,4,8,20,40,80]:
        z=np.exp(-a/2); bound=.25+4*z/(1-z)**3
        n=np.arange(-60,61,dtype=float)
        def moments(theta):
            p=np.exp(-a/2*(n-theta)**2);p/=p.sum()
            m=p@n;return m,p@(n-m)**2
        for t in np.linspace(0.,.5,101):
            m,v=moments(t)
            largest_ratio=max(largest_ratio,v/bound)
            de=abs((moments(t+1e-6)[0]-moments(t-1e-6)[0])/2e-6-a*v)
            deriv_err=max(deriv_err,de);count+=1
            assert v <= bound+1e-12
    return dict(checks=count,max_ratio=largest_ratio,derivative_residual=deriv_err)

def main():
    certs=[theorem_bound(beta,1000*beta**2) for beta in (2.,2.5,3.,4.,6.,10.,20.)]
    assert max(v['weighted_dobrushin'] for v in certs)<.45
    # Exact finite-cutoff n sums on path of coupled plaquettes;
    # includes nontrivial n fluctuations at lower beta and proven gapped regime.
    rows=[];maxerr=0.;weighted_tests=0
    D=ladder(5)
    graph_dist=np.abs(np.arange(5)[:,None]-np.arange(5)[None,:])
    for beta,kappa in [(0.2,.5),(.2,4.),(.5,2.),(.5,10.),(1.,2.),(1.,100.),
                       (2.,5.),(2.,4000.),(3.,9000.),(6.,36000.)]:
        v=exact_gaussian_integer(D,beta,kappa,3)
        v2=exact_gaussian_integer(D,beta,kappa,4)
        diff=float(np.max(abs(v['cov_F']-v2['cov_F'])))
        maxerr=max(maxerr,diff,abs(v['W']-v2['W']))
        # Record actual signals and contrast with theorem's pessimistic bound.
        row=dict(beta=beta,kappa=kappa,cutoff_cov_diff=diff,
                 FW=float(v2['cov_F'][0,0]),F_far=float(v2['cov_F'][0,-1]),
                 W=v2['W'],perimeter_lower=v2['lower'],
                 nv=float(v2['cov_n'][0,0]))
        if beta>=2 and kappa>=1000*beta**2:
            b=theorem_bound(beta,kappa)
            weighted=float(np.max(np.sum(np.abs(v2['cov_F'])*2.**graph_dist,axis=1)))
            assert weighted<=b['covariance_row_bound']+1e-10
            row['weighted_cov_norm']=weighted
            weighted_tests+=1
        rows.append(row)
    # A deterministic random algebraic check of each Schur complement identity
    # on explicit small cubic 4D open cells.
    # 4D unit hypercube: enumerate vertices, edges and every square face.
    vertices=list(it.product(range(2),repeat=4))
    edges=[]
    for u in vertices:
        for a in range(4):
            if u[a]==0:
                v=list(u);v[a]=1;edges.append((u,tuple(v)))
    ix={e:i for i,e in enumerate(edges)}
    faces=[]
    for u in vertices:
        for a,b in it.combinations(range(4),2):
            if u[a] or u[b]: continue
            v=list(u);v[a]=1;v=tuple(v)
            w=list(u);w[b]=1;w=tuple(w)
            t=list(v);t[b]=1;t=tuple(t)
            r=np.zeros(len(edges))
            r[ix[u,v]]=1;r[ix[v,t]]=1;r[ix[w,t]]=-1;r[ix[u,w]]=-1
            faces.append(r)
    D4=np.array(faces)
    assert D4.shape==(24,32)
    L=D4@D4.T
    assert np.max(np.sum(np.abs(L),axis=1))<=24
    assert np.max(np.sum(np.abs(L)*np.where(np.eye(len(L)),1,2),axis=1))<=44
    rng=np.random.default_rng(88217);schur=0.;schur_checks=0
    for beta,kappa in [(0.3,.2),(1.,5.),(2.,4000.),(6.,36000.)]:
        A=kappa*np.eye(32)+beta*D4.T@D4
        B=np.linalg.inv(np.eye(24)+beta/kappa*L)
        for _ in range(20):
            n=rng.integers(-2,3,24)
            x=rng.normal(size=32); m=-2*pi*beta*np.linalg.solve(A,D4.T@n)
            F=D4@x+2*pi*n
            lhs=kappa/2*(x@x)+beta/2*(F@F)
            rhs=(x-m)@A@(x-m)/2+2*pi*pi*beta*n@B@n
            schur=max(schur,float(abs(lhs-rhs)/max(1,abs(lhs))))
            schur_checks+=1
    assert schur<1e-12
    print(json.dumps(dict(certs=certs,variance=uniform_variance_check(),
                     ladder=rows,cutoff_max_error=maxerr,weighted_checks=weighted_tests,
                     schur_checks=schur_checks,schur_rel_residual=schur,
                     hypercube_max_abs_row=float(np.max(np.sum(abs(L),axis=1)))),indent=2))

if __name__=='__main__':main()
