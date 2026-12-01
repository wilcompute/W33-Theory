"""Representation-native exchange benchmark and single-site error embedding."""
import os,json,math,time,itertools
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np
from scipy.sparse import coo_matrix
from pathlib import Path
def rep(shape):
    n=sum(shape);ts=[];count=[0,0,0]
    def rec(t):
        if len(t)==n:ts.append(tuple(t));return
        for r in range(3):
            if count[r]<shape[r] and (r==0 or count[r]<count[r-1]):
                count[r]+=1;t.append(r);rec(t);t.pop();count[r]-=1
    rec([]);idx={t:i for i,t in enumerate(ts)};D=len(ts)
    r=[];c=[];v=[];J=[1+.2*math.cos(k*1.731) for k in range(n-1)]
    for i,t in enumerate(ts):
        a=[0,0,0];z=[];diag=0
        for x in t:z.append(a[x]-x);a[x]+=1
        for k,j in enumerate(J):
            d=z[k+1]-z[k];diag+=j/d
            if abs(d)>1:
                u=list(t);u[k],u[k+1]=u[k+1],u[k]
                r.append(i);c.append(idx[tuple(u)]);v.append(j*math.sqrt(1-1/d**2))
        r.append(i);c.append(i);v.append(diag)
    return ts,idx,coo_matrix((v,(r,c)),shape=(D,D)).tocsr()/sum(J)
def initial(n):
    p=np.zeros((3,3,3))
    for a in itertools.permutations(range(3)):
        p[a]=(-1)**sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))/math.sqrt(6)
    q=np.array([1.])
    for _ in range(n//3):q=np.kron(q,p.ravel())
    return q.reshape((3,)*n)
def full_apply(v):
    J=[1+.2*math.cos(k*1.731) for k in range(v.ndim-1)]
    w=np.zeros_like(v)
    for k,j in enumerate(J):w+=j*np.swapaxes(v,k,k+1)
    return w/sum(J)
def moments(v,apply,steps=20):
    x=v.copy();out=[];t=time.perf_counter()
    for _ in range(steps):
        x=apply(x);out.append(float(np.vdot(v,x).real))
    return out,time.perf_counter()-t
def run(n):
    m=n//3;ts,idx,H=rep((m,m,m));ta,ia,A=rep((m+1,m,m-1))
    v=np.zeros(len(ts));p=tuple([0,1,2]*m);v[idx[p]]=1
    f=initial(n);a,t=moments(f,full_apply);b,u=moments(v,lambda x:H@x)
    err=max(abs(np.array(a)-b));assert err<1e-12
    # E_02 at last qutrit: map unique antisymmetric last triple to adjoint tableau.
    e=np.zeros_like(f);e[...,0]=f[...,2]
    ve=np.zeros(len(ta));ve[ia[p[:-1]+(0,)]]=1/math.sqrt(3)
    aa,tt=moments(e,full_apply);bb,uu=moments(ve,lambda x:A@x)
    er=max(abs(np.array(aa)-bb));assert er<1e-12
    assert len(ta)*(m+3)==8*m*len(ts)
    return dict(n=n,D=len(ts),D8=len(ta),full=3**n,singlet_moment_error=float(err),error_moment_error=float(er),tensor_seconds=t,tableau_seconds=u,tensor_error_seconds=tt,adjoint_seconds=uu,tensor_vector_bytes=f.nbytes,tableau_vector_bytes=v.nbytes,adjoint_vector_bytes=ve.nbytes,steps=20)
if __name__=='__main__':
    out=[]
    for n in [6,9,12]:
        r=run(n);out.append(r);print(json.dumps(r),flush=True)
    (Path(__file__).resolve().parent.parent/'data'/'toe_20261201_vm_error_benchmark_remote.json').write_text(json.dumps(out,indent=2)+'\n')
