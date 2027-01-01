"""When can activity budget be selected rather than imposed?"""
from clockforce import sector,graph
from scipy.linalg import eigh
from pathlib import Path
import json
import numpy as np
def test(n):
    edges=[(i,(i+1)%n,1.)for i in range(n)]
    L=graph(n,edges);gap=float(np.linalg.eigvalsh(L)[1]);G=np.linalg.pinv(L,hermitian=True)
    # Unequal numbers of positive/negative sites, yet exact zero mean.
    m=np.array([-float(n-1)]+[1.]*(n-1));M=float(np.sum(abs(m)));B=float(m@G@m)
    # Uniform bound for each fixed sector via ||R(E)-R0|| <=4 epsilon M/gap² when epsilon M<=gap/4.
    # Half and neighbouring k differ in c by 1/(n(n-1)); require two remainders smaller than half gap.
    eps=min(gap/(4*M),B*gap**2/(32*M**3*n*(n-1)))
    results=[]
    mats=[sector(n,k,edges) for k in range(n+1)]
    for u in (0.,float(n)):
      for e in (eps, .005, .05, .5, 5., 50.):
        values=[]
        for H,Z in mats:
            V=Z@(m+u)
            A=H.toarray()+e*np.diag(V)
            val=eigh(A,subset_by_index=[0,0],eigvals_only=True)[0]
            values.append(float(val))
        win=int(np.argmin(values))
        if u>0:assert win==0 and min(values)>=-1e-9
        elif e==eps:
            assert win==n//2
        elif e==50.:assert win==1
        results.append(dict(offset=u,epsilon=e,winner=win,energies=values))
    return dict(n=n,gap=gap,source_sum=float(m.sum()),source_negatives=1,certified_weak_epsilon=eps,results=results)
def main():
    out=[test(n)for n in (4,6,8,10)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS fixed-budget energy selection and all-positive clock-off obstruction')
if __name__=='__main__':main()
