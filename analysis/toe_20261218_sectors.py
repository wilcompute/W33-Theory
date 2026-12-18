"""Crepant Hodge count and necessary local shifted momentum tests in Pass 12980."""
import numpy as np,json,itertools
from pathlib import Path
from collections import Counter
# Fixed loci upstairs at each of the three nonfree cyclic subgroups
# Number of rational curves, isolated points. tau acts freely on components.
fixed=[(6*3,9*3),(0,3*3),(0,3*3)]
chi=sum(8*(2*c+p) for c,p in fixed)//9
exceptional=[(2*c+p)//3 for c,p in fixed]
h11=20-12+1+sum(exceptional)
assert chi==72 and h11==36
# Doubled E8 coordinates. x=2s, y=2P, local squared norm multiplied by 9.
def shell(x,cap):
    for parity in [0,1]:
        def rec(i,r,y):
            if i==8:
                if sum(y)%4==0:yield int((4*cap-r)//4),tuple(3*a+b for a,b in zip(y,x))
                return
            for a in range(-8+parity,9,2):
                z=r-(3*a+x[i])**2
                if z>=0:yield from rec(i+1,z,y+[a])
        yield from rec(0,4*cap,[])
Z=np.zeros(8,int)
roots=np.array([v for n,v in shell(Z,18) if n==18])//3
print(len(roots));assert len(roots)==240
a=2*np.array([1,-1,0,0,0,0,0,0])
b=2*np.array([1,1,-2,0,0,0,0,0])
c=2*np.array([0,0,0,1,1,-2,0,0])
E=roots[(roots@a==0)&(roots@b==0)]
def central(R,x):return R[R@x%12==0]
assert len(E)==72 and len(central(E,c))==18
S=2*np.array([0,0,0,1,1,1,1,0])
H=2*np.array([0,0,0,1,-1,-1,1,0])
assert H@S==0 and H@H==S@S==16
def shells(x,cap):
    assert sum(x)%4==0 and len(set(x%2))==1 and max(abs(x))<=10
    return Counter(n for n,v in shell(x,cap))
def audit(x,y,cap):
    left=list(shell(x,cap));right=shells(y,cap)
    allowed=[(n,v,m,k) for n,v in left for m,k in right.items() if n+m<=cap and (cap-n-m)%6==0]
    charged=sum(k for n,v,m,k in allowed if (E@v!=0).any())
    return dict(left=dict(shells(x,cap)),right=dict(right),visible_roots=len(central(roots,x)),pairs=sum(k for n,v,m,k in allowed),nonzero_E6_projection=charged)
cases={'curves':audit(a,a+S,14),'regular_point':audit(a,S,12),'regular_hidden_centre':audit(a,b+S,12),'scalar_point':audit(b,a+S,12),'trivial_point':audit(Z,a+S,12)}
assert all(v['nonzero_E6_projection']==0 for v in cases.values())
for u in [-1,1]:
    cases[str(u)]=audit(a+u*c,a+S+u*H,12)
out=dict(chi=chi,h11=h11,h21=h11-chi//2,exceptional=exceptional,hidden_common_roots=len(central(central(E,S),H)),cases=cases)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
R=central(E,c)
sets=[]
while len(R):
    sel=np.any(R@R[:1].T!=0,axis=1)
    while True:
        z=np.any(R@R[sel].T!=0,axis=1)
        if np.array_equal(z,sel):break
        sel=z
    sets.append(R[sel]);R=R[~sel]
assert list(map(len,sets))==[6]*3
for u in [-1,1]:
    v=np.array([v for n,v in shell(a+u*c,8) if n==8])
    print([len(np.unique(v@r.T,axis=0)) for r in sets],Counter(tuple(int((r@x!=0).any()) for r in sets) for x in v))
    print([w for n,w in shell(a+S+u*H,4)])
print(out['hidden_common_roots'])
def vec(x,n):
    return [np.array(v) for k,v in shell(x,n) if k==n]
A,B=vec(a+c,8),vec(a-c,8)
assert {tuple(E@v) for v in A}=={tuple(-E@v) for v in B}
Y,Z1=vec(a+S+H,4)[0],vec(a+S-H,4)[0]
assert (E@(Y+Z1)!=0).any()
out['mixed']=dict(visible_conjugate=True,hidden_pair_charge=(Y+Z1).tolist(),triplet_dimensions=[3,3,3])
# Enumerate all minimal E6 hidden shifts of norm 4, orthogonal mod 3.
W=[v//3 for v in vec(np.zeros(8,int),36) if v@a==v@b==0]
print(len(W))

