"""Exact entanglement and local eligibility of equal-weight relational graph walker."""
from fractions import Fraction as Q
import math,json
hist={63:1,36:50,18:252,8:972}
N=sum(s*m for s,m in hist.items());assert N==14175
prob={s:Q(s,N) for s in hist};purity=sum(m*prob[s]**2 for s,m in hist.items());assert purity==Q(1,945)
S=-sum(m*float(prob[s])*math.log(float(prob[s])) for s,m in hist.items())
# Rational coin 2J/10−I. Arrival port same as outgoing reversal, other ports scatter.
G=[[Q(1,5)-int(i==j) for j in range(10)] for i in range(10)]
assert all(sum(G[i][k]*G[j][k] for k in range(10))==int(i==j) for i in range(10) for j in range(10))
M=[[sum(G[i][j]**2 for j in g) for g in (range(4),range(4,10))] for i in (0,4)]
assert M==[[Q(19,25),Q(6,25)],[Q(4,25),Q(21,25)]]
p=[Q(2,5),Q(3,5)]
assert all(sum(p[i]*M[i][j] for i in range(2))==p[j] for j in range(2))
# Distinguish geometry eligibility from reference eligibility: a family of locally
# type-preserving real orthogonal reflections exists. Uniform vector fixes one axis;
# full S4xS6 covariance still allows independent signs on both standard components
# and uniform-orthogonal contrast. Thus 8 distinct real coins preserving overall uniform.
# Projectors onto geom contrast, reference contrast, two-group constant contrast.
e=[Q(1,10)]*10
P=[[Q(1,10) for j in range(10)] for i in range(10)]
Pg=[[int(i<4 and j<4)*(int(i==j)-Q(1,4)) for j in range(10)] for i in range(10)]
Pr=[[int(i>=4 and j>=4)*(int(i==j)-Q(1,6)) for j in range(10)] for i in range(10)]
Pc=[[int(i==j)-P[i][j]-Pg[i][j]-Pr[i][j] for j in range(10)] for i in range(10)]
import itertools
coins=[]
for signs in itertools.product((-1,1),repeat=3):
    C=[[P[i][j]+sum(s*W[i][j] for s,W in zip(signs,(Pg,Pr,Pc))) for j in range(10)] for i in range(10)]
    assert all(sum(C[i][k]*C[j][k] for k in range(10))==int(i==j) for i in range(10) for j in range(10))
    assert all(sum(x)==1 for x in C)
    coins.append(tuple(tuple(x) for x in C))
assert len(set(coins))==8
print(json.dumps({'schmidtRank':sum(hist.values()),'schmidtProbabilities':{str(s):str(p) for s,p in prob.items()},'purity':str(purity),'secondRenyiNats':math.log(945),'vonNeumannNats':S,'vonNeumannBits':S/math.log(2),'maxEntropyGivenRank':math.log(sum(hist.values())),'measuredEligibilityTransition':[[str(x) for x in r] for r in M],'stationaryMeasuredTypes':[str(x) for x in p],'realUniformPreservingTypeSymmetricCoins':len(coins)},indent=2))
