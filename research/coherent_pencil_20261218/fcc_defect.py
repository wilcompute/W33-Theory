"""Infinite FCC Green function by analytic elimination and independent order checks."""
from itertools import product,combinations
from scipy.special import roots_legendre
import numpy as np,json

def table(n,points):
    t,w=roots_legendre(n)
    t=(t+1)/2
    w=w/2
    # Reflect through (pi/2,pi/2,pi/2) to the triangle x+y<=pi;
    # apply the Duffy map x=pi*u*v,y=pi*u*(1-v) at its singular corner.
    u,v=t[:,None],t[None,:]
    x,y=np.pi*u*v,np.pi*u*(1-v)
    a,b=np.cos(x),np.cos(y)
    A=3-a*b
    B=a+b
    # A-B=(1-a)(1+b)+2(1-b)
    delta=np.sqrt((2*np.sin(x/2)**2*(1+b)+4*np.sin(y/2)**2)*(A+B))
    r=B/(A+delta)
    weight=w[:,None]*w[None,:]*u/(2*delta)
    def value(i,j,k):
        assert (i+j+k)%2==0
        return float(np.sum(weight*np.cos(i*x)*np.cos(j*y)*r**abs(k)))
    return np.array([value(*p) for p in points])

def main():
    V=np.array([v for v in product((-1,1),repeat=3) if np.prod(v)==1])
    W=[tuple((v-w)//2) for v in V for w in V if list(v)!=list(w)]
    assert len(set(W))==12 and np.array_equal(np.array(W).T@np.array(W),8*np.eye(3))
    points=[(0,0,0),(1,1,0)]
    centers=[(0,0,0),(4,2,0),(6,3,1),(9,7,4)]
    for p in centers:
        points.extend([p]+[tuple(np.array(p)+w) for w in W])
    axes=[(1,0,0),(1,1,0),(1,1,1)]
    rays=[tuple(j*a for a in v) for v in axes for j in [4,8,16,32,64,128]]
    points+=rays+[(0,0,j) for j in range(0,133,2)]
    points=list(dict.fromkeys(points))
    a,b=[table(n,points) for n in [240,360]]
    err=float(max(abs(a-b)))
    G=dict(zip(points,b))
    resid=[float(12*G[p]-sum(G[tuple(np.array(p)+w)] for w in W)-(p==(0,0,0))) for p in centers]
    assert max(map(abs,resid))<1e-9 and err<1e-9
    rows=[]
    for p in rays:
        r=float(np.linalg.norm(p))
        coeff=(9-15*sum((i/r)**4 for i in p))/48
        rows.append([p,G[p],float((8*np.pi*r*G[p]-1)*r*r),coeff])
    forces=[]
    for j in [4,8,16,32,64]:
        # exact 1/r secant uses (r^2-1) for midpoint r=j+1
        r=j+1
        F=(G[0,0,j]-G[0,0,j+2])/2
        forces.append([r,float(F),float(8*np.pi*(r*r-1)*F)])
    print(json.dumps(dict(origin=G[0,0,0],escape=1/(12*G[0,0,0]),residuals=resid,
        order_difference=err,asymptotics=rows,secants=forces)))
if __name__=='__main__':main()
