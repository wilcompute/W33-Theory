"""Infinite K4 crystal diagonal Green function and inverse-square test on an axis."""
import numpy as np,json
from scipy.special import roots_legendre

def axial(n,m):
    t,w=roots_legendre(n)
    t=(t+1)/2
    w=w/2
    u,v=t[:,None],t[None,:]
    x,y=np.pi*u/2,np.pi*u*v/2
    c=np.cos(x)*np.cos(y)
    # det(3I-A) = 4 (p-cos z) (b+cos z), x,y,z=twice the physical wavevector.
    g=np.sqrt(9*c*c+8-.5*(np.cos(2*x)+np.cos(2*y)))
    p,b=g-3*c,g+3*c
    dp=(6*(np.sin((x+y)/2)**2+np.sin((x-y)/2)**2)+np.sin(x)**2+np.sin(y)**2)/(b+1)
    a=np.sqrt(dp*(2+dp))
    d=np.sqrt((b-1)*(b+1))
    W=w[:,None]*w[None,:]*u/(2*(p+b))
    R=W*(18-2*c*p)/a
    S=W*(18+2*c*b)/d
    return np.array([np.sum(R/(p+a)**(2*j)+S/(b+d)**(2*j)) for j in m])

def returns(n=64):
    # Independent finite-volume check at the origin with phase-shifted midpoints.
    i,j,k=np.meshgrid(*([2*np.pi*(np.arange(n)+.5)/n]*3),indexing='ij')
    det=30-24*np.cos(2*i)*np.cos(2*j)*np.cos(2*k)-2*(np.cos(4*i)+np.cos(4*j)+np.cos(4*k))
    return float(np.mean((18-2*np.cos(2*i)*np.cos(2*j)*np.cos(2*k))/det))

def main():
    js=sorted({0}|{i+j for i in (1,2,4,8,16,32,64) for j in (0,1)})
    X,Y=[axial(n,js) for n in (220,360)]
    assert np.max(abs(X-Y))<1e-9
    G=dict(zip(js,Y))
    tests=[]
    for j in js[1:]:
        if j+1 not in G:continue
        r=4*j
        force=(G[j]-G[j+1])/4
        tests.append([r,float(G[j]),float(force),float(force*r*(r+4)*np.pi/2),
                      float((G[j]*r*np.pi/2-1)*r*r)])
    assert all(row[2]>0 for row in tests)
    assert abs(tests[-1][3]-1)<.001
    print(json.dumps(dict(G0=G[0],return_probability=1-1/(3*G[0]),
        quadrature_delta=float(max(abs(X-Y))),midpoint_G0=[returns(i) for i in [16,32,64]],
        r_G_secant_ratio_correction=tests)))
if __name__=='__main__':main()
