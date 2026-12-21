"""Compile one-photon real two-mode networks. --emit writes the element list to stdout."""
import json,sys
from pathlib import Path
import numpy as np
from logical_lift import data
from marked_peres import words
from lift_split import gates

def factors(a):
    w,u=np.linalg.eigh(a)
    assert w.min()>-1e-8
    return (u[:,w>1e-8]*np.sqrt(w[w>1e-8])).T

def sweep(A):
    a=A.copy()
    out=[]
    for i in range(a.shape[1]):
        for j in range(len(a)-1,i,-1):
            if abs(a[j,i])<1e-13:continue
            c,s=np.array([a[i,i],a[j,i]])/np.hypot(a[i,i],a[j,i])
            a[[i,j]]=np.array([[c,s],[-s,c]])@a[[i,j]]
            out.append((i,j,float(c),float(s)))
        if a[i,i]<0:
            a[i]*=-1
            out.append((i,i,-1.,0.))
    assert np.max(abs(a[a.shape[1]:]))<1e-9
    return out,a[:a.shape[1]]

def run(a,ops,noise=0.):
    a=a.copy()
    rng=np.random.default_rng(20261220)
    for i,j,c,s in ops:
        if i==j:a[i]*=-1;continue
        if noise:
            t=np.arctan2(s,c)+noise*rng.normal()
            c,s=np.cos(t),np.sin(t)
        a[[i,j]]=np.array([[c,s],[-s,c]])@a[[i,j]]
    return a

def compile_network(a,b):
    # Equal Grams give identical triangular factors in a shared independent column order.
    select=[]
    for i in range(a.shape[1]):
        if np.linalg.matrix_rank(a[:,select+[i]],tol=1e-8)>len(select):
            select.append(i)
    x,r=sweep(a[:,select])
    y,t=sweep(b[:,select])
    assert np.max(abs(r-t))<1e-8
    ops=x+[(i,j,c,-s) for i,j,c,s in y[::-1]]
    assert np.max(abs(run(a,ops)-b))<1e-8
    return ops

def main():
    S,B,Q=data()
    basis=np.vstack([S,B])
    # Complete the nine state preparation rows to an invertible encoder.
    from marked_peres import reduce_rows
    free=sorted(set(range(12))-set((reduce_rows(basis)!=0).argmax(1)))
    encoder=gates(np.vstack([basis,np.eye(12,dtype=int)[free]]).T)
    x=np.zeros((729,24))
    for j,q in enumerate(Q):
        x[(words(3)@q%3)@3**np.arange(6),j]=1/np.sqrt(27)
    comp,r=sweep(x[:,:23])
    compressed=run(x,comp)
    assert np.max(abs(compressed[23:]))<1.e-8
    rays=np.array(json.loads(Path(__file__).with_name("marked_peres.json").read_text())["rays"])
    rays=rays/np.linalg.norm(rays,axis=1)[:,None]
    R=rays@rays.T
    same=np.equal.outer(np.arange(24)//12,np.arange(24)//12)
    report=dict(encoder=encoder,front_end_rotations=len(comp))
    circuits=dict(front=comp)
    for n in [1,2]:
        a=compressed[:23]
        if n==2:a=np.einsum('ij,kj->ikj',a,a).reshape(529,24)
        z=3.**(-n)
        p=8/27 if n==1 else (1-z)**2
        c=-p/2 if n==1 else -2*z*(1-z)
        k=0 if n==1 else -2*z*z*(1-z)
        E=(p-c)*np.eye(24)+np.where(same,c,k)*R
        env=factors(E)
        success=np.einsum('ij,jk->kij',env,rays).reshape(-1,24)
        fail=factors(a.T@a-success.T@success)
        b=np.vstack([success,fail])
        N=max(len(a),len(b))
        pad=lambda u:np.pad(u,((0,N-len(u)),(0,0)))
        ops=compile_network(pad(a),pad(b))
        out=run(pad(a),ops)
        trials={}
        for noise in [0.,0.001,0.01]:
            amp=run(pad(a),ops,noise)[:len(success)].reshape(4,len(env),24)
            prob=np.sum(amp**2,axis=(0,1))
            fidelity=np.sum(np.einsum('kij,jk->ij',amp,rays)**2,axis=0)/prob
            trials[str(noise)]=[float(prob.mean()),float(fidelity.min())]
        report[str(n)]=dict(modes=N,success_modes=len(success),failure_modes=len(fail),
            couplers_and_signs=len(ops),error=float(np.max(abs(out-pad(b)))),noise=trials)
        circuits[str(n)]=ops
    print(json.dumps(circuits if '--emit' in sys.argv else report))

if __name__=='__main__':main()
