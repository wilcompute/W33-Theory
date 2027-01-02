from pathlib import Path
import sys,json,math
import sympy as s
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'exchange_rank_20270101'))
from pencil import T,polynomial,step,np,coins
# Signed six-axis pencil at (pi/2,pi/2,0), lambda=1
a=[0]*13
for k,v in polynomial(6,T).items():
    r=k[3]+k[7];q=k[4]+k[6]
    for i in range(r+1):
        for j in range(q+1):
            a[i+j]+=(-1)**((i+k[0]+k[1])%2)*v*math.comb(r,i)*math.comb(q,j)
x=s.Symbol('x')
P=sum(v*x**i for i,v in enumerate(a))
f=5*x**2*(x*x+2)**2-4
assert s.expand(P-64*f*f)==0
t=float(s.nsolve(f,.4))
def gaps(t):
    return [float(np.linalg.svd(step(i,*coins(t,0),np.array([1,1,0])*np.pi/2)-np.eye(12),compute_uv=False)[-1]/2) for i in (1,2)]
assert min(gaps(t))<1.e-12
out=dict(P=str(s.factor(P)),t=t,gaps=[gaps(y) for y in (.30,t,.50)])
print(out)
(p/'closing.json').write_text(json.dumps(out,indent=1)+'\n')
