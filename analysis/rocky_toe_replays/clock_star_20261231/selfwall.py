"""Mean-field walk. Link n has right mover at n and left mover at n-1."""
import numpy as np,json

def field(z):
    return 2*np.cumsum((abs(z)**2).sum(1))[:-1]-1

def tick(z,m,g):
    s=g*m
    c=np.sqrt(1-s*s)
    y=np.empty_like(z)
    y[1:,0]=c*z[:-1,0]-s*z[1:,1]
    y[:-1,1]=s*z[:-1,0]+c*z[1:,1]
    y[0,0]=z[0,1];y[-1,1]=z[-1,0]
    return y,m+2*(abs(y[:-1,1])**2-abs(z[:-1,0])**2)

def profile(x,g,center):
    k=np.arctanh(g)
    # stable difference of adjacent tanh values
    p=np.sqrt(np.sinh(k)/(np.cosh(k*(x-center+.5))*np.cosh(k*(x-center-.5))))/2
    return np.c_[p,p].astype(complex)

def run():
    x=np.arange(-320,321)
    rows=[]
    for g in (.2,.5,.8):
        for center in (0,.37):
            v=profile(x,g,center)
            m=field(v)
            w,b=tick(v,m,g)
            assert np.linalg.norm(w-v)<1e-12
            rows.append([g,center,float(np.linalg.norm(w-v)),float(np.max(abs(b-m)))])
    trials=[]
    for g in (0.,.2,.5,.8):
        for kind in ('point','broad','perturbed'):
            if kind=='point':
                v=np.zeros((len(x),2),complex);v[320,:]=1/np.sqrt(2)
            if kind=='broad':v=np.c_[np.exp(-x*x/32),np.exp(-x*x/32)].astype(complex)
            if kind=='perturbed':
                v=profile(x,g or .5,.37);v[321,0]*=np.exp(.01j)
            v/=np.linalg.norm(v)
            m=field(v)
            saved=[]
            for n in range(256):
                v,m=tick(v,m,g)
                assert np.max(abs(field(v)-m))<1e-11 and abs(np.linalg.norm(v)-1)<1e-12
                if n in (15,63,127,255):
                    prob=(abs(v)**2).sum(1)
                    saved.append([n+1,float(prob[abs(x)<=10].sum()),float(np.sqrt(prob@(x*x)))])
            trials.append(dict(g=g,kind=kind,samples=saved))
    return dict(exact=rows,trials=trials)
if __name__=='__main__':print(json.dumps(run(),indent=2))
