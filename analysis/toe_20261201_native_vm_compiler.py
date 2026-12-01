"""Representation-native compiler, routed single-site error and full tensor validation."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,math,itertools,time,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
class Sector:
    def __init__(self,shape):
        self.n=sum(shape);self.ts=[];a=[0,0,0]
        def rec(t):
            if len(t)==self.n:self.ts.append(tuple(t));return
            for r in range(3):
                if a[r]<shape[r] and (r==0 or a[r]<a[r-1]):
                    a[r]+=1;t.append(r);rec(t);t.pop();a[r]-=1
        rec([]);self.idx={t:i for i,t in enumerate(self.ts)};D=len(self.ts)
        self.p=np.empty((self.n-1,D),np.int32);self.d=np.empty((self.n-1,D));self.o=self.d.copy()
        for i,t in enumerate(self.ts):
            a=[0,0,0];c=[]
            for r in t:c.append(a[r]-r);a[r]+=1
            for k in range(self.n-1):
                d=c[k+1]-c[k];self.d[k,i]=1/d
                if abs(d)==1:self.p[k,i]=i;self.o[k,i]=0
                else:
                    v=list(t);v[k],v[k+1]=v[k+1],v[k];self.p[k,i]=self.idx[tuple(v)];self.o[k,i]=math.sqrt(1-1/d**2)
    def swap(self,v,k):return self.d[k]*v+self.o[k]*v[self.p[k]]
    def gate(self,v,k,t):return math.cos(t)*v-1j*math.sin(t)*self.swap(v,k)
    def circuit(self,v,gates):
        for k,t in gates:v=self.gate(v,k,t)
        return v
def init(n):
    p=np.zeros((3,3,3))
    for a in itertools.permutations(range(3)):
        p[a]=(-1)**sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))/math.sqrt(6)
    v=np.array([1.])
    for _ in range(n//3):v=np.kron(v,p.ravel())
    return v.reshape((3,)*n).astype(complex)
def full(v,gates):
    for k,t in gates:v=math.cos(t)*v-1j*math.sin(t)*np.swapaxes(v,k,k+1)
    return v
def run(n,check=True):
    m=n//3;t0=time.perf_counter();S=Sector((m,m,m));A=Sector((m+1,m,m-1))
    ix=np.array([A.idx[t[:-1]+(0,)] for t in S.ts]);assert len(set(ix))==len(ix)
    compile_time=time.perf_counter()-t0
    rng=np.random.default_rng(42);gates=[(int(rng.integers(n-1)),float(rng.uniform(-1,1))) for _ in range(100)]
    start=np.zeros(len(S.ts),complex);start[S.idx[tuple([0,1,2]*m)]]=1
    t=time.perf_counter();v=S.circuit(start,gates);execution=time.perf_counter()-t
    if check:
        t=time.perf_counter();f=full(init(n),gates);tensor_time=time.perf_counter()-t
        overlap_err=abs(np.vdot(start,v)-np.vdot(init(n),f))
    else:tensor_time=None;overlap_err=None
    rows=[]
    for site in [0,n//2,n-1]:
        w=v.copy()
        for k in range(site,n-1):w=S.swap(w,k)
        y=np.zeros(len(A.ts),complex);y[ix]=w/math.sqrt(3)
        for k in reversed(range(site,n-1)):y=A.swap(y,k)
        z=A.circuit(y,gates[:20]);norm=float(np.vdot(y,y).real)
        assert abs(norm-1/3)<1e-12
        er=None
        if check:
            ff=np.moveaxis(f,site,-1);e=np.zeros_like(ff);e[...,0]=ff[...,2];e=np.moveaxis(e,-1,site)
            ez=full(e,gates[:20])
            er=abs(np.vdot(y,z)-np.vdot(e,ez));assert er<1e-12
        rows.append(dict(site=site,norm=norm,overlap_error=er))
    assert overlap_err is None or overlap_err<1e-12
    return dict(n=n,compile_seconds=compile_time,execute_seconds=execution,tensor_seconds=tensor_time,overlap_error=overlap_err,rows=rows,compiler_bytes=sum(x.nbytes for s in [S,A] for x in [s.p,s.d,s.o]),singlet=len(S.ts),adjoint=len(A.ts))
out=[]
for n in [6,9,12,15]:
    r=run(n,n<=12);out.append(r);print(json.dumps(r),flush=True)
(R/'data'/'toe_20261201_native_vm_compiler.json').write_text(json.dumps(out,indent=2)+'\n')
