"""Thermodynamic native clock: microscopic detailed balance, exact counts, stress backreaction."""
import json, math
from fractions import Fraction as Q
from collections import defaultdict
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def micro_graph():
    # 16 hub sublevels, ten explicit routes, interlayer rates as rational k=1.
    cost=[6]*6+[8]*4
    deg=[2]*6+[1]*4
    labels=[('hub',)]*16
    route=[]
    for i,(c,d) in enumerate(zip(cost,deg)):
        layers=[]
        for j in range(1,c):
            ids=list(range(len(labels),len(labels)+d));labels += [(c,j)]*d;layers.append(ids)
        route.append(layers)
    assert len(labels)==104
    F=defaultdict(Q)
    completion=set()
    for c,d,layers in zip(cost,deg,route):
        for a,b in zip([list(range(16))]+layers,layers+[list(range(16))]):
            v=Q(1,16) if len(a)==16 or len(b)==16 else Q(1,d)
            for i in a:
                for j in b:
                    F[i,j]+=v
                    if j<16:completion.add((i,j))
    assert len(F)==len(set(F)) and not any((j,i) in F for i,j in F)
    n=len(labels)
    for i in range(n):
        assert sum(v for (a,b),v in F.items() if a==i)==1
        assert sum(v for (a,b),v in F.items() if b==i)==1
    # exact quotient (hub plus 5 short and 7 long residual layers)
    keys=sorted(set(labels),key=lambda x:(len(x),x))
    index={key:i for i,key in enumerate(keys)};assert len(keys)==13
    agg={}
    for i,label in enumerate(labels):
        dest=[sum(v for (a,b),v in F.items() if a==i and labels[b]==t) for t in keys]
        rev=[sum(v for (a,b),v in F.items() if b==i and labels[a]==t) for t in keys]
        if label in agg:assert agg[label]==(dest,rev)
        agg[label]=(dest,rev)
    fw=sp.Matrix([agg[key][0] for key in keys]);bw=sp.Matrix([agg[key][1] for key in keys])
    pi=sp.Matrix([[sp.Rational(labels.count(key),n) for key in keys]])
    for b in (sp.Rational(0),sp.Rational(1,4),sp.Rational(1,2),sp.Rational(3,4),sp.Rational(1)):
        G=fw+b*bw-(1+b)*sp.eye(13)
        assert pi*G==sp.zeros(1,13)
    return fw,bw,pi,F,dict(microstates=n,quotient_states=len(keys),forward_edges=len(F),forward_completion_edges=len(completion),exact_lumpability_checks=2*n*len(keys),route_counts={6:6,8:4},stationary_hub=str(pi[0,0]))

def moments(fw,bw,pi,b):
    n=fw.rows;one=sp.ones(n,1);G=fw+b*bw-(1+b)*sp.eye(n)
    cf=sp.zeros(n);cb=sp.zeros(n)
    cf[:,0]=fw[:,0];cb[0,:]=bw[0,:]
    D=[fw-b*bw,cf-b*cb]
    D2=[[fw+b*bw,cf+b*cb],[cf+b*cb,cf+b*cb]]
    j=[(pi*D[i]*one)[0] for i in range(2)]
    h=[]
    K=G+one*pi
    for d,jj in zip(D,j):
        v=K.inv()*(jj*one-d*one);assert G*v==jj*one-d*one and pi*v==sp.zeros(1,1);h.append(v)
    cov=sp.Matrix(2,2,lambda i,k:sp.factor((pi*D2[i][k]*one+pi*D[i]*h[k]+pi*D[k]*h[i])[0]))
    assert j==[1-b,sp.Rational(2,13)*(1-b)] and cov[0,0]==1+b
    assert cov==cov.T
    return j,cov

def thermodynamic():
    fw,bw,pi,F,info=micro_graph()
    rows=[]
    for b in [sp.Rational(0),sp.Rational(1,100),sp.Rational(1,4),sp.Rational(1,2),sp.Rational(3,4),sp.Rational(99,100),sp.Rational(1)]:
        j,S=moments(fw,bw,pi,b)
        assert S.det()>0
        if b==0:assert S==sp.Matrix([[1,sp.Rational(2,13)],[sp.Rational(2,13),sp.Rational(58,2197)]])
        A=-math.log(float(b)) if 0<b<1 else None
        turbo=A*(1+float(b))/(1-float(b)) if A is not None else None
        if turbo is not None:assert turbo>=2
        rows.append(dict(backward_ratio=str(b),current=[str(x) for x in j],covariance=[[str(S[i,k]) for k in range(2)] for i in range(2)],primitive_Fano=str(S[0,0]/j[0]) if b<1 else None,completion_Fano=str(S[1,1]/j[1]) if b<1 else None,TUR_product=turbo))
    # Fluctuation relation for signed primitive ticks holds exactly in closed form.
    theta,A=sp.symbols('theta A',real=True)
    lam=sp.exp(theta)-1+sp.exp(-A)*(sp.exp(-theta)-1)
    assert sp.simplify(lam-lam.subs(theta,-A-theta))==0
    return dict(graph=info,bias_cases=rows,fluctuation_symmetry='lambda(theta)=lambda(-A-theta)')

