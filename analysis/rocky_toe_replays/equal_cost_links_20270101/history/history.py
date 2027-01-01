"""Operational exchange proper-time clock on finite Dirac automaton."""
import itertools,json,math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh,expm
X=np.array([[0.,1.],[1.,0.]],complex);Y=np.array([[0.,-1j],[1j,0.]],complex);Z=np.diag([1.,-1.]);I=np.eye(2,dtype=complex)

def automaton(a,k):
    return math.cos(a)*np.diag([np.exp(-1j*k),np.exp(1j*k)])-1j*math.sin(a)*X

def rot(g):return math.cos(g)*I-1j*math.sin(g)*X
def energy(a,k,g=0.):return math.acos(np.clip(math.cos(a)*math.cos(k)*math.cos(g)-math.sin(a)*math.sin(g),-1,1))
def state(a,k):
    e=energy(a,k);p=math.cos(a)*math.sin(k);m=math.sin(a);S=math.sin(e)
    v=p/S;D=m/S
    u=np.array([math.sqrt(max(0.,(1+v)/2)),math.sqrt(max(0.,(1-v)/2))],complex)
    assert np.linalg.norm(automaton(a,k)@u-np.exp(-1j*e)*u)<1e-11
    return u,e,v,D

def power(U,e,n):
    return math.cos(n*e)*I+math.sin(n*e)/math.sin(e)*(U-math.cos(e)*I)

def identity_tests():
    rows=[];mx=0.;finite=0.;boundmax=0.
    for a in [.05,.12,.35,.6,1.0,1.4]:
        for k in np.linspace(-math.pi,math.pi,257):
            u,e,v,D=state(a,k);U=automaton(a,k);U2=np.diag([np.exp(-1j*k),1])@rot(a)@np.diag([1,np.exp(1j*k)])
            vel=(energy(a,k+1e-6)-energy(a,k-1e-6))/2e-6
            c1=(energy(a,k,1e-6)-energy(a,k,-1e-6))/2e-6
            c2=(energy(a+1e-6,k)-energy(a-1e-6,k))/2e-6
            mx=max(mx,float(np.max(abs(U.conj().T@U-I))),float(np.max(abs(U-U2))),abs(D*D+v*v-1),
                   abs(np.vdot(u,X@u).real-D),abs(np.vdot(u,Z@u).real-v),abs(2*abs(u[0]*u[1])-D))
            finite=max(finite,abs(vel-v),abs(c1-D),abs(c2-math.cos(k)*D))
            for g in [.025*a,.1*a,.3*a,.5*a]:
                rate=(energy(a,k,g)-energy(a,k,-g))/(2*g)
                err=D-rate
                # E''' bounded uniformly on [-g,g]: |f'|≤1, (1−A²−B²)≤1, (1+2f²)≤3.
                bd=g*g/(2*math.sin(a-g)**5)
                assert err>=-2e-11 and err<=bd+2e-11
                boundmax=max(boundmax,max(0.,err))
            if k in (-math.pi,0.,math.pi) or abs(abs(k)-math.pi/2)<1e-12 or abs(k-.5)<.015:
                rows.append(dict(a=a,k=float(k),v=v,dilation=D,mass_angle_rate=math.cos(k)*D,
                                 finite_clock_rate=(energy(a,k,.05*a)-energy(a,k,-.05*a))/(.1*a)))
    assert mx<1e-10 and finite<2e-8
    return dict(momentum_mass_samples=6*257,finite_g_samples=6*257*4,max_identity_residual=mx,
                finite_difference_residual=finite,max_finite_clock_deficit=boundmax,representative=rows)

def ramsey(a,k,g,n):
    u,e,v,D=state(a,k);U=automaton(a,k)
    P=power(rot(g)@U,energy(a,k,g),n)
    Q=power(rot(-g)@U,energy(a,k,-g),n)
    overlap=np.vdot(Q@u,P@u)
    dephase=np.trace(np.diag(abs(u)**2)@(Q.conj().T@P))
    s=n*g
    target=np.exp(-2j*s*D)
    dephase_target=math.cos(2*s*D)-1j*v*v*math.sin(2*s*D)
    # Actual evolution compared to first order; no global momentum superposition phase retained.
    return dict(a=a,k=k,g=g,ticks=n,v=v,D=D,clock_reference_s=s,
                coherent_re=float(overlap.real),coherent_im=float(overlap.imag),coherent_visibility=float(abs(overlap)),
                coherent_target_residual=float(abs(overlap-target)),dephased_re=float(dephase.real),
                dephased_im=float(dephase.imag),dephased_target_residual=float(abs(dephase-dephase_target)))

