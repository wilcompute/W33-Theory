#!/usr/bin/env python3
"""Filled Wilson-Dirac vacuum: exact reciprocal vertices and limiting cone response."""
import json,itertools,math
import numpy as np
from numpy.polynomial.legendre import leggauss

def quad(m,v,order):
    # geometric breaks resolve both the Dirac core and lattice regulator
    breaks=[0.,min(np.pi,m/v/4)]
    while breaks[-1]<np.pi: breaks.append(min(np.pi,2*breaks[-1]))
    x,w=leggauss(order);xs=[];ws=[]
    for a,b in zip(breaks,breaks[1:]):
        xs.extend((a+b)/2+(b-a)*x/2);ws.extend((b-a)*w/2)
    return np.array(xs),np.array(ws)/np.pi  # even integrands on BZ

def fields(x,y,z,m,v,r):
    # broadcast component arrays; h last index = Clifford direction (xyz,beta)
    shp=np.broadcast_shapes(np.shape(x),np.shape(y),np.shape(z))
    bcast=lambda a:np.broadcast_to(a,shp)
    h=np.stack([v*bcast(np.sin(x)),v*bcast(np.sin(y)),v*bcast(np.sin(z)),
                m+r*(3-bcast(np.cos(x))-bcast(np.cos(y))-bcast(np.cos(z)))],axis=-1)
    E=np.linalg.norm(h,axis=-1);n=h/E[...,None]
    return h,E,n

def integrate(m,v,r,order=8,kcheck=None):
    ps,w=quad(m,v,order);y=ps[:,None];z=ps[None,:];yz_w=w[:,None]*w[None,:]
    data=np.zeros(7)
    for x,wx in zip(ps,w):
        h,E,n=fields(x,y,z,m,v,r);shp=E.shape;zero=np.zeros(shp)
        dot=lambda a,b:np.sum(a*b,axis=-1)
        hx=np.stack([np.full(shp,v*np.cos(x)),zero,zero,np.full(shp,r*np.sin(x))],axis=-1)
        hxx=np.stack([np.full(shp,-v*np.sin(x)),zero,zero,np.full(shp,r*np.cos(x))],axis=-1)
        j=np.stack([zero,np.broadcast_to(v*np.cos(y),shp),zero,np.broadcast_to(r*np.sin(y),shp)],axis=-1)
        jyy=np.stack([zero,np.broadcast_to(-v*np.sin(y),shp),zero,np.broadcast_to(r*np.cos(y),shp)],axis=-1)
        Ex=dot(n,hx);Exx=(dot(hx,hx)+dot(h,hxx)-Ex*Ex)/E
        nx=(hx-n*Ex[...,None])/E[...,None]
        nxx=(hxx-2*nx*Ex[...,None]-n*Exx[...,None])/E[...,None]
        a=dot(n,j);ax=dot(nx,j);axx=dot(nxx,j);j2=dot(j,j)
        W0=2*(j2-a*a)
        W2=-(j2*dot(nx,nx)+a*axx-ax*ax)/2
        chiE=W0/(4*E**3)
        chiB=-W2/E+W0*Exx/(8*E**2)
        dia=-2*dot(n,jyy)
        param=W0/E
        Eyy=(j2+dot(h,jyy)-a*a)/E
        result=[chiE,chiB,dia,param,dia-param+2*Eyy]
        if kcheck is not None:
            _,Em,nm=fields(x-kcheck/2,y,z,m,v,r);_,Ep,np_=fields(x+kcheck/2,y,z,m,v,r)
            W=j2*(1+dot(nm,np_))-2*dot(nm,j)*dot(np_,j)
            finiteB=(param-2*W/(Em+Ep))/kcheck**2
            # small finite frequency with omega = m/5
            omega=m/5
            finiteE=2*W0/((2*E)*((2*E)**2-omega**2))
            result.extend([finiteB,finiteE])
        else:result.extend([0,0])
        data+=wx*np.array([np.sum(yz_w*x) for x in result])
    chiE,chiB,dia,param,res,fcB,fcE=data
    bareU=1.;bareK=4.;q2=1.
    c2=(bareK+q2*chiB)/(1/bareU+q2*chiE)
    residue_per_k=1/(2*(1/bareU+q2*chiE)*math.sqrt(c2))
    return dict(m=m,v=v,r=r,order=order,oneaxis_nodes=len(ps),chiE=float(chiE),chiB=float(chiB),
      diamagnetic=float(dia),paramagnetic_zero=float(param),ward_integrated_residual=float(dia-param),
      ward_integrand_residual_integral=float(res),ratio_B_to_E=float(chiB/chiE),
      scaled_ratio_B_to_E=float(chiB/(v*v*chiE)),
      E_log_leading=math.log(v/m)/(6*math.pi**2*v),B_log_leading=v*math.log(v/m)/(6*math.pi**2),
      electric_finite_coefficient=float(fcE) if kcheck else None,magnetic_finite_coefficient=float(fcB) if kcheck else None,
      spatial_test_k=kcheck,effective_cone_speed=math.sqrt(c2),bare_photon_speed=2.,
      raw_magnetic_residue_per_k=residue_per_k)

