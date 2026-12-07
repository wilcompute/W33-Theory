"""Off-shell mixed metric-source responses; only NumPy required."""
import numpy as np
from math import pi

x=np.arange(2048)*2*pi/2048
F=1+.25*np.cos(x)+.2*np.sin(2*x)

def mode(k, sine=False):
    f=(np.sin if sine else np.cos)(k*x)
    p=k*(np.cos(k*x) if sine else -np.sin(k*x))
    return np.array([f,p,-k*k*f])

def action(eta, eps, f, g, weights):
    v=eta*f+eps*g
    f0=1+v[:,0]
    assert np.min(f0)>0
    A=v[:,1]/f0
    B=v[:,2]/f0
    ric=np.vstack((-B.sum(axis=0),-B-A*(A.sum(axis=0)-A)))
    R=ric.sum(axis=0)
    return np.mean(F*np.prod(f0,axis=0)*
                   (weights[0]*R*R+weights[1]*np.sum(ric*ric,axis=0)))

def rectangle(h,f,g,weights):
    return (action(h,h,f,g,weights)-action(h,-h,f,g,weights)
            -action(-h,h,f,g,weights)+action(-h,-h,f,g,weights))/(4*h*h)

def vec(coeff, f):
    return np.asarray(coeff)[:,None,None]*f

if __name__=="__main__":
    for k in (2,3,5,9):
        for gap,sine,c in ((0,False,8.),(1,False,1.),(2,True,.8),(3,False,0.)):
            n,s=mode(k),mode(k+gap,sine)
            expected=c*k*k*(k+gap)**2
            f=vec((1,0,0),n);g=vec((0,1,1),s)
            out=[rectangle(h,f,g,(1.,0.)) for h in (.001,.0005,.00025)]
            print("modes, sine, expected, results:",k,k+gap,sine,expected,*[float(t) for t in out])
            scale=max(1,k*k*(k+gap)**2)
            assert abs(out[-1]-expected)<2e-5*scale
    n=mode(5);s=mode(6)
    print("coefficient separation / mean(F n''s''):")
    c=np.mean(F*n[2]*s[2])
    for controls, exact in (((vec((1,0,0),n),vec((0,1,1),s)),(16.,4.)),
                            ((vec((0,1,-1),n),vec((0,1,-1),s)),(0.,4.))):
        out=[rectangle(.0001,*controls,w)/c for w in ((1.,0.),(0.,1.))]
        print(out,exact)
        assert np.max(np.abs(np.array(out)-exact))<2e-4