def packets():
    rows=[]
    a=.35;g=.002;n=1200;s=n*g
    k=np.linspace(-math.pi,math.pi,513,endpoint=False)
    D=np.array([state(a,float(z))[3] for z in k]);ov=np.array([complex(r['coherent_re'],r['coherent_im']) for z in k for r in [ramsey(a,float(z),g,n)]])
    for k0 in [0.,.4,1.2]:
        for sig in [.015,.1,.35]:
            dg=(k-k0+math.pi)%(2*math.pi)-math.pi;w=np.exp(-dg**2/(2*sig**2));w/=sum(w)
            c=np.dot(w,ov);target=np.dot(w,np.exp(-2j*s*D))
            rows.append(dict(k0=k0,momentum_sigma=sig,visibility=float(abs(c)),ideal_visibility=float(abs(target)),
                             residual=float(abs(c-target)),mean_dilation=float(np.dot(w,D)),
                             mean_rate_phase_visibility=1.,phase_averaging_deficit=float(1-abs(target))))
    # Two localized momentum components with equal weights.
    d0=state(a,0.)[3];d1=state(a,1.2)[3];target_s=math.pi/(2*(d0-d1));n2=round(target_s/g)
    r0=ramsey(a,0.,g,n2);r1=ramsey(a,1.2,g,n2)
    ov2=(complex(r0['coherent_re'],r0['coherent_im'])+complex(r1['coherent_re'],r1['coherent_im']))/2
    return dict(wavepackets=rows,two_path=dict(ticks=n2,d0=d0,d1=d1,actual_visibility=float(abs(ov2)),
                ideal_visibility=float(abs(np.cos(n2*g*(d0-d1)))),each_component_visibility=[r0['coherent_visibility'],r1['coherent_visibility']]))

