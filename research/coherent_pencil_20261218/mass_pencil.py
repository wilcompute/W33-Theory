"""Signed inverse-mass test. Decimal arithmetic before conversion to Chebyshev coefficients."""
import json,math,itertools,numpy as np
from decimal import Decimal as D,getcontext
from scipy.optimize import brentq
from pathlib import Path
getcontext().prec=60
t=json.load(open(Path(__file__).with_name('race_inputs.json')))
def F(signs,sines,z,ratios=t['ratios']):
    a,b,c=map(lambda x:D(str(x)),sines)
    x,y,w=[(1-i*i).sqrt() for i in [a,b,c]]
    m=2*a*x*b*y*c*D(str(z))
    V=[[x*x*w*w,a*a*w*w,c*c],[a*a*y*y+x*x*b*b*c*c+m,x*x*y*y+a*a*b*b*c*c-m,b*b*w*w],
       [a*a*b*b+x*x*y*y*c*c-m,x*x*b*b+a*a*y*y*c*c+m,y*y*w*w]]
    def mass(i):
        j,k=map(lambda l:D(str(l)),ratios[i:i+2])
        l=[D(1),signs[i]/j,signs[i+1]/(j*k)]
        return [p-sum(l)/3 for p in l]
    u,d=mass(0),mass(2)
    def mix(p,q):return sum(u[i]**p*d[j]**q*V[i][j] for i,j in itertools.product(range(3),repeat=2))
    A,B,C,f,g,h,k=[mix(*ij) for ij in [(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]]
    R=C*f-2*B*g+A*h
    S=C*g-2*B*h+A*k
    return float(S**3*f-3*S*S*R*g+3*S*R*R*h-R**3*k)
def run():
    a,b,c=t['sines'];z=math.cos(t['delta'])
    right=math.sqrt((1-a*a)*(1-b*b))*c/(a*b)
    gst=1/math.sqrt(t["ratios"][2]*(1-c*c))
    rows=[]
    for s in itertools.product([-1,1],repeat=4):
        def roots(a):
            p=np.polynomial.Chebyshev.interpolate(lambda v:np.array([F(s,[a,b,c],q) for q in v]),7)
            assert max(abs(p(q)-F(s,[a,b,c],q)) for q in [-1,0,z,1])<1e-12*max(abs(p.coef))
            return [float(q.real) for q in p.roots() if abs(q.imag)<1e-9 and abs(q.real)<=1]
        def scan(r):
            def func(v):return F(s,[v,b,c],math.sqrt((1-v*v)*(1-b*b))*c/(v*b) if r else z)
            grid=np.linspace(.18,.27,101);y=list(map(func,grid))
            return [brentq(func,l,h) for l,h,v,w in zip(grid,grid[1:],y,y[1:]) if v*w<0]
        rows.append(dict(signs=s,profile=profile(s),cos_delta=roots(a),gst_cos=roots(gst),s12=scan(False),right_s12=scan(True)))
    return dict(target_cos=z,right_cos=right,gst=gst,rows=rows)
def profile(s):
    from scipy.optimize import minimize
    scale=abs(F(s,t['sines'],1)-F(s,t['sines'],-1))
    def constraints(x):
        r=t['ratios']*np.exp(t['errors']*x[:4])
        y=np.linalg.solve(t['weight'],x[4:])
        a,b,c=t['sines']*np.exp(y[:3])
        z=math.cos(t['delta']+y[3])
        return np.array([F(s,[a,b,c],z,r)/scale,100*(a*math.sqrt(1-c*c)-1/math.sqrt(r[2])),z-math.sqrt((1-a*a)*(1-b*b))*c/(a*b)])
    out=[]
    for indices in [[0],[0,1],[0,2],[0,1,2]]:
        sol=minimize(lambda x:x@x,np.zeros(8),bounds=[(-10,10)]*8,method='SLSQP',constraints=dict(type='eq',fun=lambda x:constraints(x)[indices]),tol=1e-10)
        if not sol.success or max(abs(constraints(sol.x)[indices]))>1e-8:out.append(None);continue
        out.append(dict(indices=indices,cost=sol.fun,pulls=sol.x.tolist()))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
