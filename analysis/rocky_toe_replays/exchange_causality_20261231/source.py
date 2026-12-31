"""Exact compensating recoil coordinate for sine momentum; compact rank and locality controls."""
import json
import numpy as np
from scipy.linalg import expm
from scipy.special import jv
from scipy.integrate import solve_ivp
from math import factorial
rng=np.random.default_rng(1316002)

def Dmat(L,a):
    D=np.zeros((L,L))
    for j in range(L):D[j,(j+1)%L]+=1/(2*a);D[j,(j-1)%L]-=1/(2*a)
    return D

# Exact classical reciprocal dynamics, scalar plus one noncompact geometry coordinate.
runs=[]
for L in (4,8,12):
    for a in (.7,1.3):
        for inertia in (1.,10.):
            D=Dmat(L,a); m=.7; g=.6
            K=np.eye(L)*(m*m+2/a**2)
            for j in range(L):
                K[j,(j+1)%L]-=1/a**2;K[j,(j-1)%L]-=1/a**2
            def moment(y):
                q,p,x,pi=y[:L],y[L:2*L],y[-2],y[-1]
                u=expm(x*D)@q
                return -p@D@q,pi, .5*p@p+.5*q@K@q+g*np.sum(u**4)/4+pi*pi/(2*inertia)
            def rhs(t,y):
                q,p,x,pi=y[:L],y[L:2*L],y[-2],y[-1]
                R=expm(x*D);u=R@q; v=g*u**3
                return np.r_[p,-K@q-R.T@v,pi/inertia,-v@(D@u)]
            y0=np.r_[rng.normal(size=2*L)*.5,.2,.1]
            sol=solve_ivp(rhs,[0,6],y0,t_eval=np.linspace(0,6,61),method="DOP853",rtol=1e-11,atol=1e-13)
            assert sol.success
            b=np.array([moment(y) for y in sol.y.T]); c=b[:,0]+b[:,1]
            ce=np.max(np.abs(c-c[0]));ee=np.max(np.abs(b[:,2]-b[0,2])); exch=np.ptp(b[:,0])
            assert ce<1e-8 and ee<1e-8 and exch>1e-3
            runs.append(dict(L=L,a=a,inertia=inertia,conserved_charge_error=float(ce),energy_error=float(ee),matter_momentum_excursion=float(exch),geometry_momentum_excursion=float(np.ptp(b[:,1])),max_abs_X=float(np.max(np.abs(sol.y[-2])))))

# Distributed geometry: one recoil coordinate per site, local geometry spring.
# Matter dressing at site j uses only its own X_j but a quasi-local convolution.
distrib=[]; cutoffs=[]
for L in (5,8,12):
    a=.9;D=Dmat(L,a);m=.7;g=.5;I=3.;gamma=.8
    K=np.eye(L)*(m*m+2/a**2); G=np.eye(L)*(2*gamma)
    for j in range(L):
        K[j,(j+1)%L]-=1/a**2; K[j,(j-1)%L]-=1/a**2
        G[j,(j+1)%L]-=gamma;G[j,(j-1)%L]-=gamma
    def matrix(X):
        return np.array([expm(x*D)[j] for j,x in enumerate(X)])
    def hdata(y):
        q,p,X,Pi=y.reshape(4,L);R=matrix(X);u=R@q
        return -p@D@q, Pi.sum(), .5*p@p+.5*q@K@q+g*np.sum(u**4)/4+Pi@Pi/(2*I)+.5*X@G@X
    def dy(t,y):
        q,p,X,Pi=y.reshape(4,L);R=matrix(X);u=R@q;v=g*u**3
        return np.r_[p,-K@q-R.T@v,Pi/I,-G@X-v*(R@D@q)]
    init=rng.normal(size=(4,L))*.3;init[0]*=2
    sol=solve_ivp(dy,[0,4],init.ravel(),t_eval=np.linspace(0,4,41),method="DOP853",rtol=2e-11,atol=1e-13)
    assert sol.success
    b=np.array([hdata(y) for y in sol.y.T]); C=b[:,0]+b[:,1]
    ce=np.max(abs(C-C[0]));ee=np.max(abs(b[:,2]-b[0,2]))
    assert ce<1e-8 and ee<1e-8
    distrib.append(dict(L=L,charge_error=float(ce),energy_error=float(ee),exchanged_momentum=float(np.ptp(b[:,0])),geometry_exchange=float(np.ptp(b[:,1])),relative_geometry_motion=float(np.max(np.ptp(sol.y[2*L:3*L],axis=1)))))
    q,p,X,Pi=init; 
    # Exact Ward residual of finite-range truncated dressing S_R(X_j).
    for n in (0,1,2,4,8):
        Arows=[];drows=[];lastrows=[]
        for j,x in enumerate(X):
            row=np.eye(L)[j];sm=row.copy();ds=row*0
            for r in range(1,n+1):
                ds+=row@D
                row=row@(x*D)/r
                sm+=row
            Arows.append(sm);drows.append(ds);lastrows.append(row)
        Arows=np.array(Arows);drows=np.array(drows);lastrows=np.array(lastrows)
        u=Arows@q;v=g*u**3
        explicit=v@(Arows@D@q-drows@q)
        expected=v@(lastrows@D@q)
        bound=np.sum(abs(v)*abs(X)**n/(a**(n+1)*factorial(n)))*np.linalg.norm(q)
        assert abs(explicit-expected)<1e-12 and abs(explicit)<bound+1e-12
        cutoffs.append(dict(L=L,R=n,ward_residual=float(abs(explicit)),bound=float(bound)))