def protected():
    # Three physical qutrit shares, logical qutrit includes clock levels +/-1 and unused third level.
    E=np.zeros((27,3),complex)
    for j in range(3):
        for t in range(3):E[9*t+3*((t+j)%3)+(t+2*j)%3,j]=1/math.sqrt(3)
    C=np.diag([1.,-1.,0.]);lifts=[]
    for missing in range(3):
        p,q=[i for i in range(3) if i!=missing]
        vals=[]
        for d in itertools.product(range(3),repeat=3):
            j=(d[q]-d[p])*pow(q-p,-1,3)%3;vals.append(C[j,j])
        L=np.diag(vals);assert np.max(abs(L@E-E@C))<1e-12;lifts.append(L)
    a=.35;g=.02;maxres=0.;rows=[]
    for k in [0.,.4,1.2]:
        u,*_=state(a,k);base=np.kron(u,np.array([1.,1.,0.])/math.sqrt(2));enc=np.kron(I,E)
        U=automaton(a,k);small=expm(-1j*g*np.kron(X,C))@np.kron(U,np.eye(3))
        def big(L):return expm(-1j*g*np.kron(X,L))@np.kron(U,np.eye(27))
        avg=big(sum(lifts)/3);wins=[big(L) for L in lifts]
        for n in [11,53]:
            target=enc@np.linalg.matrix_power(small,n)@base
            for lost in range(3):
                for t in [0,n//2,n]:
                    actual=np.linalg.matrix_power(wins[lost],n-t)@np.linalg.matrix_power(avg,t)@enc@base
                    res=float(np.linalg.norm(actual-target));maxres=max(maxres,res)
                    rows.append(dict(k=k,ticks=n,lost_share=lost,loss_tick=t,residual=res))
    assert maxres<1e-10
    return dict(physical_dimension=54,logical_clock_dimension=3,checks=len(rows),max_loss_time_purification_residual=maxres,rows=rows)

def ideals(pred):
    seen={0};todo=[0];edges=[]
    while todo:
        I0=todo.pop()
        for k,p in enumerate(pred):
            if I0>>k&1 or I0&p!=p:continue
            J=I0|1<<k;edges.append((I0,J,k))
            if J not in seen:seen.add(J);todo.append(J)
    return sorted(seen,key=lambda z:(z.bit_count(),z)),edges

def lift(pred):
    s,_=ideals(pred)
    return [sum(1<<k for k,x in enumerate(s) if x!=I0 and x&I0==x) for I0 in s]

def history_matrix(pred):
    s,e=ideals(pred);R=len(pred);ins={x:[] for x in s};out={x:[] for x in s}
    for x,y,k in e:ins[y].append(x);out[x].append(y)
    a={0:1};b={s[-1]:1}
    for x in s[1:]:a[x]=sum(a[y] for y in ins[x])
    for x in s[-2::-1]:b[x]=sum(b[y] for y in out[x])
    ix={x:i for i,x in enumerate(s)};A=np.zeros((len(s),len(s)))
    for x,y,k in e:
        r=x.bit_count();h=math.sqrt(float(F((r+1)*(R-r)*a[x]*b[y],b[x]*a[y])))/R
        A[ix[x],ix[y]]=A[ix[y],ix[x]]=h
    return A,np.array([x.bit_count() for x in s])

def history_clock(pred,a,k,delta,completion):
    # Full actual clock eigenbasis, not replaced by a single qubit. A norm one.
    A,ranks=history_matrix(pred);R=len(pred);vals,W=eigh(A);init=W[0,:]
    assert max(abs(vals))<1+1e-10
    u,e,v,D=state(a,k)
    s_goal=math.pi*R/(2*D) if completion else R*.6
    n=round(s_goal/delta);s=n*delta
    U=automaton(a,k);spins=[]
    for x in vals:
        h=delta*x;Ug=rot(h)@U
        # Remove common huge carrier phase for stable comparison.
        vg=np.exp(1j*n*e)*power(Ug,energy(a,k,h),n)@u
        spins.append(vg)
    B=W@(init[:,None]*np.array(spins))
    ideal=W@(init*np.exp(-1j*s*D*vals));Fid=float(np.linalg.norm(B.conj().T@ideal)**2)
    rank_prob=np.bincount(ranks,np.sum(abs(B)**2,axis=1),minlength=R+1)
    z=math.sin(s*D/R)**2
    target=np.array([math.comb(R,r)*z**r*(1-z)**(R-r) for r in range(R+1)])
    joint=float(np.linalg.norm(B-ideal[:,None]*u[None,:]))
    Rmin=math.sin(a-abs(delta));bd=2*abs(delta)/Rmin+n*delta*delta/(2*Rmin**3)
    assert joint<=bd+1e-8
    return dict(events=R,history_dimension=len(ranks),a=a,k=k,delta=delta,ticks=n,
                D=D,v=v,s=s,target_completion=completion,target_rank_probability=float(target[-1]),
                actual_rank_probability=float(rank_prob[-1]),clock_fidelity=Fid,
                max_rank_probability_residual=float(max(abs(rank_prob-target))),
                joint_state_error=joint,analytic_error_upper=bd)

def acceleration():
    rows=[];a=.35;m=math.sin(a);n=math.cos(a)
    for reverse in [False,True]:
        for N in [20,80,320,1280,5120]:
            path=np.linspace(.1,1.2,N)
            if reverse:path=path[::-1]
            psi=state(a,float(path[0]))[0];start=float(np.vdot(psi,X@psi).real)
            pre=post=target=world=0.;g=.2/N;paths=[psi.copy(),psi.copy()]
            for k in path:
                U=automaton(a,float(k))
                V=n*n*Z+m*n*math.sin(k)*X+m*n*math.cos(k)*Y
                # V is the exact velocity operator i U† d_k U.
                ex=float(np.vdot(psi,V@psi).real);world+=math.sqrt(max(0,1-ex*ex))
                pre+=float(np.vdot(psi,X@psi).real);psi=U@psi
                post+=float(np.vdot(psi,X@psi).real);target+=state(a,float(k))[3]
                for i,s in enumerate([1,-1]):
                    half=rot(s*g/2);paths[i]=half@U@half@paths[i]
            final=float(np.vdot(psi,X@psi).real);assert abs((post-pre)-(final-start))<1e-9
            overlap=np.vdot(paths[1],paths[0])
            weak_tau=float(-np.angle(overlap)/(2*g))
            symmetric=.5*(pre+post)
            rows.append(dict(reverse=reverse,ticks=N,clock_coupling=g,pre_clock=pre,post_clock=post,
                             symmetric_clock=symmetric,adiabatic_target=target,actual_velocity_worldline=world,
                             post_bias=post-target,sym_bias=symmetric-target,sym_worldline_error=symmetric-world,
                             telescoping_residual=float(abs(post-pre-final+start)),
                             lag_prediction=.5*(state(a,float(path[-1]))[3]-state(a,float(path[0]))[3]),
                             actual_symmetric_Ramsey_time=weak_tau,finite_readout_error=weak_tau-symmetric,
                             finite_Ramsey_visibility=float(abs(overlap))))
    return rows

def higher_dim():
    # Product Weyl block W=e^-ixX e^-iyY e^-izZ, u=cos x cos y cos z -sin x sin y sin z.
    a=.35;m=math.sin(a);n=math.cos(a)
    rows=[];mx=0.;maxv=0.;error_max=0.
    beta=np.kron(X,I)
    for x,y,z in itertools.product(np.linspace(-1.5,1.5,9),repeat=3):
        q=np.array([x,y,z]);c=np.cos(q);s=np.sin(q)
        u=float(np.prod(c)-np.prod(s));grad=np.array([-s[i]*np.prod(np.delete(c,i))-c[i]*np.prod(np.delete(s,i)) for i in range(3)])
        W=(c[0]*I-1j*s[0]*X)@(c[1]*I-1j*s[1]*Y)@(c[2]*I-1j*s[2]*Z)
        assert abs(np.trace(W)/2-u)<1e-12
        U=np.block([[n*W,-1j*m*I],[-1j*m*I,n*W.conj().T]])
        e=math.acos(n*u);S=math.sin(e);B=(U-math.cos(e)*np.eye(4))/(-1j*S);P=(np.eye(4)+B)/2
        mx=max(mx,float(np.max(abs(U.conj().T@U-np.eye(4)))),float(np.max(abs(P@beta@P-m/S*P))))
        v=-n*grad/S;D=m/S;err=D*D+float(v@v)-1
        error_max=max(error_max,abs(err));maxv=max(maxv,float(np.linalg.norm(v)))
    for qscale in [.2,.1,.05,.025,.0125]:
        for sign in [1,-1]:
            q=np.array([1,1,sign])*qscale;c=np.cos(q);s=np.sin(q);u=np.prod(c)-np.prod(s)
            grad=np.array([-s[i]*np.prod(np.delete(c,i))-c[i]*np.prod(np.delete(s,i)) for i in range(3)])
            S=math.sqrt(1-(n*u)**2);v=-n*grad/S;D=m/S
            rows.append(dict(qscale=qscale,diagonal_sign=sign,clock_plus_velocity_squared_deficit=float(D*D+v@v-1),
                             eikonal_deficit=float(u*u+grad@grad-1)))
    return dict(samples=9**3,unitarity_and_projected_mass_residual=mx,max_clock_metric_deficit=error_max,max_speed=maxv,low_k=rows)

def local_on_shell():
    a=.4;v=.8;compose=2*v/(1+v*v)
    return dict(a=a,max_lattice_speed=math.cos(a),allowed_each_speed=v,ordinary_composed_speed=compose,
                composed_speed_outside_fixed_mass_band=compose>math.cos(a),
                on_shell_energy_nonadditivity_example=float(math.sin(.3+.7)-math.sin(.3)-math.sin(.7)))

def main():
    rect=[sum(1<<k for k,(a,b) in enumerate(itertools.product(range(2),range(3))) if (a,b)!=(i,j) and a<=i and b<=j) for i,j in itertools.product(range(2),range(3))]
    seq=[rect]
    for i in range(4):seq.append(lift(seq[-1]))
    histories=[]
    for p in [seq[2],seq[4]]:
        for k in [0.,.4,1.2]:
            for d in [.02,.004,.001]:
                histories.append(history_clock(p,.35,k,d,False))
        for k in [.4,1.2]:
            for d in [.004,.001]:
                histories.append(history_clock(p,.35,k,d,True))
    return dict(identities=identity_tests(),Ramsey=[ramsey(.35,k,g,round(.8/g)) for k in [0.,.4,1.2] for g in [.04,.01,.002,.0005]],packets=packets(),
                protected_clock=protected(),history_clock=histories,acceleration=acceleration(),three_dimensional=higher_dim(),composition=local_on_shell())
if __name__=='__main__':print(json.dumps(main(),indent=2))
