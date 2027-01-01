"""Exact allocation/flux vacuum: total four fermions, signed count + edge phase."""
import json,itertools as it, math
from pathlib import Path
import numpy as np
import sympy as s
from flux import matrix
HERE=Path(__file__).resolve().parent
z=s.Symbol('z')
scale=10**20
def sqrtbound(x):
    # exact rational interval for sqrt(x)
    x=s.Rational(x);k=math.isqrt(int(x.p)*scale**2//int(x.q))
    return s.Rational(k,scale),s.Rational(k+1,scale)
def char(N):
    D=s.eye(9)+3*s.sqrt(2)*s.Matrix(N)
    P=s.diag(*(s.sqrt(2)**(a+b)for a,b in it.product(range(3),repeat=2)))
    A=s.simplify(P.inv()*D.T*D*P)
    cp=A.charpoly(z)
    return s.Poly(cp.as_expr().subs(cp.gen,z),z)
def main():
    rows=[];cache={}
    for signs in it.product([1,-1],repeat=4):
        F=char(matrix(signs));key=tuple(F.all_coeffs())
        if key not in cache:
            assert all(x.is_Integer for x in key)
            rr=F.intervals(eps=s.Rational(1,10**24));iv=[]
            for (a,b),m in rr:
                assert a>0
                iv.extend([(sqrtbound(a)[0],sqrtbound(b)[1])]*m)
            iv=sorted(iv,reverse=True);assert len(iv)==9
            cache[key]=iv
        iv=cache[key]
        cum=[(s.Rational(0),s.Rational(0))]
        for a,b in iv:cum.append((cum[-1][0]+a,cum[-1][1]+b))
        rows.append(dict(signs=signs,poly=str(F.as_expr()),cum=cum))
    winners=[];F=[]
    for n in range(10):
        low=max(r['cum'][n][0]for r in rows);high=max(r['cum'][n][1]for r in rows)
        win=[r for r in rows if r['cum'][n][1]>=low]
        # Winners can be exactly equal due to identical polynomial.
        if n:assert len(set(r['poly']for r in win))==1
        margin=min((low-r['cum'][n][1]for r in rows if r not in win),default=s.Rational(0))
        winners.append(dict(filling=n,signs=[list(r['signs'])for r in win],maximum_interval=[str(low),str(high)],energy=-float((low+high)/2),strict_margin=float(margin)))
        F.append((low,high))
    assert winners[2]['signs']==[[1,1,-1,1],[1,-1,1,1]]
    # Edge m-particle top sums bound from trace, plus degree bound for m=1.
    E=[(s.Rational(0),s.Rational(0))]+[sqrtbound(4*m*(6-m))for m in range(1,7)]
    E[1]=E[5]=(s.Rational(4),s.Rational(4))
    J=4
    best=F[2][0]+J*E[2][0]
    controls=[]
    for n in (0,1,3,4):
        upper=F[n][1]+J*E[4-n][1];assert best>upper
        controls.append(dict(count_particles=n,edge_particles=4-n,upper=float(upper),strict_margin=float(best-upper)))
    Jlo=max((F[n][1]-F[2][0])/(E[2][0]-E[4-n][1])for n in (3,4))
    Jhi=(F[2][0]-F[1][1])/(E[3][1]-E[2][0])
    assert Jlo<4<Jhi
    # Test explicit full direct-sum 24-site model at selected fluxes.
    from spin_lift import A
    signs=winners[2]['signs'][0];N=matrix(signs)
    D=np.eye(9)+3*np.sqrt(2)*N
    H=np.block([[np.zeros((9,9)),D],[D.T,np.zeros((9,9))]])
    C=np.block([[H,np.zeros((18,6))],[np.zeros((6,18)),-J*A]])
    w=np.linalg.eigvalsh(C)
    assert abs(w[:4].sum()+float(best))<1e-12
    # Stronger: equal primitive coupling, total EIGHT particles. The
    # count6 and edge2 allocation wins without choosing a relative J.
    assert winners[6]['signs']==winners[2]['signs']
    best8=F[6][0]+E[2][0]
    ctl8=[]
    for n in (2,3,4,5,7,8):
        upper=F[n][1]+E[8-n][1];assert best8>upper
        ctl8.append(dict(count_particles=n,edge_particles=8-n,upper=float(upper),strict_margin=float(best8-upper)))
    C8=np.block([[H,np.zeros((18,6))],[np.zeros((6,18)),-A]])
    w8=np.linalg.eigvalsh(C8)
    assert abs(w8[:8].sum()+float(best8))<1e-12
    out=dict(equal_primitive_couplings=dict(total_particles=8,allocation=[6,2],joint_ground_energy=float(w8[:8].sum()),
                    exact_ground_positive_sum_interval=[str(best8),str(F[6][1]+E[2][1])],allocations=ctl8,
                    signed_flux_margin=winners[6]['strict_margin']),
             certificates=len(rows),distinct_polynomials=len(cache),
             flux_polynomials=[dict(signs=list(r['signs']),poly=r['poly'])for r in rows],all_fillings=winners,
             shared_particle_count=4,count_edge_ground_allocation=[2,2],edge_relative_strength=4,
             joint_ground_energy=float(w[:4].sum()),allocations=controls,J_certified_interval=[float(Jlo),float(Jhi)],
             same_flux_two_count_margin=winners[2]['strict_margin'],
             perturbation_robustness='any joint perturbation in four-particle sector with norm < half signed-flux margin preserves static Z2 minimizer; continuous edge phases stable only up to neighborhoods')
    (HERE/'joint_vacuum.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS rational signed-flux vacuum and joint unconstrained allocation',out['joint_ground_energy'],out['J_certified_interval'])
if __name__=='__main__':main()
