"""Passive single-photon compilation of Kato transport in the 15-mode kernel."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from pathlib import Path
from scipy.linalg import null_space
from itertools import combinations
def read(name):return json.loads(Path(__file__).with_name("toe_"+name+".json").read_text())
points=read('20261218_rank27')['site_pairs']
lines=read('20261217_dark_tetra')['lines']
N=null_space(np.array([[int(i in c) for i in range(40)] for c in lines]))
P=np.array([N.T@np.array([[9 if a==b else -3 if set(a)&set(b) else 3 for a in row] for b in row])@N/72 for row in points])
E=np.isclose(np.einsum('aij,bji->ab',P,P),1.25)
def frame(M):return np.linalg.eigh(M)[1][:,-5:]
def link(U,V):
    a,s,b=np.linalg.svd(V.T@U)
    assert s.min()>.01
    return a@b
def loop(path,n):
    F=frame(path[0])
    old=F
    A=np.eye(5)
    for x,y in zip(path,path[1:]+path[:1]):
        for i in range(1,n+1):
            v=frame(x+(y-x)*(i/n))
            A=link(old,v)@A
            old=v
    return link(old,F)@A
def mesh(U):
    R=U.copy()
    gates=[]
    for i in range(len(R)):
        for j in range(len(R)-1,i,-1):
            a,b=R[j-1:j+1,i]
            r=np.hypot(a,b)
            if r<1e-13:continue
            G=np.array([[a,b],[-b,a]])/r
            R[j-1:j+1]=G@R[j-1:j+1]
            gates.append([j-1,np.arctan2(b,a)])
    d=np.sign(np.diag(R))
    return [d.tolist(),gates[::-1]]
rng=np.random.default_rng(78)
def run(program,sigma):
    d,gates=program
    R=np.diag(d)
    for j,a in gates:
        a+=sigma*rng.normal()
        c,s=np.cos(a),np.sin(a)
        R[j:j+2]=np.array([[c,-s],[s,c]])@R[j:j+2]
    return R
T=[(j,k) for j in np.where(E[0])[0] for k in np.where(E[0]&E[j])[0]]
A=loop([P[0],P[T[0][0]],P[T[0][1]]],1)
B=max([loop([P[0],P[j],P[k]],1) for j,k in T],key=lambda x:np.linalg.norm(x@A-A@x))
assert np.isclose(np.linalg.norm(A@B-B@A),np.sqrt(12))
def continuous(j,k):
    base=(P[0]+P[T[0][0]])/2
    return [base,.71*base+.29*P[j],.71*base+.29*P[k]]
def score(U):return abs(np.trace(U)-round(np.trace(U)))
j,k=max(combinations(range(27),2),key=lambda z:score(loop(continuous(*z),8)))
path=continuous(j,k)
loops=[loop(path,n) for n in [8,32,128,512]]
C=loops[-1]
gap=min(np.diff(np.linalg.eigvalsh(x+(y-x)*t))[-5] for x,y in zip(path,path[1:]+path[:1]) for t in np.linspace(0,1,201))
def full(M,U):
    F=frame(M)
    return np.eye(15)+F@(U-np.eye(5))@F.T
out=dict(indices=[j,k],gap=gap,convergence=[np.trace(x) for x in loops],programs={})
for key,U,base in [('A',A,P[0]),('B',B,P[0]),('C',C,path[0])]:
    target=full(base,U)
    program=mesh(target)
    assert np.allclose(run(program,0),target)
    F=frame(base)
    trials=[np.trace(F.T@run(program,.003)@F) for _ in range(400)]
    out['programs'][key]=dict(mesh=program,matrix=U.tolist(),trace=np.trace(U),interval=np.quantile(trials,[.025,.975]).tolist())
v=np.linalg.svd(A@B-B@A)[2][0]
out.update(input_mode_vector=(frame(P[0])@v).tolist(),order_dark_probability=float(np.linalg.norm((A@B-B@A)@v)**2/4))
print(out['convergence'],gap,out['programs']['C']['interval'],out['order_dark_probability'])
# Coherent round trips with static calibration errors.
q=max(range(1,41),key=lambda n:score(np.linalg.matrix_power(C,n)))
F=frame(path[0])
traces=[np.trace(F.T@np.linalg.matrix_power(run(out["programs"]["C"]["mesh"],.0002),q)@F) for _ in range(600)]
out.update(cycle=[int(j),int(k)],repeats=q,repeated_trace=np.trace(np.linalg.matrix_power(C,q)),static_interval=np.quantile(traces,[.025,.975]).tolist())
print(q,out["repeated_trace"],out["static_interval"])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
