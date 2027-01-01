"""Exact operational tradeoff: syndrome channel environment encodes force Hessian."""
import json,math
from fractions import Fraction as F
import numpy as np
from itertools import combinations
vals=[-5,-2,0,1,2,4,5,7,7,8,9,10,12,13,15,15,17,19,20,22,23,25,28,33,35,44,55]
s=F(4,11);Delta=F(4);g=F(3,5)
def density(c):return np.array([[1,float(c)],[float(c),1]])/2
ans=[]
for a,b in combinations(sorted(set(vals)),2):
 c,d=F(a,55),F(b,55)
 tv=abs(c-d)/2
 h1=-2*g*g*(c-s*s)/Delta;h2=-2*g*g*(d-s*s)/Delta
 assert tv==Delta*abs(h1-h2)/(4*g*g)
 rho,eta=density(c),density(d)
 numerical_tv=float(sum(abs(np.linalg.eigvalsh(rho-eta)))/2)
 assert abs(numerical_tv-float(tv))<1e-12
 rootf=(math.sqrt(float((1+c)*(1+d)))+math.sqrt(float((1-c)*(1-d))))/2
 # Explicit Schmidt-aligned syndrome recovery: phi_c,phi_d are purifications
 # in the same environment X eigenbasis and common recovery syndrome labels.
 phi=lambda z:np.diag([math.sqrt(float((1+z)/2)),math.sqrt(float((1-z)/2))])
 x,y=phi(c),phi(d)
 assert abs(np.trace(x.T@y)-rootf)<1e-12
 ans.append(dict(labels=[a,b],environment_trace_distance=str(tv),mixed_force_Hessian_difference=str(abs(h1-h2)),root_fidelity=rootf,best_recovered_qubit_entanglement_fidelity=(1+rootf)/2))
w=min(ans,key=lambda q:q['best_recovered_qubit_entanglement_fidelity'])
assert w['labels']==[-5,55] and w['environment_trace_distance']=='6/11'
out=dict(all_pairs=ans,worst_pair=w,exact_worst_fidelity_expression='(1+sqrt(5/11))/2',derivation='trace-distance equality and Schmidt-aligned recovery')
open('tradeoff.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps(w,indent=2))
