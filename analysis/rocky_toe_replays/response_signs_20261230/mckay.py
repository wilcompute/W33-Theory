#!/usr/bin/env python3
"""Hermitian Dirac-McKay regulators and subgroup refinement obstruction."""
import itertools as it
import json
import numpy as np
from scipy.linalg import eigh

def qmul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]

def rho(q):
    a,b,c,d=q
    return np.array([[a-1j*d,-c-1j*b],[c-1j*b,a+1j*d]])

def ico():
    phi=(1+np.sqrt(5))/2
    v=[s*np.eye(4)[i] for s in [-1,1] for i in range(4)]
    v += [np.array(s)/2 for s in it.product([-1,1],repeat=4)]
    base=np.array([0,1,phi,1/phi])/2
    for p in it.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2: continue
        for s in it.product([-1,1],repeat=3):
            x=np.array([0,*s])*base
            v.append(x[list(p)])
    return np.asarray(v)

def tet():
    return np.array([s*np.eye(4)[i] for s in [-1,1] for i in range(4)]+[np.array(s)/2 for s in it.product([-1,1],repeat=4)])

def octa():
    return np.array(list(tet())+[ (s*np.eye(4)[i]+t*np.eye(4)[j])/np.sqrt(2) for i in range(4) for j in range(i+1,4) for s,t in it.product([-1,1],repeat=2)])

def cyclic(n):
    a=np.arange(n)*2*np.pi/n
    return np.c_[np.cos(a),np.sin(a),a*0,a*0]

def dic(n):
    x=cyclic(2*n)
    return np.r_[x,np.c_[x[:,2:],x[:,:2]]]

def group(v):
    N=len(v)
    mul=np.zeros((N,N),int)
    err=0.
    for i,j in it.product(range(N),repeat=2):
        x=qmul(v[i],v[j])
        k=np.argmax(v@x)
        err=max(err,np.linalg.norm(v[k]-x));mul[i,j]=k
    assert err<1e-12
    one=np.argmax(v[:,0]);inv=np.argmax(mul==one,axis=1)
    assert np.all(mul[np.arange(N),inv]==one)
    conj=np.array([mul[mul[g,:],inv[g]] for g in range(N)])
    classes=[];todo=set(range(N))
    while todo:
        j=min(todo);c=np.unique(conj[:,j]);classes.append(c);todo-=set(c)
    # central class matrices based on g^-1 h
    rel=mul[inv[:,None],np.arange(N)[None,:]]
    mats=np.array([np.isin(rel,c).astype(float) for c in classes])
    # joint Hermitian central algebra: nonsymmetric class sums resolved by i(C-C^T).
    H=np.zeros((N,N),complex)
    rng=np.random.default_rng(813)
    for C in mats:
        H += rng.normal()*(C+C.T)+1j*rng.normal()*(C-C.T)
    es,vec=eigh(H)
    cuts=np.r_[0,np.where(np.diff(es)>1e-8)[0]+1,N]
    P=[];dims=[];lams=[]
    for a,b in zip(cuts[:-1],cuts[1:]):
        d=round(np.sqrt(b-a))
        assert d*d==b-a
        U=vec[:,a:b]; proj=U@U.conj().T; P.append(proj);dims.append(d)
        lams.append([np.trace(U.conj().T@C@U)/(d*d) for C in mats])
        assert max(np.linalg.norm(C@U-U*l) for C,l in zip(mats,lams[-1]))<1e-9
    # compute characters from scalar central characters (convention immaterial)
    char=np.array(lams)*np.array(dims)[:,None]/np.array([len(c) for c in classes])[None,:]
    chi=np.array([2*v[c[0],0] for c in classes])
    M=(char*(chi*np.array([len(c) for c in classes]))[None,:])@char.conj().T/N
    Mround=np.rint(M.real).astype(int);assert np.max(np.abs(M-Mround))<1e-9
    M=Mround
    assert np.all(M==M.T) and np.all(M@dims==2*np.array(dims))
    U=np.zeros((N*2,N*2),complex)
    for i,q in enumerate(v): U[2*i:2*i+2,2*i:2*i+2]=rho(q)
    PP=[np.kron(p,np.eye(2)) for p in P]
    QQ=[U.conj().T@p@U for p in PP]
    overlap=np.array([[np.vdot(p,q).real for q in QQ] for p in PP])
    predicted=M*np.outer(dims,dims)
    err=max(err,np.max(abs(overlap-predicted)))
    assert err<1e-8
    # commutation for all individual projected central components.
    assert max(np.linalg.norm(p@q-q@p) for p in PP for q in QQ)<1e-8
    return dict(v=v,rel=rel,classes=classes,mats=mats,P=P,dims=dims,M=M,U=U,char=char,chi=chi,err=err)