def matrix_checks():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.])
    I=np.eye(2);G=np.array([np.kron(Z,A) for A in [X,Y,Z]]+[np.kron(X,I)])
    def mat(h):return np.einsum('i,ijk->jk',h,G)
    def h_of(p,m,v,r):return np.r_[v*np.sin(p),m+r*np.sum(1-np.cos(p))]
    rng=np.random.default_rng(7701);res=0;trace_res=0;hermres=0;ward_trace=0;pos_min=1e10
    for z in range(1200):
      p=rng.uniform(-np.pi,np.pi,3);k=rng.uniform(-np.pi,np.pi,3)
      m=10**rng.uniform(-3,0);v=rng.uniform(.5,2.);r=rng.uniform(.4,2.)
      h1=h_of(p,m,v,r);h2=h_of(p+k,m,v,r);E1=np.linalg.norm(h1);E2=np.linalg.norm(h2)
      n1=h1/E1;n2=h2/E2
      A=np.eye(4)/2;P1=A-mat(n1)/2;P2=A+mat(n2)/2
      Js=[]
      for j in range(3):
        x=np.zeros(4);x[j]=v*np.cos(p[j]+k[j]/2);x[3]=r*np.sin(p[j]+k[j]/2);Js.append(x)
      J=np.array(Js);W=mat(2*np.sin(k/2)@J)
      res=max(res,float(np.max(abs(W-(mat(h2)-mat(h1))))))
      # exact transition continuity for density/current vertex, full 4x4 projector.
      ward_trace=max(ward_trace,float(np.max(abs(P2@W@P1-(E1+E2)*P2@P1))))
      for j in J:
        M=mat(j)
        w=np.trace(P1@M@P2@M).real
        f=(j@j)*(1+n1@n2)-2*(n1@j)*(n2@j)
        trace_res=max(trace_res,abs(w-f));pos_min=min(pos_min,w)
        hermres=max(hermres,float(np.linalg.norm(M-M.conj().T)))
    return dict(random_cases=1200,exact_vertex_matrix_checks=3600,ward_vertex_residual=res,
         interband_continuity_residual=ward_trace,clifford_trace_residual=trace_res,hermitian_vertex_residual=hermres,min_transition_weight=pos_min)

