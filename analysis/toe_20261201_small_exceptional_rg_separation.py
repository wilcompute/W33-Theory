"""Search for exact rational quadratic separation certificates of exceptional quartic RG zeros."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import cvxpy as cp,numpy as np,json
from fractions import Fraction as F
from pathlib import Path
R=Path(__file__).resolve().parent.parent
D=json.loads((R/'data'/'toe_20261201_small_exceptional_mixed_rg.json').read_text())
n=22;grp=[0,1,0,1,0,1,2,3,4,2,3,4,2,3,4,5,6,5,6,5,6,7]
B=[[[F(0) for _ in range(n)] for _ in range(n)] for _ in range(n)]
for i,j,k,v in D['sparse_symmetric_beta']:B[i][j][k]=B[i][k][j]=F(v)
def matrices(y,b0):
    A=[[[F(0) for _ in range(n+1)] for _ in range(n+1)] for _ in range(8)]
    for i in range(n):
        Q=A[grp[i]]
        for j in range(n):
            for k in range(n):Q[j][k]+=B[i][j][k]
        l=F(D['gauge_linear'][i]).limit_denominator(10)+(20 if i<15 else 10 if i<21 else 0)*y+2*b0
        Q[i][n]+=l/2;Q[n][i]+=l/2
        c=F(D['gauge'][i]).limit_denominator(100)
        if grp[i]==0:c-=10*y*y
        if grp[i]==1:c+=4*y*y
        Q[n][n]+=c
    return A
def ldl(A):
    A=[r.copy() for r in A];p=[]
    for i in range(len(A)):
        d=A[i][i];p.append(d)
        if d<=0:return None
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                A[j][k]-=A[i][j]*A[i][k]/d;A[k][j]=A[j][k]
    return p
rows=[]
for label,y,b0 in [('gauge_only',F(0),0),('diagonal_Yukawa',F(52,15),0),('spectator_AF',F(51,15),1),('original_AF',F(19,15),33)]:
    A=matrices(y,b0);M=np.array(A,float);w=cp.Variable(8);t=cp.Variable()
    Q=sum(w[i]*M[i] for i in range(8))
    P=cp.Problem(cp.Maximize(t),[Q-t*np.eye(n+1)>>0,cp.norm(w,2)<=1])
    P.solve(solver='CLARABEL')
    W=[F(float(v)).limit_denominator(10000) for v in w.value]
    mat=[[sum(W[k]*A[k][i][j] for k in range(8)) for j in range(n+1)] for i in range(n+1)]
    piv=ldl(mat);ev=np.linalg.eigvalsh(np.array(mat,float))
    out=dict(label=label,y=str(y),b0=b0,status=P.status,t=float(t.value),weights=[str(v) for v in W],min_eigen=float(ev[0]),exact_positive=piv is not None,min_exact_pivot=float(min(piv)) if piv else None)
    rows.append(out);print(json.dumps(out),flush=True)
(R/'data'/'toe_20261201_small_exceptional_rg_separation.json').write_text(json.dumps(rows,indent=2)+'\n')
