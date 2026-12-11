"""D4/16-cell free Wilson topology, independent external control.

Coordinate convention: lattice D4={x in Z^4: sum x even}, nearest
neighbors +/-e_i +/-e_j. Reciprocal torus identifies k+(pi,pi,pi,pi).
d_i=sin(k_i)*sum_{j!=i}cos(k_j)/3,
W=(1/3)*sum_{i<j}(1-cos(k_i)*cos(k_j)).
For r>0, normalized Clifford vector (d_1,...,d_4,rW-mu)
has degree by signed preimages with rW<mu, Gamma inversion +1.

The 72 pole counts/chiralities and Wilson levels are published:
D. Nogradi, arXiv:2611.40592v1, 30 Nov 2026, section 2.
Our coordinate-normalized W levels differ by a factor two from its
listed r=1 mass units. This is an independent reproduction, not a
claim to have discovered the 72 pole census. Cumulative free degree
and comparison to the repo's split FCC regulator are the deductions.

Active set size n: n=1 impossible (three inactive signs cannot sum to
zero). For n>=2 active cosines equal -sum(inactive signs)/(n-1).
Active derivative matrix has zero diagonal and off-diagonal 1 before
multiplication by negative sine factors, hence determinant negative.
Inactive diagonal signs are cos(k_i)*sum_{j!=i}cos(k_j).
All admissible roots are isolated and simple.

Low-momentum expansion with S_j=sum_i k_i**(2*j):
sum d_i^2 = S1-S1^2/3+S1^3/36+S1*S2/12-S3/15+O(k^8)
W=S1/2-S1^2/24+O(k^6).
At mu=0, r^2=4/3 cancels the isotropic fourth-order term in E^2.
The sixth-order remainder is -S1^3/36+S1*S2/12-S3/15.
This differs along axis vs face diagonal. Euclidean free operator only;
reflection positivity, real-time continuation, gauge index and chiral
measure are distinct obligations.
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
import json

def verify():
    h=Counter()
    for n in range(5):
        for a in combinations(range(4),n):
            b=[i for i in range(4) if i not in a]
            for fixed in product((-1,1),repeat=len(b)):
                c=[None]*4
                for i,v in zip(b,fixed):c[i]=F(v)
                if n==1:
                    assert sum(fixed)!=0
                    continue
                if n>=2:
                    v=-F(sum(fixed),n-1)
                    if abs(v)>=1:continue
                    for i in a:c[i]=v
                w=(6-sum(c[i]*c[j] for i,j in combinations(range(4),2)))/3
                det=-1 if n else 1
                for i in b:det*=c[i]*sum(c[j] for j in range(4) if i!=j)
                assert det!=0
                h[w,1 if det>0 else -1]+=2**n
    assert all(v%2==0 for v in h.values())
    h={k:v//2 for k,v in h.items()}
    assert h=={(F(0),1):1,(F(2),-1):12,(F(9,4),1):32,
               (F(7,3),-1):24,(F(8,3),1):3}
    total=0;rows=[]
    for (w,s),v in sorted(h.items()):
        total+=s*v
        rows.append({"W":str(w),"count":v,"sign":s,"degree_above":total})
    assert [x["degree_above"] for x in rows]==[1,-11,21,-3,0]
    def sixth(weights):
        s1=sum(weights);s2=sum(v*v for v in weights);s3=sum(v**3 for v in weights)
        return -s1**3/36+s1*s2/12-s3/15
    a=sixth([F(1),F(0),F(0),F(0)])
    b=sixth([F(1,2),F(1,2),F(0),F(0)])
    c=sixth([F(1,4)]*4)
    assert a==c==F(-1,90) and b==F(-1,360)
    return {"status":"free_symbol_external_census_reproduced","source":"https://arxiv.org/abs/2611.40592","total":sum(h.values()),"rows":rows,
            "dispersion_tuning_r_squared":"4/3","sixth_axis":str(a),"sixth_face_diagonal":str(b),"sixth_body_diagonal":str(c)}

if __name__=="__main__":print(json.dumps(verify(),indent=2))
