"""Outward-rounded integer interval certificate for unrestricted exceptional RG.
No floating arithmetic in proof; compressed matrices derived in unrestricted_rg."""
from fractions import Fraction as F
from math import isqrt
import json
S=10**40
class I:
    def __init__(self,x=0,hi=None):
        if hi is not None:self.lo,self.hi=x,hi;assert x<=hi;return
        if isinstance(x,I):self.lo,self.hi=x.lo,x.hi;return
        a=F(x)*S;self.lo=a.numerator//a.denominator;self.hi=-((-a.numerator)//a.denominator)
    def __add__(self,y):
        y=I(y);return I(self.lo+y.lo,self.hi+y.hi)
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,y):return self+-I(y)
    def __mul__(self,y):
        y=I(y);v=[a*b for a in (self.lo,self.hi) for b in (y.lo,y.hi)];return I(min(v)//S,-((-max(v))//S))
    def __truediv__(self,y):
        y=I(y);assert y.lo*y.hi>0,('interval zero pivot',y.lo/S,y.hi/S)
        return self*I(S*S//y.hi,-((-S*S)//y.lo))
    def sqrt(self):
        assert self.lo>=0,('negative sqrt',self.lo/S)
        a=isqrt(self.lo*S);b=isqrt(self.hi*S);return I(a,b+(b*b<self.hi*S))
    def ab(self):return max(abs(self.lo),abs(self.hi))
    def out(self):return [str(F(self.lo,S)),str(F(self.hi,S))]
class D:
    def __init__(self,x=0,d=None):
        if isinstance(x,D):self.x=x.x;self.d=x.d;return
        self.x=I(x);self.d=tuple(I(a) for a in (d if d is not None else [0,0,0]))
    def __add__(self,y):
        y=D(y);return D(self.x+y.x,[a+b for a,b in zip(self.d,y.d)])
    __radd__=__add__
    def __neg__(self):return D(-self.x,[-a for a in self.d])
    def __sub__(self,y):return self+-D(y)
    def __rsub__(self,y):return D(y)+-self
    def __mul__(self,y):
        y=D(y);return D(self.x*y.x,[a*y.x+self.x*b for a,b in zip(self.d,y.d)])
    __rmul__=__mul__
    def __truediv__(self,y):
        y=D(y);v=self.x/y.x;return D(v,[(a-v*b)/y.x for a,b in zip(self.d,y.d)])
    def __rtruediv__(self,y):return D(y)/self
    def sqrt(self):
        v=self.x.sqrt();return D(v,[a/(v*I(2)) for a in self.d])
    def __pow__(self,n):
        assert n>=0 and int(n)==n
        z=D(1)
        for _ in range(n):z=z*self
        return z
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def trans(A):return list(map(list,zip(*A)))
def mm(A,B):return [[dot(r,c) for c in trans(B)] for r in A]
def zeros(n,m):return [[D(0) for _ in range(m)] for _ in range(n)]
def solve(A,b):
    A=[r.copy()+[x] for r,x in zip(A,b)];n=len(A)
    for k in range(n):
        assert A[k][k].x.lo>0,('nonpositive pivot',k,A[k][k].x.out())
        for i in range(k+1,n):
            f=A[i][k]/A[k][k]
            for j in range(k+1,n+1):A[i][j]=A[i][j]-f*A[k][j]
    x=[D(0)]*n
    for k in range(n-1,-1,-1):x[k]=(A[k][-1]-dot(A[k][k+1:n],x[k+1:]))/A[k][k]
    return x
def w(r):
    q=2*r-8;n=4*r;k=144-q*q+10*q
    return [F(k,160),(F(n*(n+2),8)-F(k,16))/126,(F(n*(n-1),2)-F(n*(n+2),8))/360]
q=list(range(-8,9,2));a2=[(144-x*x-10*x)*(144-y*y+10*y) for x,y in zip(q,q[1:])];a=[D(v).sqrt() for v in a2]
def ground_interval(beta,eps):
    def count(x):
        p0=F(1);p1=-144+beta*q[0]**2-x;assert p1
        n=int(p1<0)
        for k in range(1,9):
            p2=(-144+beta*q[k]**2-x)*p1-eps*eps*a2[k-1]*p0;assert p2
            n+=p2*p1<0;p0,p1=p1,p2
        return n
    lo,hi=F(-500),F(0)
    assert count(lo)==0 and count(hi)>0
    for _ in range(150):
        m=(lo+hi)/2
        if count(m):hi=m
        else:lo=m
    return lo,hi
def evaluate(center,rad):
    b,e,t=[D(I(I(x-rad).lo,I(x+rad).hi),[int(i==j) for j in range(3)]) for i,x in enumerate(center)]
    lo,hi=ground_interval(*center[:2]);err=368*rad
    EE=I(I(lo-err).lo,I(hi+err).hi)
    def ground(E):
        v=[D(1)]
        for k in range(4):
            y=(E+144-b*q[k]**2)*v[-1]
            if k:y=y-e*a[k-1]*v[-2]
            v.append(y/(e*a[k]))
        v=v+v[-2::-1];norm=dot(v,v).sqrt();return [x/norm for x in v]
    tmp=ground(D(EE));dE=[sum((x.x*x.x*I(k*k) for x,k in zip(tmp,q)),I(0)),sum((I(2)*z.x*x.x*y.x for z,x,y in zip(a,tmp,tmp[1:])),I(0)),I(0)]
    E=D(EE,dE);g=ground(E)
    def mat(di,off):
        H=zeros(len(di),len(di))
        for i,v in enumerate(di):H[i][i]=v
        for i,v in enumerate(off):H[i][i+1]=H[i+1][i]=v
        return H
    norm=[D(F(8-r,8)).sqrt() for r in range(8)]
    H=mat([-F(525,4)+b*(F(k)+F(1,2))**2+F(3,4)*t-E for k in q[:-1]], [e*a[r]*norm[r+1]/norm[r] for r in range(7)])
    v=[x*y for x,y in zip(norm,g)];ov=solve(H,v);hp=[x/y for x,y in zip(ov,norm)]+[D(0)];hm=hp[::-1]
    s=32*dot(v,ov);rr=32*dot(ov,ov)
    HS=mat([-144+b*k*k-E for k in q],[e*z for z in a])
    for i in range(9):
        for j in range(9):HS[i][j]+=g[i]*g[j]
    def neutral(c,spin,div):
        n=[D(r*(8-r)*div).sqrt() for r in range(1,8)]
        H=mat([-c+b*k*k+t*spin-E for k in q[1:8]], [e*a[r]*F(r,r+1)*n[r]/n[r-1] for r in range(1,7)])
        v=[(hp[r]+hm[r])*n[r-1] for r in range(1,8)];return dot(v,solve(H,v))
    nr=[neutral(124,2,F(1,30)),neutral(120,0,F(3,140)),neutral(116,2,F(1,84))]
    def charged(k,c,spin,ss):
        L=[];right=[];starts=[0]
        for r in range(8):
            u,z=w(8-r)[k],w(r+1)[k];cross2=F(ss*ss*a2[r],7680**2)
            det=u*z-cross2;assert det>=0
            if u:
                l=D(u).sqrt();m=ss*a[r]/7680/l
                if det:
                    n=D(det/u).sqrt();M=[[l,m],[D(0),n]];R=[[1/l,-m/(l*n)],[D(0),1/n]]
                else:M=[[l,m]];R=[[1/l],[D(0)]]
            else:
                assert z and not cross2;M=[[D(0),D(z).sqrt()]];R=[[D(0)],[1/M[0][1]]]
            L.append(M);right.append(R);starts.append(starts[-1]+len(M))
        n=starts[-1];assert n==[8,14,14][k]
        H=zeros(n,n);v=[D(0)]*n;z=[D(0)]*n
        for r in range(8):
            start=starts[r];M=L[r]
            for i,row in enumerate(M):
                H[start+i][start+i]=-c+b*(q[r]+1)**2+t*spin-E
                v[start+i]=row[0]*hp[r];z[start+i]=row[1]*hm[r+1]
            if r==7:continue
            X=mm(mm(L[r+1],[[a[r],D(ss)],[D(0),F(r,r+2)*a[r+1]]]),right[r])
            for i,row in enumerate(X):
                for j,val in enumerate(row):H[starts[r+1]+i][start+j]=H[start+j][starts[r+1]+i]=e*val
        y=solve(H,v);zz=solve(H,z);return [dot(v,y),dot(z,zz),dot(v,zz)]
    ch=[charged(0,135,0,48),charged(1,119,0,0),charged(2,119,2,8)]
    samples=[(0,[10,126,360],[0,0,0],[0,0,0]),(2,[F(39,4),F(441,4),315],[1,0,0],[F(27,2),F(63,4),F(63,2)]),(2,[F(35,4),F(445,4),315],[0,1,0],[F(15,2),F(55,4),F(75,2)]),(2,[F(35,4),F(441,4),316],[0,0,1],[F(33,4),F(49,4),F(77,2)])]
    out=[]
    for nf,cp,an,ne in samples:
        h=[32*F(k+8,16)*hm[r]+nf*((1-F(k+8,16))*hp[r]-F(k+8,16)*hm[r]) for r,k in enumerate(q)]
        hg=dot(h,g);h=[x-hg*y for x,y in zip(h,g)];scalar=dot(h,solve(HS,h))
        out.append(s*rr-scalar-dot(ne,nr)-4*sum(x*y[1]+z*y[0] for x,z,y in zip(cp,an,ch)))
    E0,E10,E126,E360=out;aa=(E10-E126)/16;dd=(E360-E126)/2;bb=(E0-E126-25*aa)/15
    ee=-4*(ch[0][2]*48*10+ch[2][2]*8*360)/7680
    return [-bb/aa,-ee/aa,-dd/aa],aa
def run():
    center=list(map(F,['0.921849807657362','0.4614700373644869','-0.15375712562714414']))
    rad=F(1,10**10)
    at,scale=evaluate(center,F(0));box,boxscale=evaluate(center,rad)
    residual=max((x.x-I(c)).ab() for x,c in zip(at,center))
    contraction=max(sum(v.ab() for v in x.d) for x in box)
    assert contraction<F(1,2)*S
    assert F(residual,S)+F(contraction,S)*rad<rad
    assert scale.x.hi<0 and boxscale.x.hi<0
    # Full microscopic 64-mode gap at the certified exact fixed point.
    # Bath gap >=153/25 by rational Sturm+Weyl in unrestricted_rg.
    gap=F(153,25);gmin=F(467,10**7)
    assert -F(boxscale.x.hi,S)>gmin
    # PT²P=16I by symmetry and half occupation; ||T||=32.
    # A=R^1/2 QTP, B=R^1/2 QTQ R^1/2. Then ||A||²<=s, ||B||<=b.
    s=16/gap;b=32/gap;r=1/gap;tmax=F(1,10000);emax=F(100)
    d=(s+emax*tmax*tmax)*r;rho=b+d*tmax
    assert rho*tmax<1
    rem=s*(emax*r+d*d+3*b*b*d+d**3*tmax*tmax+rho**4/(1-rho*tmax))
    assert rem<2500
    # Whole H4 spectrum in [-73,73], enough room for Feshbach inertia.
    assert s*s*r+s*b*b<73
    microgap=gmin*gap-5000*tmax*tmax
    assert microgap>F(235,10**6)
    micro=dict(t_max=str(tmax),bath_gap_lower=str(gap),induced_scale_lower=str(gmin),
        remainder_bound='2500*t^6',global_gap_lower_coefficient=str(microgap),
        scope='actual two-cell 64-mode bath+probe bare hopping, fixed-point bath; finite microscopic unique ground and gap >= coefficient*t^4')
    return dict(microscopic_gap=micro,center=list(map(str,center)),radius=str(rad),map_at_center=[x.x.out() for x in at],
        derivative_intervals=[[v.out() for v in x.d] for x in box],residual_upper=str(F(residual,S)),
        contraction_upper=str(F(contraction,S)),negative_scale_interval=scale.x.out(),negative_scale_box_interval=boxscale.x.out(),
        scope='exact outward-rounded integer intervals and rational Sturm; conditional on compressed ladder identities and exact static contractions; local Banach fixed point')
if __name__=='__main__':print(json.dumps(run(),indent=2))
