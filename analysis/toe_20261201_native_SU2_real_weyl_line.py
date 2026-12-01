"""Exact SU2 real structure of native overlap Weyl projectors and local determinant holonomy."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.linalg import eigh
from pathlib import Path
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
R=Path(__file__).resolve().parent.parent
ed,volts,J,*_=construction();g,g5=clifford()
S=g[0]@g[2];C=np.array([[0,1],[-1,0]])
assert np.max(abs(S@S.conj()+np.eye(4)))<1e-12
assert all(np.max(abs(S@a.conj()@S.conj().T-a))<1e-12 for a in g+[g5])
K=np.kron(S,C);assert np.max(abs(K@K.conj()-np.eye(8)))<1e-12
U=np.kron(np.eye(80),K);G5=np.kron(np.eye(80),np.kron(g5,np.eye(2)))
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def rot(a,k):return np.cos(a)*np.eye(2)+1j*np.sin(a)*sig[k]
rng=np.random.default_rng(12775);angles=rng.uniform(-.1,.1,(160,3));links=[rot(a,0)@rot(b,1)@rot(c,2) for a,b,c in angles]
def kernel(a,b):
    H=np.kron(np.eye(80),np.kron((40+1-1.5)*g5,np.eye(2))).astype(complex)
    for i,(x,y) in enumerate(ed):
        V=links[i]
        if i==0:V=rot(a,0)@V
        if i==1:V=rot(b,1)@V
        B=np.kron(g5@(-10*np.eye(4)+sum(g[k]*J[i,k]/2 for k in range(3))),V)
        H[8*x:8*x+8,8*y:8*y+8]+=B;H[8*y:8*y+8,8*x:8*x+8]+=B.conj().T
    # time circumference 1 with independent generic SU2 temporal holonomy per vertex.
    for x in range(80):
        V=rot(.03*(x%5),2);B=np.kron(g5@(-np.eye(4)+g[3])/2,V)
        H[8*x:8*x+8,8*x:8*x+8]+=B+B.conj().T
    assert np.max(abs(H-H.conj().T))<1e-12
    return H
rows=[];maxreal=0
for delta in [.001,.01,.05]:
    frames=[];gap=1e9;P=[]
    for a,b in [(0,0),(delta,0),(delta,delta),(0,delta)]:
        H=kernel(a,b);ev,Q=eigh(H,check_finite=False);gap=min(gap,float(min(abs(ev))))
        maxreal=max(maxreal,float(np.max(abs(U@H.conj()@U.conj().T-H))))
        frame=Q[:,ev>0];frames.append(frame);P.append(frame@frame.conj().T)
    assert len(set(x.shape[1] for x in frames))==1
    hol=1+0j
    for i in range(4):
        M=frames[i].conj().T@frames[(i+1)%4];hol*=np.linalg.slogdet(M)[0]
    # trace of discretized projector curvature divided by area
    X=(P[1]-P[0])/delta;Y=(P[3]-P[0])/delta
    cur=np.trace(P[0]@(X@Y-Y@X))
    row=dict(delta=delta,gap=gap,rank=frames[0].shape[1],holonomy_phase=float(np.angle(hol)),curvature_trace_abs=float(abs(cur)))
    rows.append(row);print(json.dumps(row),flush=True)
assert maxreal<1e-10 and max(abs(r['holonomy_phase']) for r in rows)<1e-8
out=dict(real_structure_error=maxreal,rows=rows,scope='Spin quaternionic times SU2 color quaternionic gives real structure commuting with full native Q for every SU2 link. Weyl projector trace Berry curvature vanishes identically; possible Z2 global holonomy remains. Two identical copies square the real determinant line, four doublets on SU2-only backgrounds are orientable. Finite loop test in trivial sector only; no SU3/U1 general chiral measure or global anomaly loop constructed.')
(R/'data'/'toe_20261201_native_SU2_real_weyl_line.json').write_text(json.dumps(out,indent=2)+'\n')
