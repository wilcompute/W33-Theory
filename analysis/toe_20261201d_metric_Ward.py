"""Metric heat-Hessian Ward test for all Euclidean tensor polarizations, finite lattice and Fourier controls."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
I=np.eye(16);C=[]
for k in range(4):
    a=np.zeros((16,16))
    for m in range(16):
        if not(m>>k&1):a[m|(1<<k),m]=(-1)**((m&((1<<k)-1)).bit_count())
    C.append(a)
C=np.array(C)
def adj(x):return x.conj().swapaxes(-1,-2)
def inner(a,b):return np.sum((a.conj()*b).real,axis=(-1,-2))
def ext(H):return sum(H[i,j]*C[i]@C[j].T for i in range(4) for j in range(4))
def calc(N,H,cont):
    # g=exp(2(eps cos-c) H), exact volume normalization c.
    S=np.trace(H)*I/2-ext(H);K=S/2;F=S;F2=F@F;K2=K@K;Kc=-np.trace(H)*S/2
    z=2j*np.pi*np.fft.fftfreq(N)*N if cont else N*np.expm1(2j*np.pi*np.arange(N)/N)
    pp=np.array(list(np.ndindex(N,N,N)));T=np.array([.008,.016,.032]);out=np.zeros(len(T));bulk=out.copy()
    for start in range(0,len(pp),512):
        q=pp[start:start+512];d0=np.einsum('bi,ijk->bjk',z[q],C[[0,1,3]])
        for a in range(N):
            da=d0+z[a]*C[2];Da=da+adj(da);la=(abs(z[q])**2).sum(1)+abs(z[a])**2
            dbs=[d0+z[(a+s)%N]*C[2] for s in [-1,1]]
            b2=2*K2@da+2*da@K2-2*sum(K@db@K for db in dbs)+Kc@da-da@Kc
            D2=b2+adj(b2);traceL2=2*inner(Da,D2)
            for s,db in zip([-1,1],dbs):
                Db=db+adj(db);lb=(abs(z[q])**2).sum(1)+abs(z[(a+s)%N])**2
                ba=K@db-da@K;ab=K@da-db@K;d1=ba+adj(ab)
                traceL2+=2*inner(d1,d1);L1=Da@d1+d1@Db;norm=inner(L1,L1)
                for i,t in enumerate(T):
                    diff=la-lb;fac=np.divide(-t*(np.exp(-t*la)-np.exp(-t*lb)),diff,out=t*t*np.exp(-t*la),where=abs(diff)>1e-10)
                    out[i]+=np.sum(fac*norm)
            U=F@da-da@F;U=U+adj(U)
            V=(F2@da+da@F2-2*F@da@F)/2+Kc@da-da@Kc;V=V+adj(V)
            bL=2*inner(Da,V)+inner(U,U);b1=Da@U+U@Da
            for i,t in enumerate(T):
                wt=np.exp(-t*la);out[i]-=t*np.sum(wt*traceL2)
                bulk[i]+=np.sum(wt*(-t*bL+t*t*inner(b1,b1)/2))
    return [dict(t=float(t),raw=float(a),bulk=float(b),subtracted_ratio=float((4*np.pi*t)**2*(a-b)/(32*t*(2*np.pi)**2/12))) for t,a,b in zip(T,out,bulk)]
Htt=np.diag([1.,-1,0,0]);Htr=np.diag([1.,1,0,1]);Hlong=np.diag([0.,0,1,0]);Hshear=np.zeros((4,4));Hshear[0,2]=Hshear[2,0]=1
Hoff=np.zeros((4,4));Hoff[0,1]=Hoff[1,0]=1
# Continuum EH quadratic response is (tr H_perp²-(tr H_perp)²)/2 in previous TT normalization.
rows=[]
for N,cont in [(8,False),(12,False),(12,True)]:
    for name,H in [('TTdiag',Htt),('TToff',Hoff),('transverse_trace',Htr),('longitudinal',Hlong),('shift_shear',Hshear),('trace_plus_long',Htr+Hlong)]:
        Hp=H[np.ix_([0,1,3],[0,1,3])];expected=float((np.trace(Hp@Hp)-np.trace(Hp)**2)/2)
        row=dict(N=N,continuum=cont,name=name,EH_expected=expected,values=calc(N,H,cont))
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,scope='Metric-weighted cubical de Rham heat trace with actual full symmetric tensor form masses, bulk-subtracted Hessian in six channels including longitudinal gauge and shift shear. Euclidean supplied metric, finite Fourier cutoff and finite heat time; not native W33 nonlinear Lorentzian constraint derivation.')
(root/'data/toe_20261201d_metric_Ward.json').write_text(json.dumps(out,indent=2)+'\n')
