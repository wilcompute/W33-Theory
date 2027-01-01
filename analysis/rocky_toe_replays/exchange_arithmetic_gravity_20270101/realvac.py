"""Positive Lorentz arithmetic record process: exact shell gap and finite numerical controls.

Analytic Haar measure on compact arithmetic quotient, NOT sampling Haar by
finite boosts. Numerical controls of individual conditional Gaussian variances.
"""
import itertools, json, math
import numpy as np
from pathlib import Path

def integer_checks():
    # Odd t requires a sum of three square residues equal 7 mod 8, impossible.
    # Even t and sum of three squares divisible by 4 forces all x even.
    sq8={i*i%8 for i in range(8)}
    sq4={i*i%4 for i in range(4)}
    odd_residues={sum(z)%8 for z in itertools.product(sq8,repeat=3)}
    assert 7 not in odd_residues
    even_descent=[xs for xs in itertools.product(range(4),repeat=3) if sum(x*x for x in xs)%4==0]
    assert len(even_descent)==8 and all(all(x%2==0 for x in xs) for xs in even_descent)
    qmin,qdual=10**9,10**9;n=0
    pair_counts={}
    for x,y,z,t in itertools.product(range(-10,11),repeat=4):
        if x==y==z==t==0:continue
        s=x*x+y*y+z*z
        q=s-7*t*t;qd=7*s-t*t  # 7 times dual Lorentz norm
        assert q!=0 and qd!=0
        qmin=min(qmin,abs(q));qdual=min(qdual,abs(qd));n+=1
        if -8<=qd<=8:pair_counts[qd]=pair_counts.get(qd,0)+1
    assert qmin==qdual==1
    # Pell boosts preserve Q integer exactly; each nonzero vector has infinite orbit under at least one axis.
    Q=np.diag([1,1,1,-7]).astype(object)
    boosts=[]
    for ax in range(3):
        B=np.eye(4,dtype=object)
        B[ax,ax]=B[3,3]=8;B[ax,3]=21;B[3,ax]=3
        assert np.array_equal(B.T@Q@B,Q)
        assert B[ax,ax]*B[3,3]-B[ax,3]*B[3,ax]==1
        boosts.append(B)
    # Exact finite orbit witnesses, return times up to 8 for all small vectors.
    orbitchecks=0
    for v in itertools.product(range(-2,3),repeat=4):
        if not any(v):continue
        v=np.array(v,dtype=object)
        ax=next(i for i in range(3) if v[i]!=0 or v[3]!=0)
        w=v.copy()
        for j in range(8):
            w=boosts[ax]@w
            assert not np.array_equal(v,w)
            assert w@Q@w==v@Q@v
            orbitchecks+=1
    return dict(enumerated_nonzero_vectors=n,min_abs_primal_q=qmin,min_abs_dual_numerator=qdual,
                odd_triple_square_residues=sorted(odd_residues),even_descent_count=len(even_descent),
                low_dual_numerator_counts=sorted(pair_counts.items()),exact_Pell_boosts=len(boosts),
                finite_orbit_checks=orbitchecks)

def boost(eta,direction):
    n=np.asarray(direction,dtype=float);n=n/np.linalg.norm(n)
    B=np.eye(4)
    B[:3,:3]+=(np.cosh(eta)-1)*np.outer(n,n)
    B[3,3]=np.cosh(eta);B[:3,3]=B[3,:3]=np.sinh(eta)*n
    return B

def geometry_checks():
    Q=np.diag([1.,1.,1.,-1.]); A=np.diag([1.,1.,1.,np.sqrt(7)])
    rng=np.random.default_rng(7107)
    n=np.array(list(itertools.product(range(-4,5),repeat=4)),dtype=np.int64)
    n=n[np.any(n!=0,axis=1)]
    expected=n[:,:3].astype(float)**2
    expected=expected.sum(axis=1)-7*n[:,3].astype(float)**2
    expected_dual=expected*0 # compute separately
    expected_dual=(7*np.sum(n[:,:3]**2,axis=1)-n[:,3]**2)/7
    rows=[]
    for r in [0.,.15,.3,.5,.8,1.,1.2,1.4]:
        g=boost(r,rng.normal(size=3))
        err=float(np.max(np.abs(g.T@Q@g-Q)))
        p=n@(g@A).T; dual=n@np.linalg.inv(g@A) # row n * B^-1
        errp=float(np.max(abs(np.einsum('bi,ij,bj->b',p,Q,p)-expected)))
        errd=float(np.max(abs(np.einsum('bi,ij,bj->b',dual,Q,dual)-expected_dual)))
        assert max(err,errp,errd)<1e-9
        assert abs(np.linalg.det(g@A)-np.sqrt(7))<1e-10
        assert np.min(np.linalg.norm(p,axis=1))>=1-1e-11
        assert np.min(np.linalg.norm(dual,axis=1))>=1/np.sqrt(7)-1e-11
        rows.append(dict(rapidity=r,lorentz_residual=err,primal_q_residual=errp,dual_q_residual=errd,
                         sampled_primal_min_norm=float(np.min(np.linalg.norm(p,axis=1))),
                         sampled_dual_min_norm=float(np.min(np.linalg.norm(dual,axis=1)))))
    return rows

