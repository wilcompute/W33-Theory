"""Coordinate-diagonal joint normalization of the actual cubic plane and apolar quartic.
This is a projective tensor balancing comparator, not a Ricci-flat/HYM metric.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,math
import numpy as np
from scipy.special import logsumexp
from quartic_orbit import normalized_up
DIR=Path(__file__).resolve().parent
D=6
B=np.vstack([np.eye(5),-np.ones((1,5))]) # x=B y, tracefree.
pairs=list(combinations(range(D),2))
mask=[(0,2),(1,4)]
def exact_witness():
    a=[F(0),F(11,20),F(11,20),F(11,20),F(21,20),F(13,10)]
    d=[(x+F(1,3))/3 for x in a]
    w={ij:(d[ij[0]]+d[ij[1]])/4-F(1,10)for ij in pairs}
    def verify(p):
        assert sum(p.values())==1 and [sum(x for ij,x in p.items()if i in ij)for i in range(6)]==d
        assert min(p.values())>=0
    verify(w);assert min(w.values())==F(1,720)
    # Rational prior's pure-cube Pluecker minors have exactly two absent edges.
    q=w.copy()
    for i,j,k,l in [(0,2,3,5),(1,4,2,5)]:
        r=q[tuple(sorted((i,j)))];q[tuple(sorted((i,j)))]-=r;q[tuple(sorted((i,k)))]+=r;q[tuple(sorted((j,l)))]+=r;q[tuple(sorted((k,l)))]-=r
    verify(q);assert [e for e,v in q.items()if not v]==mask
    # Pair polytope spans tracefree directions even after these two edges are deleted.
    # If v_i+v_j constant on K6 minus two disjoint edges, connectivity of shared
    # neighbors gives all v_i equal; assert every i,j has a shared third neighbor.
    assert all(any(tuple(sorted((i,k)))not in mask and tuple(sorted((j,k)))not in mask for k in range(6)if k not in (i,j))for i,j in pairs)
    return dict(mean_quartic_exponents=list(map(str,a)),cubic_plane_target=[str(3*x)for x in d],pure_cube_pair_probabilities={str(e):str(x)for e,x in w.items()},rational_lift_probabilities={str(e):str(x)for e,x in q.items()})
def norm_inputs(tr,P):
    fm=np.array(list(tr));fc=np.array(list(tr.values()),float)
    fmult=np.array([math.factorial(4)/math.prod(math.factorial(k)for k in m)for m in fm])
    af=fc*fc*fmult
    pm=sorted(set(P[0])|set(P[1]));pa=np.array([[p.get(m,0)for m in pm]for p in P],float)
    pn=np.array([math.prod(math.factorial(k)for k in m)/math.factorial(3)for m in pm])
    m1=[];coef=[]
    for i,j in combinations(range(len(pm)),2):
        det=pa[0,i]*pa[1,j]-pa[1,i]*pa[0,j]
        if abs(det)>1e-30:
            m1.append(np.array(pm[i])+np.array(pm[j]));coef.append(det*det*pn[i]*pn[j])
    return [(2*fm@B,np.log(af)),(-2*np.array(m1)@B,np.log(coef))]
def opt(tr,P):
    weights=norm_inputs(tr,P)
    def val(y):
        f=0.;g=np.zeros(5);H=np.zeros((5,5))
        for A,b in weights:
            z=A@y+b;k=logsumexp(z);p=np.exp(z-k);m=p@A
            f+=k;g+=m;H+=(A.T*p)@A-np.outer(m,m)
        return f,g,H
    y=np.zeros(5)
    for k in range(80):
        f,g,H=val(y)
        if np.max(np.abs(g))<2e-12:break
        d=np.linalg.solve(H,g);h=1.
        while val(y-h*d)[0]>f-1e-4*h*(g@d)+1e-14:
            h/=2;assert h>2**-40
        y-=h*d
    f,g,H=val(y);assert np.linalg.norm(g)<1e-9 and min(np.linalg.eigvalsh(H))>1e-4
    return B@y,float(np.max(np.abs(g))),float(min(np.linalg.eigvalsh(H)))
def read_input():
    rows=json.loads((DIR/'joint_input.json').read_text())
    return [(r['seed'],{tuple(m):F(v) if isinstance(v,str)else float(v)for m,v in r['F']},[{tuple(m):F(v)if isinstance(v,str)else float(v)for m,v in q}for q in r['p']])for r in rows]
def main():
    wit=exact_witness();rows=[];cv=[];seeds=json.loads((DIR/'covariant_seed_input.json').read_text())
    for seed,trace,P in read_input():
        Z=[tuple(3*int(i==j)for i in range(6))for j in range(6)]
        ds=[P[0].get(Z[i],0)*P[1].get(Z[j],0)-P[1].get(Z[i],0)*P[0].get(Z[j],0)for i,j in pairs]
        if isinstance(seed,str):assert [e for e,x in zip(pairs,ds)if not x]==mask
        else:assert min(abs(x)for x in ds)>1e-10
        trace={m:float(v)for m,v in trace.items()};P=[{m:float(v)for m,v in q.items()}for q in P]
        x,res,h=opt(trace,P);r=dict(seed=seed,pure_cube_nonzero_minors=sum(d!=0 for d in ds),balance_gradient=res,Hessian_minimum=h,scales=np.exp(x).tolist(),scale_spread=float(np.exp(max(x)-min(x))))
        # Covariance to an arbitrary diagonal prior frame; determinant-one.
        y=np.array([.1,-.3,.2,.5,-.4,-.1]);assert abs(sum(y))<1e-13
        t1={m:v*np.exp(np.dot(m,y))for m,v in trace.items()};P1=[{m:v*np.exp(-np.dot(m,y))for m,v in q.items()}for q in P]
        x1,_,_=opt(t1,P1);r['diagonal_covariance_error']=float(np.max(np.abs(x1+y-x)));assert r['diagonal_covariance_error']<1e-9
        # The chosen 2-plane is basis-independent: change the generators by GL2.
        V=set(P[0])|set(P[1]);Q=[{m:2*P[0].get(m,0)+P[1].get(m,0)for m in V},{m:3*P[0].get(m,0)+5*P[1].get(m,0)for m in V}]
        x2,_,_=opt(trace,Q);r['plane_basis_error']=float(np.max(np.abs(x2-x)));assert r['plane_basis_error']<1e-9
        if isinstance(seed,int):
            s=seeds[seed];assert all(abs(trace[tuple(m)]-float(v))<1e-13 for m,v in s['F'])
            monA=[tuple(m)for m in s['A']['2']['mons']];monB=[tuple(m)for m in s['A']['1']['mons']]
            R1=np.array(s['A']['2']['R']);R2=np.array(s['A']['1']['R'])
            gram=lambda mon,y:np.diag([math.prod(math.factorial(k)for k in m)/2*np.exp(-2*np.dot(m,y))for m in mon])
            old=normalized_up(monA,monB,trace,R1,R2,gram(monA,np.zeros(6)),gram(monB,np.zeros(6)))
            new=normalized_up(monA,monB,trace,R1,R2,gram(monA,x),gram(monB,x))
            r.update(flat_charm_ratio=float(old[1]),joint_balanced_charm_ratio=float(new[1]),zero_up_ratio=float(new[2]))
        rows.append(r)
    vals=[r['joint_balanced_charm_ratio']for r in rows if 'joint_balanced_charm_ratio'in r]
    print(json.dumps(dict(exact_coercivity_witness=wit,rows=rows,minimum_joint_charm_ratio=min(vals),maximum_joint_charm_ratio=max(vals),scope='Tracefree diagonal joint norm of quartic tensor and dual cubic-plane Pluecker tensor; no fitted coefficients; not full GIT metric nor physical CY/HYM.'),indent=2))
if __name__=='__main__':main()