# Quasi-local kernel and local Taylor truncation bounds on bounded X.
loc=[]
for L in (16,32,64):
    a=.9;D=Dmat(L,a)
    for x in (.1,1.,3.,8.):
        E=expm(x*D)
        n=np.arange(L)
        alias=np.array([sum(jv(int(d+t*L),x/a) for t in range(-12,13)) for d in n])
        er=np.max(np.abs(E[0]-alias))
        assert er<1e-13
        S=np.eye(L); term=np.eye(L)
        for R in range(0,17):
            if R:term=term@(x*D)/R;S+=term
            b=np.exp(abs(x/a))*abs(x/a)**(R+1)/factorial(R+1)
            e=np.linalg.norm(E-S,2)
            assert e<=b+1e-12
            if R in (2,4,8,12,16):loc.append(dict(L=L,x=x,R=R,bessel_error=float(er),truncation_error=float(e),operator_bound=float(b)))

# Exact rational independence on powers-of-two sizes via coefficient vectors in Z[zeta].
# sin(j angle) times 2i = zeta^j+zeta^(L/2-j).
ranks=[]
for s in range(2,10):
    L=2**s; cols=np.zeros((L//2,L//4),dtype=int)
    for j in range(1,L//4+1):cols[j,j-1]+=1;cols[L//2-j,j-1]+=1
    gram=cols.T@cols
    assert np.array_equal(gram,np.diag([2]*(L//4-1)+[4]))
    ranks.append(dict(L=L,required_independent_compact_rotors=L//4,coefficient_rank=L//4,nonzero_gram_diagonals=np.diag(gram).tolist()))

# Full quartic matrix elements for four distinct modes, compared to coincident pair.
# Only these modes are needed: transitions use all four operator factors.
um=[]
for L in (8,16,32):
    for j in sorted(set([1,max(1,L//8),L//4])):
        a=.9; m=.4; k=2*np.pi*j/L; theta=[k,np.pi-k,-k,-np.pi+k]
        if j==L//4: theta=[k,-k]; ini=(2,0); fin=(0,2); dim=4
        else: ini=(1,1,0,0);fin=(0,0,1,1);dim=3
        M=len(theta); annih=np.diag(np.sqrt(np.arange(1,dim)),1)
        AA=[]
        for h in range(M):
            B=np.array([[1.]])
            for i in range(M):B=np.kron(B,annih if h==i else np.eye(dim))
            AA.append(B)
        w=np.sqrt(m*m+4*np.sin(np.array(theta)/2)**2/a**2)
        ve=0j
        ii=np.ravel_multi_index(ini,(dim,)*M); fi=np.ravel_multi_index(fin,(dim,)*M)
        # Direct action four times on a ket, avoids dense matrix fourth powers.
        z=np.zeros(dim**M,dtype=complex);z[ii]=1
        for x in range(L):
            B=sum(A*np.exp(1j*t*x)/np.sqrt(2*om*L) for A,t,om in zip(AA,theta,w));B+=B.conj().T
            out=z
            for power in range(4):out=B@out
            ve+=out[fi]/4
        expected=3/(4*w[0]**2*L) if M==2 else 3/(2*w[0]*w[1]*L)
        difference=float(np.dot(np.array(ini)-np.array(fin),np.sin(theta)/a))
        assert abs(ve-expected)<1e-12 and abs(difference-4*np.sin(k)/a)<1e-12
        um.append(dict(L=L,j=j,charge_transfer=difference,V_real=float(ve.real),expected=float(expected)))

# Noncompact lift: fixed total charge c reduces to relative matter Hc=H0+gV+(c-P)^2/(2I).
# Two-state resonance comparator (explicit approximation, no full-lattice claim).
two=[]
for I in (.5,2.,10.,100.):
    for c in (0.,2.):
        for coupling in (.05,.2):
            pm=np.array([2.,-2.]);det=(c+2)**2/(2*I)-(c-2)**2/(2*I)
            H=np.diag((c-pm)**2/(2*I))+np.array([[0,coupling],[coupling,0]])
            w=np.sqrt(det*det+4*coupling**2)
            T=np.pi/w; U=expm(-1j*T*H)
            prob=abs(U[1,0])**2; pred=4*coupling**2/w**2
            assert abs(prob-pred)<1e-13
            two.append(dict(I=I,total_charge=c,coupling=coupling,detuning=det,maximum_transfer=float(prob),formula=float(pred),initial_geometry_charge=c-2,final_geometry_charge=c+2))
result=dict(distributed_geometry=distrib,finite_range_residual=cutoffs,classical_runs=runs,max_C_error=max(r["conserved_charge_error"] for r in runs),max_E_error=max(r["energy_error"] for r in runs),max_exchange=max(r["matter_momentum_excursion"] for r in runs),locality_checks=loc,rank_controls=ranks,quartic_controls=um,recoil_controls=two)
print(json.dumps(result,indent=2))
