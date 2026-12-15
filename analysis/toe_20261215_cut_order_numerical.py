import numpy as np
from scipy.sparse import diags, coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import expn
from itertools import product
import json

def model(kind):
    if kind=='square_pair':
        v=list(product(range(3),range(2))); edges=[(a,b) for a in v for b in v if sum(abs(x-y) for x,y in zip(a,b))==1 and a<b]
        faces=[[(i,0),(i+1,0),(i+1,1),(i,1)] for i in range(2)]
    else:
        v=list(product(range(2),repeat=3));edges=[(a,b) for a in v for b in v if sum(abs(x-y) for x,y in zip(a,b))==1 and a<b]
        faces=[]
        for i in range(3):
            j,k=[x for x in range(3) if x!=i]
            for h in range(2):
                face=[]
                for a,b in [(0,0),(1,0),(1,1),(0,1)]:
                    z=[0]*3;z[i]=h;z[j]=a;z[k]=b;face.append(tuple(z))
                faces.append(face)
    def row(f):
        out=np.zeros(len(edges),int)
        for a,b in zip(f,f[1:]+f[:1]):out[edges.index(tuple(sorted((a,b))))]+=1 if a<b else -1
        return out
    P=np.array([row(f) for f in faces]).T
    C=P if kind=='square_pair' else P[:,:5]
    shifts=np.rint(np.linalg.lstsq(C,P,rcond=None)[0]).astype(int);assert np.array_equal(C@shifts,P)
    B=np.zeros((len(v),len(edges)),int)
    for j,(a,b) in enumerate(edges):B[v.index(a),j]=-1;B[v.index(b),j]=1
    assert not np.any(B@C)
    from itertools import combinations
    assert any(abs(round(np.linalg.det(C[list(ix)])))==1 for ix in combinations(range(len(edges)),C.shape[1]))
    return v,edges,C,shifts,B

def setup(kind,N,cyclic=True):
    v,edges,C,shifts,B=model(kind);d=C.shape[1];mid=N//2
    m=np.indices((N,)*d).reshape(d,-1).T-mid
    coord=np.arange(N**d).reshape((N,)*d); rows=[];cols=[]
    for s in shifts.T:
        dest=m+s
        if cyclic: good=np.ones(len(m),bool);dest=(dest+mid)%N-mid
        else:good=np.all(abs(dest)<=mid,axis=1)
        a=np.flatnonzero(good);b=coord[tuple((dest[good]+mid).T)]
        rows.extend([a,b]);cols.extend([b,a])
    hop=coo_matrix((np.ones(sum(map(len,rows))),(np.concatenate(rows),np.concatenate(cols))),shape=(len(m),len(m))).tocsr()
    Bmag=diags(np.full(len(m),shifts.shape[1],float))-hop/2
    return v,edges,C,shifts,B,m,Bmag

def perturb(kind,N):
    v,edges,C,shifts,B,m,Bmag=setup(kind,N);d=C.shape[1];shape=(N,)*d
    modes=np.indices(shape).reshape(d,-1).T
    lam=np.sum(1-np.cos(2*np.pi*(modes@shifts)/N),axis=1).reshape(shape);lam.flat[0]=1
    def inverse(x):
        a=np.fft.fftn(x.reshape(shape));a.flat[0]=0;return np.fft.ifftn(a/lam).real.ravel()
    def coeff(e):
        q=np.zeros(len(edges),int)
        if e is not None:q[e]=1
        f=(m@C.T+q+N//2)%N-N//2; assert np.all((f@B.T-q@B.T)%N==0)
        V=np.sum(f*f,axis=1)/2;psi=np.ones(len(m));states=[psi];ener=[]
        for k in range(1,4):
            E=np.mean(V*states[-1]);ener.append(E)
            rhs=-V*states[-1]+sum(ener[j-1]*states[k-j] for j in range(1,k+1));states.append(inverse(rhs))
        return np.array(ener)
    neutral=coeff(None);out=[]
    for e,(a,b) in enumerate(edges):
        x=coeff(e)-neutral;out.append([e,a,b,*x.tolist()])
    return out

def spectra():
    out=[]
    for kind,Ns,rs in [('square_pair',[3,9,27,81],[.0145947051,.1,.5,1]),('cube',[3,5,7],[.2,.5,1])]:
        for N in Ns:
            for cyclic in [True,False]:
                v,edges,C,shifts,B,m,mag=setup(kind,N,cyclic)
                ids=[0] if kind=='cube' else [0,next(i for i,(a,b) in enumerate(edges) if a[0]==b[0]==1)]
                fields=m@C.T; proj=np.eye(len(edges))-C@np.linalg.inv(C.T@C)@C.T
                for r in rs:
                    vals=[];res=[]
                    for e in [None]+ids:
                        f=fields.copy()
                        if e is not None:f[:,e]+=1
                        if cyclic:f=(f+N//2)%N-N//2
                        H=mag/r+diags(r/2*np.sum(f*f,axis=1));w,z=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(len(m)))
                        vals.append(float(w[0]));res.append(float(np.linalg.norm(H@z[:,0]-w[0]*z[:,0])))
                    assert max(res)<1e-6
                    out.append(dict(kind=kind,N=N,cyclic=cyclic,r=r,V=[x-vals[0] for x in vals[1:]],coulomb=[float(r*proj[e,e]/2) for e in ids],residual=max(res)))
    return out

def heat():
    # Three 27s: 16,10,1 weights and charge-square sums; singlet neutral.
    rows=[]
    for z in [.0001,.001,.005,.01,.1,1]:
        for s in [.0001,.01,.1,1,10]:
            G=3*(48*expn(2,z)+30*expn(2,z)+3*expn(2,s))-234
            A=24*expn(1,z)
            rows.append(dict(charged_z=z,singlet_z=s,curvature_weight=float(G),gauge_log=float(A)))
    return rows

def main():
    out=dict(perturbations={k:{str(n):perturb(k,n) for n in ([3,9,27] if k=='square_pair' else [3,5])} for k in ['square_pair','cube']},spectra=spectra(),heat=heat())
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
