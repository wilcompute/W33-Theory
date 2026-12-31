"""Finite reference optimization in an exactly number-conserving interface."""
from itertools import product
from math import prod, comb, cos, sin, pi, floor
from collections import Counter
import json
import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh

def compositions(N,n):
    if n==1: return [(N,)]
    return [(a,)+r for a in range(N+1) for r in compositions(N-a,n-1)]
def at_most(N,n):
    return [r[1:] for r in compositions(N,n+1)]
def unit(i,n): return tuple(int(i==j) for j in range(n))
def vecsub(a,b): return tuple(x-y for x,y in zip(a,b))
def vecadd(a,b): return tuple(x+y for x,y in zip(a,b))
def graph(support,patterns,masses=None,G=None):
    m=np.ones(len(patterns)) if masses is None else np.asarray(masses)
    G=np.ones((len(m),len(m))) if G is None else np.asarray(G)
    coeff=Counter()
    for i,r in enumerate(patterns):
        for j,s in enumerate(patterns):
            coeff[vecsub(s,r)]+=m[i]*m[j]*G[i,j]
    lookup={x:i for i,x in enumerate(support)}; rows=[];cols=[];vals=[]
    for i,x in enumerate(support):
        for delta,val in coeff.items():
            if val==0:continue
            y=vecadd(x,delta)
            if y in lookup: rows.append(i);cols.append(lookup[y]);vals.append(val)
    W=coo_matrix((vals,(rows,cols)),shape=(len(support),len(support))).tocsr()
    assert (W-W.T).nnz==0
    return W
def largest(W):
    if W.shape[0]<=3:return float(np.linalg.eigvalsh(W.toarray())[-1])
    return float(eigsh(W,k=1,which='LA',return_eigenvectors=False,tol=1e-12,v0=np.ones(W.shape[0]))[0])
def sine_ref(x,N,n): return prod(sin(pi*(a+1)/(N+n)) for a in x)
def vandermonde_ref(x):
    L=sum(x)+len(x)
    z=np.cumsum([0]+[a+1 for a in x[:-1]])
    return prod(sin(pi*(z[j]-z[i])/L) for i in range(len(x)) for j in range(i+1,len(x)))
def direct_batteries(support,r,m,c,base=None,local_caps=None):
    # actual paired charge registers, explicit sender loss and receiver gain
    n=len(support[0]); R=base or [max(a[i] for a in r) for i in range(n)]
    B=local_caps or [R[i]+max(x[i] for x in support) for i in range(n)]
    fields=[]; checks=0
    for pat in r:
        out={}
        for x,amp in zip(support,c):
            a=tuple(R[i]+x[i] for i in range(n)); b=tuple(B[i]-a[i] for i in range(n))
            a2=vecsub(a,pat); b2=vecadd(b,pat)
            assert min(a2)>=0 and min(b)>=0
            assert all(a[i]==a2[i]+pat[i] and b2[i]==b[i]+pat[i] and a2[i]+b2[i]==B[i] for i in range(n))
            assert (a2,b2) not in out
            out[a2,b2]=amp; checks+=1
        fields.append(out)
    GR=np.array([[sum(np.conjugate(v)*fields[j].get(key,0) for key,v in fields[i].items()) for j in range(len(r))] for i in range(len(r))])
    assert np.max(abs(np.diag(GR)-1))<1e-12
    assert np.linalg.eigvalsh(GR)[0]>-1e-11
    return float(np.asarray(m)@GR.real@np.asarray(m)),GR,checks
