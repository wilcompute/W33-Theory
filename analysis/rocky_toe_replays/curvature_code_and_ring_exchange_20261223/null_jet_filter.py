"""Exact length-three jet rank at a nonzero isotropic vector in F3."""
from finite_ternary_helicity import *
t=sp.symbols('t')
def rk(M):
    a=[[int(v)%3 for v in M.row(i)] for i in range(M.rows)];r=0
    for j in range(M.cols):
        k=next((k for k in range(r,M.rows) if a[k][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];u=pow(a[r][j],-1,3);a[r]=[(u*v)%3 for v in a[r]]
        for i in range(r+1,M.rows):
            if a[i][j]:
                u=a[i][j];a[i]=[(v-u*w)%3 for v,w in zip(a[i],a[r])]
        r+=1
    return r
out=[]
for s in [1,2,3,4]:
 K,G=symbol(s)
 for e in [1,2,3]:
    A=K.subs(dict(zip(p,[1,1,1+t**e]))).applyfunc(sp.expand)
    T=sp.zeros(3*A.rows,3*A.cols)
    for j in range(3):
        for i in range(j,3):
            T[i*A.rows:(i+1)*A.rows,j*A.cols:(j+1)*A.cols]=A.applyfunc(lambda v:v.coeff(t,i-j))
    row=dict(spin=s,relative_norm_valuation=e,rank_length3=rk(T),defect=6-rk(T));out.append(row)
print(json.dumps(out,indent=2))
