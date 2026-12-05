import json
from scipy.optimize import brentq
from scipy.integrate import quad
from math import sqrt
def vals(x,b):
 d=x-.5
 return x+b*x**4*d**4,1+4*b*x**3*d**3*(2*x-.5)
def point(a,b):
 p=a**-3
 x=brentq(lambda x:sqrt(2*x)*vals(x,b)[1]-p,.5,max(.50001,p*p))
 P,Px=vals(x,b)
 rho=2*x*Px-P
 assert abs(a**3*sqrt(2*x)*Px-1)<1e-11
 return x,rho,P
out=[]
for a in (.999,.99,.97,.95,.9):
 row=[]
 for b in (0,1):
  x,r,P=point(a,b)
  t=quad(lambda a:1/(a*sqrt(point(a,b)[1]/3)),a,1)[0]
  row.append(dict(X=x,rho=r,pressure=P,H=sqrt(r/3),past_time=t))
 assert row[1]['rho']<row[0]['rho']
 out.append(dict(a=a,canonical=row[0],deformed=row[1]))
print(json.dumps(out,indent=2))
