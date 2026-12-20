"""Continuation to strict interior phase values with a hard mass ceiling."""
from mass_window import *
from scipy.optimize import minimize
def solve(frame,start):
    W=decode(frame['W']);U=decode(frame['U'][start['sign']])
    p=start['p'];rows=[]
    def metrics(p):return obs(W,U,p)
    def cost(p):return np.linalg.norm((metrics(p)[0]-frame['T'])/frame['E'])**2
    for d in [209.9,209,207,205,200,195,190,185,180.1]:
        q=minimize(cost,p,method='SLSQP',constraints=[dict(type='eq',fun=lambda x:metrics(x)[1]-d),dict(type='ineq',fun=lambda x:89.9-metrics(x)[2])],options=dict(maxiter=400,ftol=1e-10))
        o,t,s=metrics(q.x)
        if abs(t-d)<1e-5 and s<90:
            p=q.x
            rows.append(dict(success=bool(q.success),p=p.tolist(),sign=start['sign'],delta=t,total=s,cost=cost(p),pulls=((o-frame['T'])/frame['E']).tolist()))
    return rows
if __name__=='__main__':
    data=json.load(open('flavor_frames.json'));starts=json.load(open('mass_window.json'))
    print(json.dumps({k:solve(v,starts[k][0]) for k,v in data.items()},indent=2))