def runlabel(name,v):
    data=group(v);N=len(v);rel=data['rel'];M=data['M'];dims=np.array(data['dims']);V=data['U']
    P=data['P']; chi=data['chi']; char=data['char']
    trace=np.array([v[c[0],0] for c in data['classes']])
    nearest=max(trace[trace<1-1e-10]); second=max(trace[trace<nearest-1e-10])
    def make(shells):
        A=sum(w*np.isclose(v[rel,0],r,atol=1e-9).astype(float) for r,w in shells)
        assert np.max(abs(A-A.T))<1e-10
        k=A.sum(1)[0]
        lam=np.array([np.vdot(p,A).real/d**2 for p,d in zip(P,dims)])
        assert np.linalg.norm(A-sum(l*p for l,p in zip(lam,P)))<1e-8
        B=V.conj().T@np.kron(A,np.eye(2))@V
        K=np.kron(A,np.eye(2))
        assert np.linalg.norm(K@B-B@K)<1e-8
        # identify trivial and natural irreps by central characters, rather than degeneracy.
        t=np.argmin(np.linalg.norm(char-1,axis=1))
        links=np.flatnonzero(M[t])
        eigpairs=[(i,j) for i,j in it.product(range(len(dims)),repeat=2) if M[i,j]]
        ds=np.array([lam[j]-lam[i] for i,j in eigpairs])
        mult=np.array([M[i,j]*dims[i]*dims[j] for i,j in eigpairs])
        assert len(mult)>0
        return A,K,B,k,lam,t,links,eigpairs,ds,mult
    A,K,B,k,lam,t,links,pairs,ds,mult=make([(nearest,1)])
    zero0=int(mult[abs(ds)<1e-8].sum())
    near_components=int(np.sum(abs(lam-k)<1e-8)*1) # use dimensions square instead below
    comp0=int(np.sum(dims[abs(lam-k)<1e-8]**2))
    out={'name':name,'order':N,'classes':len(dims),'dims':dims.tolist(),
         'mckay_adjacency':M.tolist(),'joint_mult_residual':float(data['err']),
         'nearest_trace':float(nearest),'nearest_degree':int(k),'nearest_components':comp0,'nearest_zero_modes':zero0}
    # only nonabelian irreducible natural rep benchmark (cyclic has two defining characters)
    if len(links)!=1 or dims[links[0]]!=2:
        return out
    f=links[0]
    # Add next shell when nearest disconnected/degenerate. For dic second shell may
    # not connect, use the transverse scalar-zero shell instead.
    repair=None
    if comp0>1 or zero0:
        best=None
        for tr in sorted(set(np.round(trace,10)),reverse=True):
            if abs(tr-1)<1e-8 or abs(tr-nearest)<1e-8 or abs(tr+1)<1e-8: continue
            for w in [.125,.2,.5,1.,2.]:
                tmp=make([(nearest,1),(tr,w)])
                _,_,_,kk,ll,_,_,pp,dd,mm=tmp
                if np.sum(dims[abs(ll-kk)<1e-8]**2)==1 and np.all(abs(dd)>1e-8):
                    best=tmp;repair=[float(tr),w];break
            if best is not None:break
        if best is not None:
            A,K,B,k,lam,t,links,pairs,ds,mult=best
    out['nearest_eigenvalues_by_irrep']=[float(x) for x in make([(nearest,1)])[4]]
    out['repair_shell']=repair
    out['repaired_eigenvalues_by_irrep']=lam.tolist()
    zero=int(mult[abs(ds)<1e-8].sum())
    out['repaired_zero_modes']=zero
    out['repaired_components']=int(np.sum(dims[abs(lam-k)<1e-8]**2))
    out['natural_lambda']=float(lam[f]);out['degree']=float(k)
    scale=(k-lam[f])/1.5
    if scale<1e-8: return out
    D=(B-K)/scale; d=ds/scale
    target=np.array([(i==t and j==f) or (j==t and i==f) for i,j in pairs])
    w=np.array([(k+lam[f]-lam[i]-lam[j])/scale for i,j in pairs])
    out['edge_sums_min']=float(w.min())
    out['shifted_W_kernel']=int(mult[abs(w)<1e-8].sum())
    out['bare_spurious_low']=int(mult[(abs(d)<1.5-1e-8)&(~target)].sum())
    # universal range-four nonnegative W, vanishes exclusively on desired central
    # eigenvalue pair unless degeneracy of trivial/defining central scalar eigenvalues.
    ident=np.eye(2*N); kb=K/scale; bb=B/scale; kk=k/scale; ff=lam[f]/scale
    W=((kb-kk*ident)@(kb-kk*ident)+(bb-ff*ident)@(bb-ff*ident))@((kb-ff*ident)@(kb-ff*ident)+(bb-kk*ident)@(bb-kk*ident))
    ww=np.array([((lam[i]-k)**2+(lam[j]-lam[f])**2)*((lam[i]-lam[f])**2+(lam[j]-k)**2)/scale**4 for i,j in pairs])
    assert np.min(ww)>=0
    # If simpler affine W works, preferable range-two Hermitian regulator.
    simple=bool(w.min()>-1e-8 and np.all(w[~target]>1e-8))
    if simple:
        W=(k+lam[f])*ident/scale-kb-bb;ww=w
    out['regulator_range']=2 if simple else 5
    out['regulator_kernel']=int(mult[abs(ww)<1e-8].sum())
    if zero or np.any(ww[~target]<1e-8): return out
    threshold=max([0.]+[(1.5/abs(e)-1)/z for e,z,q in zip(d,ww,target) if not q])
    r=max(.2,threshold+.02)
    reg=D@(ident+r*W)
    assert np.linalg.norm(reg-reg.conj().T)<1e-7
    num=np.linalg.eigvalsh(reg)
    pred=np.sort(np.repeat(d*(1+r*ww),mult))
    err=float(np.max(abs(num-pred)))
    assert err<1e-6
    assert np.sum(abs(abs(num)-1.5)<1e-8)==4
    assert np.min(abs(num))>1.5-1e-8
    out.update(threshold=float(threshold),r=float(r),spectrum_residual=err,
        first_abs_levels=[float(x) for x in np.unique(np.round(abs(num),8))[:6]],
        signed_dimension=len(num),kernel_multiplicity=4)
    return out

if __name__=='__main__':
    results=[]
    for n in [5,6,9,10,20]: results.append(runlabel('C'+str(n),cyclic(n)))
    for n in [2,3,4,5,8,12]: results.append(runlabel('Dic'+str(n),dic(n)))
    for name,v in [('2T',tet()),('2O',octa()),('2I',ico())]: results.append(runlabel(name,v))
    print(json.dumps(results,separators=(',',':')))
