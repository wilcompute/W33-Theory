from fractions import Fraction as F
from random import Random

def val(h,x):
    a,b,c=h
    return (a*x+b)/(1+c*x)
def prime(h,x):
    a,b,c=h
    return (a-b*c)/(1+c*x)**2
def dprime(h,dh,x):
    a,b,c=h; da,db,dc=dh
    return ((da-db*c-b*dc)/(1+c*x)**2
            - 2*(a-b*c)*x*dc/(1+c*x)**3)
def pval(f,x):
    a,b,c=f
    return a+b*x+c*x*x
def vel(h,f):
    a,b,c=h; u,v,w=f
    d=c*u-v/2
    return a*v/2-b*w-a*d, a*u-b*v/2-b*d, c*v/2-w-c*d
def add(f,g): return tuple(x+y for x,y in zip(f,g))
def neg(f): return tuple(-x for x in f)
def lie(f,g):
    a,b,c=f; d,e,h=g
    return a*e-b*d, 2*(a*h-c*d), b*h-c*e
def reconstruct(xs,ys):
    eq=[[x,F(1),-x*y,y] for x,y in zip(xs,ys)]
    for j in range(3):
        k=next(i for i in range(j,3) if eq[i][j])
        eq[j],eq[k]=eq[k],eq[j]
        piv=eq[j][j]
        eq[j]=[x/piv for x in eq[j]]
        for i in range(3):
            if i!=j:
                r=eq[i][j]
                eq[i]=[x-r*y for x,y in zip(eq[i],eq[j])]
    return tuple(q[-1] for q in eq)
def pair(hs, fs, gs, x):
    return tuple(pval(f,x)*dprime(h,vel(h,g),x)-
                 pval(g,x)*dprime(h,vel(h,f),x)
                 for h,f,g in zip(hs,fs,gs))
def evaluate(hs,fs,x):
    return tuple(pval(f,x)*prime(h,x) for h,f in zip(hs,fs))
def det(a,b): return a[0]*b[1]-a[1]*b[0]

rng=Random(123481)
xs=(F(-1),F(0),F(1))
count=0
for i in range(160):
    hp=(F(rng.randrange(8,16),7),F(rng.randint(-2,2),7),F(rng.randint(1,3),9))
    hm=(F(rng.randrange(-16,-7),7),F(rng.randint(-2,2),7),F(rng.randint(-3,-1),11))
    hs=(hp,hm)
    assert all(reconstruct(xs,[val(h,x) for x in xs])==h for h in hs)
    def sample():
        return tuple(F(rng.randint(-6,6),rng.randint(1,7)) for _ in range(3))
    v,w,u,z=(sample() for _ in range(4))
    dv,dw=(v,v),(w,w)
    hu,hz=(u,neg(u)),(z,neg(z))
    DD,HH,DH=lie(v,w),lie(u,z),lie(v,u)
    for x in xs+(F(2,7),):
        assert pair(hs,dv,dw,x)==evaluate(hs,(DD,DD),x)
        assert pair(hs,hu,hz,x)==evaluate(hs,(HH,HH),x)
        assert pair(hs,dv,hu,x)==evaluate(hs,(DH,neg(DH)),x)
        count+=3
    ds=[tuple(val(h,y)-val(h,x) for h in hs) for x,y in zip(xs,xs[1:])]
    assert all(a*b<0 for a,b in ds)
    assert det(*ds)!=0
    # Fixed stencil forward d0=Y1−Y0: D–D at 0 with e0,e1
    # acquires d1, whose normal component is nonzero by that determinant.
    # H–D at 0 acquires −n1; in null coordinates its unnormalized
    # tangent dot with d0 is proportional to the same determinant.
print("Exact three-bracket rational checks:",count)
print("Curved node reconstruction and nonparallel stencil witnesses:",160)