def run():
    exact=[]; pair_checks=0; maxres=0; general=[]
    # fixed sender total n=2/3, exact path and triangle
    for n in [2,3]:
        for N in range(0,33):
            S=compositions(N,n); pats=[unit(i,n) for i in range(n)]
            W=graph(S,pats); A=W-n*eye(len(S),format='csr')
            if n==2:
                f=np.array([sin(pi*(x[0]+1)/(N+2)) for x in S])
                lam=2*cos(pi/(N+2))
            else:
                f=np.array([sine_ref(x,N,n) for x in S])
                lam=2+4*cos(2*pi/(N+3))
            f/=np.linalg.norm(f)
            res=np.linalg.norm(A@f-lam*f)
            maxres=max(maxres,float(res)); assert res<1e-11
            num=largest(A); assert abs(num-lam)<1e-9
            val,G,checks=direct_batteries(S,pats,[1]*n,f);pair_checks+=checks
            assert abs(val-(n+lam))<1e-10
            if N in [0,1,2,4,8,16,32]:
                exact.append(dict(n=n,N=N,vertices=len(S),adjacency=lam,fidelity_for_qubits=(n+lam)/4**n,
                                  direct_reference_fidelity=val/4**n,offdiagonal=G[0,1].real,
                                  entropy_bits=float(-np.sum(f*f*np.log2(f*f))),residual=float(res)))
    # triangle with a slack coordinate: two receivers, vacuum allowed
    budget=[]
    for N in range(0,33):
        S=at_most(N,2); pats=[(0,0),(1,0),(0,1)]
        f=np.array([sine_ref((N-sum(x),)+x,N,3) for x in S]);f/=np.linalg.norm(f)
        W=graph(S,pats)
        lam=5+4*cos(2*pi/(N+3))
        assert np.linalg.norm(W@f-lam*f)<1e-11
        assert abs(largest(W)-lam)<1e-9
        val,G,checks=direct_batteries(S,pats,[1]*3,f);pair_checks+=checks
        assert abs(val-lam)<1e-10
        product_max=max((3+2*(eta1+eta2)+2*eta1*eta2)/16
                        for a in range(N+1) for b in [N-a]
                        for eta1 in [cos(pi/(a+2))] for eta2 in [cos(pi/(b+2))])
        assert lam/16>=product_max-1e-12
        if N in [0,1,2,4,8,16,32]:
            budget.append(dict(N=N,vertices=len(S),joint_fidelity=lam/16,independent_budget_fidelity=product_max,
                               advantage=lam/16-product_max))
    # Fixed total eliminates coherence between unequal total-number patterns.
    S=compositions(5,2); c=np.ones(len(S))/np.sqrt(len(S))
    val,G,checks=direct_batteries(S,[(0,0),(1,0),(0,1)],[1]*3,c);pair_checks+=checks
    assert G[0,1]==G[0,2]==0 and G[1,2]>0
    # General complete composition graph: reference scarcity bounds.
    for n in [4,5]:
        for N in [0,1,2,4,8,12]:
            S=compositions(N,n);pats=[unit(i,n) for i in range(n)]
            W=graph(S,pats);lam=largest(W-n*eye(len(S),format='csr'))
            upper=n*(n-1)*cos(pi/(N+2))
            L=N//(n-1)+1;eta=cos(pi/(L+1))
            lower=2*(n-1)*eta+(n-1)*(n-2)*eta*eta
            assert lower-1e-10<=lam<=upper+1e-10
            general.append(dict(n=n,N=N,vertices=len(S),lambda_max=lam,lower=lower,upper=upper))
    # General cyclic references: positive Vandermonde eigenfunction, fixed single excitation.
    cyclic=[]
    for n in [3,4,5,6]:
        for N in range(0,9):
            S=compositions(N,n);pats=[unit(i,n) for i in range(n)]
            G=np.eye(n)
            q=1. if n==3 else .5
            for i in range(n):G[i,(i+1)%n]=G[(i+1)%n,i]=q
            assert np.linalg.eigvalsh(G)[0]>-1e-10
            W=graph(S,pats,G=G)
            f=np.array([vandermonde_ref(x) for x in S]);f/=np.linalg.norm(f)
            lam=2*sin(n*pi/(N+n))/sin(pi/(N+n))
            res=np.linalg.norm(W@f-(n+q*lam)*f);assert res<1e-10
            assert abs(largest(W)-(n+q*lam))<1e-9
            maxres=max(maxres,float(res))
            if N in [0,1,2,4,8]:
                cyclic.append(dict(n=n,N=N,vertices=len(S),q=q,cycle_eigenvalue=lam,fidelity=(n+q*lam)/4**n,residual=float(res)))
    # Arbitrary support polynomial with multiboson sector sizes and path exclusions.
    rng=np.random.default_rng(13156);random=[]
    for n,N,K in [(2,4,2),(3,3,2),(3,4,1)]:
        S=at_most(N,n)
        r=[x for x in at_most(K,n) if not any(x[i] and x[i+1] for i in range(n-1))]
        m=[prod(comb(a+1,a) for a in x) for x in r]
        W=graph(S,r,masses=m)
        c=rng.uniform(size=len(S));c/=np.linalg.norm(c)
        val,G,checks=direct_batteries(S,r,m,c);pair_checks+=checks
        assert abs(val-c@W@c)<1e-9
        lam=largest(W);D=prod(sum(comb(a+1,a) for a in sorted(set(x[i] for x in r))) for i in range(n))
        assert val<=lam+1e-9 and lam<=sum(m)**2+1e-9
        random.append(dict(n=n,N=N,K=K,patterns=len(r),support=len(S),random_gram_fidelity=val/D**2,optimum=lam/D**2,
                           row_sum_limit=sum(m)**2/D**2))
    return dict(exact_path_triangle=exact,slack_triangle=budget,complete_graph_bounds=general,cyclic=cyclic,
                multiboson_controls=random,charge_conservation_map_checks=pair_checks,max_eigenvector_residual=maxres,
                fixed_sender_total_G=G.tolist() if False else "vacuum-to-one entries exactly zero",all_assertions_passed=True)
if __name__=='__main__':print(json.dumps(run(),indent=2))