def backreaction():
    # FLRW mean-field thermal bath with positive pressure. Each net forward
    # transition consumes fixed epsilon from dust carrier fuel and deposits
    # it in radiation; rates obey b=exp(-epsilon/T).
    # Set radiation equation rho_r=T^4, 8piG=1 in illustrative units.
    out=[]
    for T0 in (.35,.7,1.2):
        for barrier in (.15,1.):
            L=.02;N=1.;m0=1.5;m_floor=.8;eps=.2;k0=2.
            def rates(rr):
                T=max(rr,1e-30)**.25;k=k0*math.exp(-barrier/T);b=math.exp(-eps/T)
                return T,k*(1-b),k*(1+b),eps/T
            def rhs(t,z):
                a,m,rr,record,var,entropy,heat=z
                n=N/a**3;rd=n*m;H=math.sqrt((L+rd+rr)/3)
                T,j,v,A=rates(rr);power=eps*j
                return [a*H,-power,n*power-4*H*rr,j,v,A*j,power]
            def exhausted(t,z):return z[1]-m_floor
            exhausted.terminal=True;exhausted.direction=-1
            def count_one(t,z):return z[3]-1.
            count_one.terminal=False;count_one.direction=1
            z0=[1,m0,T0**4,0,0,0,0]
            sol=solve_ivp(rhs,(0,15),z0,rtol=2e-11,atol=1e-12,events=(exhausted,count_one),dense_output=True)
            ts=np.linspace(0,sol.t[-1],200);Z=sol.sol(ts);res=[];unbalanced=[]
            for t,z in zip(ts,Z.T):
                a,m,rr,record,var,ent,heat=z;d=rhs(t,z);n=N/a**3;rd=n*m;H=d[0]/a
                rhod_dot=n*d[1]-3*H*rd
                total=rhod_dot+d[2]+3*H*(rd+4*rr/3)
                res.append(abs(total));unbalanced.append(abs(n*d[1]))
            a,m,rr,x,v,S,E=Z[:,-1]
            T_min=float(min(Z[2])**.25)
            assert abs(E-(m0-m))<1e-9 and abs(E-eps*x)<1e-9
            assert v*S>=2*x*x-1e-9 and v/x**2>=2*T_min/E-1e-9
            out.append(dict(T_initial=T0,activation_barrier=barrier,final_proper_time=float(ts[-1]),fuel_exhausted=bool(len(sol.t_events[0])),one_record_time=float(sol.t_events[1][0]) if len(sol.t_events[1]) else None,final_mass=float(m),final_radiation=float(rr),mean_record=float(x),record_variance=float(v),entropy=float(S),radiated_energy=float(E),energy_balance_residual=float(abs(m0-m-E)),Bianchi_residual=float(max(res)),uncancelled_stress_source=float(max(unbalanced)),TUR_product=float(S*v/x**2),bound_relative_variance=float(2*T_min/E),relative_variance=float(v/x**2)))
    return out

def redshift():
    # Tolman equilibrium outside a static gravitating body, local bath T=Tinf/N.
    Tinf=1.;epsilon=1.;barrier=5.;k0=1.
    def r(N):return N*k0*math.exp(-barrier*N/Tinf)*(1-math.exp(-epsilon*N/Tinf))
    def deriv(N):return 1/N-barrier/Tinf+(epsilon/Tinf)/math.expm1(epsilon*N/Tinf)
    peak=brentq(deriv,.01,1)
    a=.2;target=r(a);b=brentq(lambda N:r(N)-target,peak,1)
    assert abs(r(a)-r(b))<1e-12 and abs(a-b)>.1
    # N=sqrt(1-2M/r) in Schwarzschild outside horizon, M=1.
    return dict(maximum_lapse=peak,lapses=[a,b],Schwarzschild_radii=[2/(1-a*a),2/(1-b*b)],same_coordinate_count_rate=r(a),rate_residual=abs(r(a)-r(b)),proper_time_rate_ratio=b/a)


def finite_reservoir():
    from scipy.sparse import coo_matrix,diags
    from scipy.sparse.linalg import expm_multiply
    from math import comb
    fw,bw,pi,F,info=micro_graph()
    checks=[]
    for L in (2,4,6):
        K=2**L;N=104*K
        rows=[];cols=[];vals=[];n0=np.array([i.bit_count() for i in range(K)])
        # battery E_b=L-n and bath E_r=n; energies in units epsilon.
        for (i,j),v in F.items():
            for bit in range(L):
                for z in range(K):
                    if z>>bit&1:continue
                    zz=z|(1<<bit)
                    assert n0[zz]==n0[z]+1 and L-n0[zz]==L-n0[z]-1
                    a=i*K+z;b=j*K+zz
                    rows.extend([a,b]);cols.extend([b,a]);vals.extend([float(v)/L]*2)
        G=coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr()
        assert (G-G.T).nnz==0
        sums=np.asarray(G.sum(axis=1)).ravel()
        assert max(abs(sums-1))<1e-12
        G-=diags(sums)
        initial=np.zeros(N);initial[0]=1
        for t in (.2,1.,3.,10.,30.):
            a=expm_multiply(t*G,initial)
            marg=np.bincount(n0,weights=a.reshape(104,K).sum(0),minlength=L+1)
            pp=(1-math.exp(-2*t/L))/2
            model=np.array([comb(L,j)*pp**j*(1-pp)**(L-j) for j in range(L+1)])
            err=max(abs(marg-model));assert err<1e-12
            fisher=(4/L)*math.exp(-4*t/L)/(1-math.exp(-4*t/L))
            checks.append(dict(bath_bits=L,states=N,offdiagonal_edges=len(vals),proper_time=t,mean_count=float(marg@np.arange(L+1)),variance=float(marg@(np.arange(L+1)-L*pp)**2),Fisher_information=fisher,binomial_residual=float(err)))
    return checks

if __name__=='__main__':print(json.dumps(dict(thermodynamics=thermodynamic(),backreaction=backreaction(),redshift=redshift(),finite_reservoir=finite_reservoir()),indent=2,sort_keys=True))