def shell_upper(R,rho,delta):
    # All dual points separated by delta. Shell j <= |k|/delta < j+1 count <=(2j+3)^4 <=625 j^4.
    # Sum j^4 x^j = x(1+11x+11x²+x³)/(1−x)^5.
    a=delta**2*R**2; x=math.exp(-a)
    logB=2*math.log(rho)+math.log(625)-a+math.log1p(11*x+11*x*x+x**3)-5*math.log1p(-x)
    logP=math.log(rho)-math.log(16*math.pi**2)-4*math.log(R)
    return logB,logB-logP

def tail_upper(b,N):
    # Union bound and geometric tail for four integer coordinates.
    tail1=2*math.exp(-b*(N+1)**2)/(-math.expm1(-b*(2*N+3)))
    theta=1+math.sqrt(math.pi/b)
    return 4*tail1*theta**3

def gaussian_checks():
    rho=1/math.sqrt(7); delta=2*math.pi/math.sqrt(7);A=np.diag([1.,1.,1.,math.sqrt(7)])
    N=9;side=2*N+1
    inds=np.array(list(itertools.product(range(-N,N+1),repeat=4)),dtype=np.int64)
    ix=tuple((inds%side).T)
    nonzero=np.any(inds!=0,axis=1)
    rows=[]
    # Deterministic shift quadrature exactly integrates the squared Fourier polynomial
    # since degree 2N < 2N+1 in each coordinate.
    for eta,direction in [(0,[1,0,0]),(.4,[1,2,-1]),(.8,[1,1,1]),(1.2,[2,-1,3]),(1.4,[1,-2,-3])]:
        g=boost(eta,direction)
        k=2*math.pi*inds@np.linalg.inv(g@A)
        k2=np.sum(k*k,axis=1)
        for R in (.75,1.,1.5,2.,3.):
            a=rho*np.exp(-.5*R*R*k2)
            a[~nonzero]=0.
            expected=float(a@a)
            grid=np.zeros((side,)*4,dtype=complex);grid[ix]=a
            vals=np.fft.ifftn(grid)*side**4
            quad=float(np.mean(abs(vals)**2))
            err=abs(quad-expected)
            assert err <= 1e-12*max(expected,1e-30)
            # b lower bound from product singular values e^-eta and 1/sqrt(7).
            b=R*R*delta*delta*math.exp(-2*abs(eta))
            tail=rho*rho*tail_upper(b,N)
            logB,logratio=shell_upper(R,rho,delta)
            B=math.exp(logB)
            assert expected<=B*(1+1e-12)
            pois=rho/(16*math.pi**2*R**4)
            rows.append(dict(rapidity=eta,R=R,poisson_variance=pois,truncated_variance=expected,
                             truncation_upper_error=tail,fft_shift_quadrature_residual=err,
                             uniform_upper=B,log_upper_over_poisson=logratio))
    # reference identity exact factorized theta with explicit tail control
    bounds=[]
    for R in (1.,1.5,2.,3.,5.,10.):
        B,ratio=shell_upper(R,rho,delta)
        bounds.append(dict(R=R,log_uniform_bound=B,log_uniform_ratio_to_poisson=ratio,
                           uniform_upper_over_poisson=math.exp(ratio)))
    return dict(intensity=rho,dual_minkowski_gap=delta*delta,dual_euclidean_min_spacing=delta,
                quadrature_shape=[side]*4,rows=rows,uniform_bounds=bounds)

def stress_controls():
    # Construct a formal conserved improvement tensor for each Fourier mode:
    # T_{mu nu}=(k_mu k_nu−eta_{mu nu} k²) phi(k).
    # Check Ward and trace for spacelike, timelike lattice modes under boost.
    eta=np.diag([1.,1.,1.,-1.]);A=np.diag([1.,1.,1.,math.sqrt(7)])
    rng=np.random.default_rng(77);errors=[];rhos=[];pressures=[]
    for _ in range(64):
        m=rng.integers(-4,5,4)
        if not np.any(m):m[0]=1
        g=boost(rng.uniform(-1.4,1.4),rng.normal(size=3))
        k=2*math.pi*np.linalg.inv(g@A).T@m
        q=float(k@eta@k);T=np.outer(k,k)-eta*q
        err=np.linalg.norm((eta@k)@T)
        assert err < 1e-9
        assert abs(np.trace(eta@T)+3*q)<1e-9
        errors.append(float(err));rhos.append(float(T[3,3]));pressures.append(float(np.trace(T[:3,:3])/3))
    # This particular tensor has energy component |k_sp|² >=0 for coefficient +1,
    # but signed Fourier phases yield signed fluctuation, not positive local energy.
    assert min(rhos)>-1e-10
    return dict(Ward_checks=64,max_Ward_residual=max(errors),nonzero_spectral_shells=True,
                pressure_density_comparator_range=[min(pressures),max(pressures)],
                no_physical_stress_normalization_claimed=True)

def main():
    return dict(integer=integer_checks(),boosts=geometry_checks(),gaussian=gaussian_checks(),stress=stress_controls(),
                Haar_sampling_performed=False,exact_process_support="arithmetic Lorentz affine lattice",
                theorem_scope="stationary Lorentz invariant law, translation nonergodic; supplied anisotropic integral quadratic form")
if __name__=="__main__":
    data=main()
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
