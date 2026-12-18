"""Finite winding potential on a circle. Einstein-frame radius test."""
from pathlib import Path
import json
from scipy.special import zeta
from scipy.optimize import brentq
import numpy as np
c=3/(64*np.pi**6)
n=np.arange(1,257,dtype=float)
def profile(x):
    a=n*x
    return np.array([np.sum(np.exp(-a)*f/n**5) for f in
                     [1+a+a*a/3,-a*a*(1+a)/3,a*a*(a*a-2*a-2)/3]])
def solve(N,r,extra=0):
    def vals(x):
        B=4*N*profile(x*r)-80*profile(x)
        B[0]+=(13-extra)*zeta(5)
        return B
    def f(x):return vals(x)@[-6,1,0]
    grid=np.geomspace(.01,30,128)
    y=[f(x) for x in grid]
    out=[]
    for i in range(1,len(grid)):
        if y[i-1]*y[i]>=0:continue
        x=brentq(f,grid[i-1],grid[i])
        B=vals(x)
        curv=B@[36,-12,1]
        out.append(dict(x=x,B=B[0],curv=curv))
    return out
if __name__=='__main__':
    rows=[]
    for r in [1.1,1.2,1.25,4/3,1.5,1.6,1.75,2,2.5,3]:
        for N in range(17,101):
            s=solve(N,r)
            if any(t['B']>0 and t['curv']>0 for t in s):rows.append(dict(N=N,r=r,roots=s))
    print(len(rows))
    for row in rows:
        t=row["roots"][0]
        t["range_um"]=.1973269804*(c*t["B"]/2.5186046135e-11)**.25
        t["radion_over_H0"]=np.sqrt(2*.685*t["curv"]/t["B"])
        row["adding_graviton"]=solve(row["N"],row["r"],5)
    print(rows[0], min(x["roots"][0]["range_um"] for x in rows),max(x["roots"][0]["range_um"] for x in rows))
    retry=[]
    for N in range(17,101):
        roots=solve(N,1.5,5)
        if any(t["B"]>0 and t["curv"]>0 for t in roots):retry.append([N,roots])
    print("retuned",retry)
    rows=dict(original=rows,gravity_r_1_5=retry)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
