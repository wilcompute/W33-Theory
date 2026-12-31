"""Bridge response, electromagnetic reduction and nonlinear shell reading."""
from bridge import *
def gap(H):return s.simplify(s.sqrt(s.trace(H)**2-4*H.det()))
def calculate():
    u,v,G,r=s.symbols('u v G r',positive=True)
    out=[]
    for t in combinations(range(6),3):
        if 0 not in t:continue
        P=sectors(t)
        E=[3*u*c+v*(s.Rational(3,4)+3*w) for c,w in product((0,1),repeat=2)]
        avg=lambda a:sum((x*y for x,y in zip(a,P)),s.zeros(2))
        assert gap(avg(E))==0
        second=gap(avg([x**2 for x in E]))
        shell=gap(avg([x-G*x*x/(2*r) for x in E]))
        assert s.simplify(second-18*u*v*gap(P[-1]))==0 and s.simplify(shell-G*second/(2*r))==0
        # Mixture y/6=+/-1/2 on the bridge. T3 uniform in each spin multiplet.
        counts={}
        for (c,w),H in zip(product((0,1),repeat=2),P):
            j=1+2*w
            for m in range(-j,j+1,2):
                for y in (-1,1):
                    key=c,(m+y)//2
                    counts[key]=counts.get(key,s.zeros(2))+H/(2*(j+1))
        extreme=counts[1,2]+counts[1,-2]
        assert extreme==P[3]/4
        assert all(gap(counts[0,q]+counts[1,q])==0 for q in range(-2,3))
        # Total variation between the two eigenstates of the joint effect.
        tv=sum(gap(H) for H in counts.values())/2
        assert tv==gap(P[3])/2
        out.append(dict(t=t,variance_gap=str(second),shell_gap=str(shell),
                        extreme=str(gap(extreme)),EM_total_variation=str(tv)))
    return out
if __name__=='__main__':print(json.dumps(calculate(),indent=2))