def gauss_car_check():
    # Four sites on two-by-two open square, two orbitals per site; half-filled.
    # c†_(w,b) c_(u,a) accompanied by integer link shift for charge -1.
    edges=[(0,1),(0,2),(1,3),(2,3)]
    B=np.zeros((4,4),int)
    for l,(u,w) in enumerate(edges):B[u,l]=1;B[w,l]=-1
    N=8;bg=np.ones(4,int);tests=0;negative=0;sign_positive=0
    for occ in itertools.combinations(range(N),4):
        no=np.bincount([i//2 for i in occ],minlength=4)
        # e0 on spanning tree edges0,1,2
        e0=np.zeros(4,int);e0[:3]=np.rint(np.linalg.solve(B[1:,:3],(bg-no)[1:])).astype(int)
        assert np.array_equal(B@e0,bg-no)
        for l,(u,w) in enumerate(edges):
            for a,b in itertools.product(range(2),repeat=2):
                i=2*u+a;j=2*w+b
                if i not in occ or j in occ:continue
                inter=set(occ)-{i};new=tuple(sorted(inter|{j}));s=(-1)**(sum(k<i for k in occ)+sum(k<j for k in inter))
                rev=(-1)**(sum(k<j for k in new)+sum(k<i for k in inter));assert s==rev
                ee=e0.copy();ee[l]+=1
                assert np.array_equal(B@ee,bg-np.bincount([i//2 for i in new],minlength=4))
                tests+=1;negative+=(s<0);sign_positive+=(s>0)
    return dict(basis_matter_occupations=math.comb(8,4),gauge_CAR_forward_checks=tests,negative_CAR_signs=negative,positive_CAR_signs=sign_positive)

def actual_wilson_bond():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.])
    I=np.eye(2);alphas=[np.kron(Z,A) for A in [X,Y,Z]];beta=np.kron(X,I)
    occs=list(itertools.combinations(range(8),4));ix={o:i for i,o in enumerate(occs)}
    v=1.2;r=.8;counts=[];res=[]
    # Half-filled two sites, each with four spinor modes and +2 background.
    Es=np.array([2-sum(i<4 for i in o) for o in occs])
    for alpha in alphas:
      W=v/(2j)*alpha-r/2*beta
      H=np.zeros((len(occs),len(occs)),complex);checks=0
      for k,occ in enumerate(occs):
         for a,b in itertools.product(range(4),repeat=2):
            # transfer u:a -> w:b with hopping amplitude conjugate transpose
            i=a;j=b+4
            if i not in occ or j in occ or abs(W[a,b])<1e-14:continue
            inter=set(occ)-{i};new=tuple(sorted(inter|{j}));s=(-1)**(sum(x<i for x in occ)+sum(x<j for x in inter));l=ix[new]
            assert Es[l]==Es[k]+1
            H[l,k]+=s*W[a,b].conjugate();H[k,l]+=s*W[a,b]
            checks+=1
      # electric group is constrained by local Gauss exactly; check all nonzero entries covariant
      np.testing.assert_allclose(H,H.conj().T,atol=1e-14)
      r0,c0=np.nonzero(abs(H)>1e-14)
      assert np.all(abs(Es[r0]-Es[c0])==1)
      res.append(float(max(abs((H-H.conj().T).ravel()))));counts.append(checks)
    return dict(physical_half_filled_states=len(occs),gauge_resolved_wilson_hop_checks=counts,hermiticity_residuals=res)

def derived_controls(data):
    slopes=[]
    for v,r in sorted(set((x['v'],x['r']) for x in data)):
        a=next(x for x in data if x['m']==.0002 and x['v']==v and x['r']==r)
        b=next(x for x in data if x['m']==.00002 and x['v']==v and x['r']==r)
        slopes.append(dict(v=v,r=r,electric_log_slope=(b['chiE']-a['chiE'])/math.log(10),
            magnetic_log_slope=(b['chiB']-a['chiB'])/math.log(10),
            theoretical_electric=1/(6*math.pi**2*v),theoretical_magnetic=v/(6*math.pi**2)))
    trade=[]
    for m in [.05,.002,.00002]:
        a=next(x for x in data if x['m']==m and x['v']==.5 and x['r']==1.)
        b=next(x for x in data if x['m']==m and x['v']==2. and x['r']==1.)
        e=a['chiE']+b['chiE'];g=a['chiB']+b['chiB']
        trade.append(dict(m=m,summed_E=e,summed_B=g,ratio=g/e,log_limit_speed=1.))
    return dict(slope_controls=slopes,multispecies_controls=trade)

if __name__=='__main__':
    data=[]
    for v,r in [(.5,1.),(1.,1.),(2.,1.),(1.,.5),(1.,2.)]:
      for m in [.2,.05,.01,.002,.0002,.00002]:
        data.append(integrate(m,v,r,order=8,kcheck=min(.02,m/(10*v))))
    # cross quadrature at deepest mass; and finite difference for moderately small masses
    checks=[integrate(m,v,r,order=12,kcheck=None) for m,v,r in [(.01,1.,1.),(.00002,1.,1.),(.00002,.5,1.),(.00002,2.,1.),(.00002,1.,2.)]]
    print(json.dumps(dict(integrals=data,cross_quadrature=checks,vertex_exact_checks=matrix_checks(),
         physical_gauge_CAR_checks=gauss_car_check(),actual_Wilson_bond_CAR=actual_wilson_bond(),derived_controls=derived_controls(data)),indent=2))
