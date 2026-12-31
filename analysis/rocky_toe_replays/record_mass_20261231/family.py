"""Fixed-charge comparison and a differential first-law test."""
from star import solve,np,json
from scipy.optimize import brentq
def run():
    def root(lo,hi):
        x=brentq(lambda a:solve(a)['charge']-.64,lo,hi,xtol=1e-11)
        return solve(x)
    pair=[root(.10,.25),root(.35,.5)]
    assert abs(pair[0]['ADM']-pair[1]['ADM'])>.0001
    checks=[]
    for a in [.05,.2,.3,.45]:
        d=.0002
        z=solve(a)
        f=[solve(a+i*d) for i in (-2,-1,1,2)]
        def deriv(k):return np.dot([1,-8,8,-1],[v[k] for v in f])/(12*d)
        err=deriv('ADM')-z['omega']*deriv('charge')
        fine=solve(a,32,5e-8)
        checks.append(dict(a=a,first_law=err,box_change=fine['ADM']-z['ADM']))
    return dict(pair=pair,checks=checks)
if __name__=='__main__':print(json.dumps(run(),indent=2))
