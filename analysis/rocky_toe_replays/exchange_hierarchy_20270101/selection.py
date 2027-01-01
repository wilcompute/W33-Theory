from vacuum import *
import sympy as s
from itertools import product
from sectors import t
# Exact enumeration of all closed six-port strings with identity record
loops=[]
for seq in product(range(4),repeat=6):
    if any(seq[j]==seq[j-1] for j in range(6)):continue
    if np.array_equal(np.linalg.multi_dot([t[i] for i in seq]),np.eye(5)):
        loops.append(seq)
assert len(loops)==12 and all(q==q[:2]*3 for q in loops)
u=s.Symbol("u")
v=u*(1-u)
F=((1-u**2)**3+(1-(1-u)**2)**3)/(5-2*v)**3
assert s.cancel(F-s.Rational(1,125)-3*v*(86*v**2-145*v+50)/(125*(5-2*v)**3))==0
a,b=coins(1,0)
assert np.allclose((2*np.outer(n,n)-np.eye(3))@a,b)
# product laws at arbitrary, reflected, and probability-balanced inputs
rows=[]
for j in range(2,8):
    r=2.**(-j)
    for tag,pair in [('reflection',coins(r,0)),('probability',[np.sqrt((1+sg*r*np.array([1,-1,0]))/3) for sg in [-1,1]]),('free',[n,np.array([1+r,1,1])/np.linalg.norm([1+r,1,1])])]:
        a,b=pair
        g=gaps(a,b)
        m=np.linalg.norm(a-b)/2
        assert np.isclose(np.prod(g[3][::4]),m**4/4,rtol=1.e-6,atol=1.e-18)
        if tag=='reflection':
            assert np.isclose(np.prod(g[4][::4]),m**5/64,rtol=.001,atol=1.e-16)
        rows.append([tag,r,m,min(g[3]),min(g[4])])
(p/'selection.json').write_text(json.dumps(rows,indent=1)+'\n')
