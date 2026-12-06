from fractions import Fraction as Q
from random import Random
r=Random(55219)
def draw(): return Q(r.randrange(-7,8),11)
def poly(x,c): return sum(a*x**j for j,a in enumerate(c))
def diff(x,c): return sum(j*a*x**(j-1) for j,a in enumerate(c) if j)
for _ in range(900):
    x=draw()
    a,b=draw()/3,draw()/3
    jp=1/(1+a*x)**2; jm=-1/(1+b*x)**2
    jpp=-2*a/(1+a*x)**3; jmm=2*b/(1+b*x)**3
    q=-jp*jm; qp=-jpp*jm-jp*jmm
    u,v,z=([draw() for j in range(3)] for i in range(3))
    U,V,Z=[poly(x,c) for c in (u,v,z)]
    Up,Vp,Zp=[diff(x,c) for c in (u,v,z)]
    p,px,f,fx,fxx=[draw() for _ in range(5)]
    pot=f*f/2+f**4/3; potf=f+4*f**3/3
    h=(p*p+fx*fx)/2+q*pot
    hp=p*px+fx*fxx+qp*pot+q*potf*fx
    dq=-(Vp*jp+V*jpp)*jm-jp*(Vp*jm+V*jmm)
    dh=p*(Vp*p+V*px)+fx*(Vp*fx+V*fxx)+dq*pot+q*potf*V*fx
    assert dh==V*hp+2*Vp*h
    def dqnormal(U,Up): return -(Up*jp+U*jpp)*jm+jp*(Up*jm+U*jmm)
    dqu,dqz=dqnormal(U,Up),dqnormal(Z,Zp)
    assert dqu==U*q*(jpp/jp-jmm/jm)
    assert (U*dqz-Z*dqu)*pot==0
    assert (-(Up*fx+U*fxx)+U*q*potf)*Z*p-U*p*(-(Zp*fx+Z*fxx)+Z*q*potf)==(U*Zp-Z*Up)*p*fx
for j in range(-20,21):
    x=Q(j,20); q=1/(1+x/4)**2; qp=-Q(1,2)/(1+x/4)**3
    assert x*qp+2*q==2/(1+x/4)**3>0
print("900 exact density, reciprocal cross-term and scalar bracket trials; 41 sign witness checks")
