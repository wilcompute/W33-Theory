"""Exact active up-type catalecticant of the seven-term family, with full
metric-equivalence inequalities. No inferred measured masses."""
from q_limit import FIX,member
from full_balance import up
import upstream_size as Z
import numpy as np
import sympy as S
import json
def main():
 a,b,c,d,e,f,g,q=S.symbols('a b c d e f g q',real=True,nonzero=True)
 M={z:x for z,x in zip([(0,)+v for v in FIX],[a,b,q*c,d,e,q*f,g])}
 R=Z.MC[2,0];C=Z.MC[2,2]
 Y=S.Matrix([[M.get(Z.add(m,n),0)for n in C]for m in R])
 rows=[i for i in range(len(R))if any(Y[i,j]!=0 for j in range(len(C)))]
 cols=[j for j in range(len(C))if any(Y[i,j]!=0 for i in range(len(R)))]
 A=Y.extract(rows,cols);assert A==S.Matrix([[e,q*f],[a,0],[0,q*c]])
 B=S.diag(*[1/S.sqrt(S.Rational(str(Z.nr(m)**2)).limit_denominator())for m in [R[i]for i in rows]])*A*S.diag(*[1/S.sqrt(S.Rational(str(Z.nr(m)**2)).limit_denominator())for m in [C[i]for i in cols]])
 W=a*a*(f*f+c*c)+e*e*c*c
 assert S.expand((B.T*B).det()-8*q*q*W)==0
 assert S.expand(S.trace(B.T*B)-2*(e*e+a*a)-4*q*q*(f*f+c*c))==0
 T=[]
 for seed in (300,301,302):
    cf=np.random.default_rng(seed).normal(size=7);aa,bb,cc,dd,ee,ff,gg=cf
    E=aa*aa*(ff*ff+cc*cc)+ee*ee*cc*cc
    limit=np.sqrt(E)/(np.sqrt(2)*(ff*ff+cc*cc))
    for p in (1,30):
      for Q in (1,100,1e4,1e6):
        s,z=member(seed,p,Q);x=up(z,s.F,np.eye(6))
        t=2*(ee*ee+aa*aa)+4*Q*Q*(ff*ff+cc*cc)
        lmax=(t+np.sqrt(t*t-32*Q*Q*E))/2
        v=np.sqrt(8*Q*Q*E)/lmax
        assert abs(x[1]-v)<2e-10
        T.append(dict(seed=seed,p=p,q=Q,quotient_ratio=float(x[1]),formula_ratio=float(v),asymptotic_q_times_ratio=float(limit)))
 print(json.dumps(dict(active_matrix=str(A),weighted_matrix=str(B),determinant=str(S.factor((B.T*B).det())),trace=str(S.trace(B.T*B)),limit_formula='sqrt(a^2(f^2+c^2)+e^2 c^2)/(sqrt(2)(f^2+c^2))',rank_maximum=2,rank_two_when='q nonzero and a*c nonzero',checks=T),indent=2))
if __name__=='__main__':main()
