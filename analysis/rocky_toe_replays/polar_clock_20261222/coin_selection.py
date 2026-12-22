"""Complete real type-symmetric scatter family and exact entropy ordering."""
from fractions import Fraction as F
import itertools,math,json
def family(a,b):
 d=a+b
 P=[[F(1,d)]*d for _ in range(d)]
 Pg=[[int(i<a and j<a)*(int(i==j)-F(1,a)) for j in range(d)] for i in range(d)]
 Pr=[[int(i>=a and j>=a)*(int(i==j)-F(1,b)) for j in range(d)] for i in range(d)]
 Pc=[[int(i==j)-P[i][j]-Pg[i][j]-Pr[i][j] for j in range(d)] for i in range(d)]
 out=[]
 for v in itertools.product((-1,1),repeat=3):
  C=[[P[i][j]+sum(z*W[i][j] for z,W in zip(v,(Pg,Pr,Pc))) for j in range(d)] for i in range(d)]
  assert all(sum(C[i][k]*C[j][k] for k in range(d))==int(i==j) for i in range(d) for j in range(d))
  probs=[x*x for r in C for x in r]
  assert sum(probs)==d
  assert sum(C[0][j]**2 for j in range(a,d))==(F(4*b,d*d) if v[2]==-1 else 0)
  assert sum(C[a][j]**2 for j in range(a))==(F(4*a,d*d) if v[2]==-1 else 0)
  out.append((v,probs,sum(C[i][i]**2 for i in range(d))/d))
 L=math.lcm(*(p.denominator for v,prob,ret in out for p in prob))
 scores=[]
 for v,prob,ret in out:
  n=[int(p*L) for p in prob if p]
  z=math.prod(pow(k,k) for k in n)
  scores.append((z,v,ret,-sum(float(p)*math.log2(float(p)) for p in prob if p)/d))
 scores.sort()
 return {'geometry_ports':a,'reference_ports':b,'switch_probability_geom':str(F(4*b,d*d)),'switch_probability_ref':str(F(4*a,d*d)),'entropy_ranking':[{'coin':v,'backscatter':str(ret),'mean_measured_entropy_bits':h} for z,v,ret,h in scores]}
res=[family(4,2),family(4,6),family(4,14),family(9,3)]
assert res[1]['entropy_ranking'][0]['coin']==(1,-1,-1)
print(json.dumps(res,indent=2))
