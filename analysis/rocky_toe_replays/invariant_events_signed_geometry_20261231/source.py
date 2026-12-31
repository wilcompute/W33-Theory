"""Spacetime triangle scalar gluing: local symplectic dynamics, positive quadrature causal obstruction, signed escape."""
import json
import numpy as np
rng=np.random.default_rng(1316402)
eta=np.diag([-1.,1.])

def moment(cs,ct,cd,upper=False):
    if upper:cs,ct=ct,cs
    C=np.array([[0.,cs,cd],[cs,0.,ct],[cd,ct,0.]])
    return C+np.diag(1/3-C.sum(axis=1))
def Hess(x,mu,C):
    B=np.stack([x[1]-x[0],x[2]-x[0]],axis=1)
    A=abs(np.linalg.det(B))/2
    inv=np.linalg.inv(B);N=np.vstack([-inv.sum(axis=0),inv])
    return A*(-N@eta@N.T-mu*mu*C)
def slab(L,a,h,m,cs,ct,cd):
    Q=np.zeros((2*L,2*L))
    low=np.array([[0.,0.],[0.,a],[h,a]])
    up=np.array([[0.,0.],[h,0.],[h,a]])
    H1=Hess(low,m,moment(cs,ct,cd))
    H2=Hess(up,m,moment(cs,ct,cd,True))
    for j in range(L):
        r=(j+1)%L
        ids=[j,r,L+r];Q[np.ix_(ids,ids)]+=H1
        ids=[j,L+j,L+r];Q[np.ix_(ids,ids)]+=H2
    return Q
def lap(L):
    eye=np.eye(L);return 2*eye-np.roll(eye,1,axis=1)-np.roll(eye,-1,axis=1)
def canonical(Q):
    L=len(Q)//2;A=Q[:L,:L];B=Q[:L,L:];C=Q[L:,L:]
    W=-np.linalg.inv(B)
    return np.block([[W@A,W],[B.T+C@W@A,C@W]])

# Explicit gluing and stable modified Hamiltonian.
gluing=[];positive=[]
for L in (8,15,24):
    for a,h,m in ((.3,.2,1.),(.5,.5,.7),(1.,1.,.5),(.4,.7,.4)):
        for cs,ct in ((0.,0.),(1/9,1/9),(.5,0.)):
            Q=slab(L,a,h,m,cs,ct,0.)
            Me=a*(1+m*m*h*h*ct)
            Ke=a*m*m*np.eye(L)+(1-m*m*a*a*cs)/a*lap(L)
            A=Me/h*np.eye(L)-h/2*Ke;B=-Me/h*np.eye(L)
            Qpred=np.block([[A,B],[B,A]])
            qerr=np.max(abs(Q-Qpred));assert qerr<1e-11
            S=canonical(Q);Om=np.block([[np.zeros((L,L)),np.eye(L)],[-np.eye(L),np.zeros((L,L))]])
            symerr=np.max(abs(S.T@Om@S-Om)); assert symerr<1e-10
            Hinv=np.block([[Ke-h*h/(4*Me)*Ke@Ke,np.zeros((L,L))],[np.zeros((L,L)),np.eye(L)/Me]])
            ierr=np.max(abs(S.T@Hinv@S-Hinv));assert ierr<1e-9
            z=rng.normal(size=2*L);zn=S@z
            # p_prev = -D1 L, p_next=D2 L; check stationarity after gluing another slab.
            zz=S@zn;q0=z[:L];q1=zn[:L];q2=zz[:L]
            pleft=Q[L:,:L]@q0+Q[L:,L:]@q1
            pright=-(Q[:L,:L]@q1+Q[:L,L:]@q2)
            e=np.max(abs(pleft-pright));assert e<1e-9
            gluing.append(dict(L=L,a=a,h=h,m=m,cs=cs,ct=ct,assembly=float(qerr),symplectic=float(symerr),invariant=float(ierr),internal_stationarity=float(e),inertia_min=float(np.min(np.linalg.eigvalsh(Hinv)))))
            kk=2*np.pi*np.fft.fftfreq(L);om2=(m*m+4*(1-m*m*a*a*cs)*np.sin(kk/2)**2/a**2)/(1+m*m*h*h*ct)
            predicted=1-h*h*om2/2
            for v in np.linalg.eigvals(S):
                # trace per Fourier block has reciprocal pair; compare real invariant x=(z+1/z)/2.
                assert np.min(abs(predicted-(v+1/v)/2))<1e-8
            if np.min(np.linalg.eigvalsh(Hinv))>1e-9:
                v=z.copy();E0=v@Hinv@v;mx=0.
                for j in range(100):
                    v=S@v;mx=max(mx,abs(v@Hinv@v-E0)/E0)
                assert mx<1e-10
                positive.append(dict(L=L,a=a,h=h,m=m,cs=cs,ct=ct,relative_energy_error=mx,max_radius=float(max(abs(np.linalg.eigvals(S))))))

# Positive barycentric quadratures with no diagonal point support. Two b values and mirrored legs.
quads=[]
for i in range(202):
    if i==0:b0,b1,w=1/3,1/3,1.
    elif i==1:b0,b1,w=0.,1.,2/3
    else:
        b0=rng.uniform(0,1/3);b1=rng.uniform(1/3,1)
        w=(b1-1/3)/(b1-b0)
    pts=np.array([[1-b0,b0,0],[0,b0,1-b0],[1-b1,b1,0],[0,b1,1-b1]])
    ww=np.array([w,w,1-w,1-w])/2
    mom=pts.T@(pts*ww[:,None])
    cs=mom[0,1];ct=mom[1,2];cd=mom[0,2]
    assert np.max(abs(ww@pts-1/3))<1e-13 and cd==0 and cs+ct<=2/9+1e-15
    for mu in (.1,.4,1.):
        c=1-(mu*mu+4*(1-mu*mu*cs))/(2*(1+mu*mu*ct))
        bound=-1-mu*mu/(18*(1+mu*mu*ct))
        assert c<=bound+1e-14
        quads.append(dict(cs=float(cs),ct=float(ct),mu=mu,nyquist_cos=float(c),upper_bound=float(bound),growth=float(np.exp(np.arccosh(-c)))))
# Even permitting diagonal support, positive quadrature cannot cure the Nyquist instability at fine null CFL.
diagonal_stability=[]
for j in range(102):
    if j==0: pts=np.ones((1,3))/3
    elif j==1: pts=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]]) # exact second moments
    else:
        x=rng.dirichlet([1.,1.,1.])
        pts=np.array([np.roll(x,k) for k in range(3)])
    C=pts.T@pts/len(pts)
    cs,ct,cd=C[0,1],C[1,2],C[0,2]
    assert cs+ct<=2/9+1e-14 and cd<=1/6+1e-14
    for mu in (.1,.4,1.,2.):
        Q=slab(8,1,1,mu,cs,ct,cd); wave=(-1.)**np.arange(8)
        ca=(Q[:8,:8]@wave)[0];cb=-(Q[:8,8:]@wave)[0]
        formula=(-1+mu*mu*(ct+cd+2*cs-.5))/(1+mu*mu*(ct-cd))
        bound=-1-mu*mu/(18*(1+mu*mu*(ct-cd)))
        assert cb>0 and abs(ca/cb-formula)<1e-12 and formula<=bound+1e-14
        diagonal_stability.append(dict(mu=mu,cs=float(cs),ct=float(ct),cd=float(cd),nyquist_cos=float(formula),upper_bound=float(bound)))
# Diagonal quadrature gives a nonlocal inverse even though action is local.
tails=[]
for L in (8,16,32):
    for mu in (.2,.8,1.5):
        for cd in (1/12,1/9):
            Q=slab(L,1.,1.,mu,cd,cd,cd)
            B=-Q[:L,L:]
            b0=1+mu*mu*cd;b1=mu*mu*cd
            expected=b0*np.eye(L)+b1*np.roll(np.eye(L),1,axis=1)
            assert np.max(abs(B-expected))<1e-12
            inv=np.linalg.inv(B);ratio=-b1/b0
            exact=sum(ratio**j*np.roll(np.eye(L),j,axis=1) for j in range(L))/(b0*(1-ratio**L))
            assert np.max(abs(inv-exact))<1e-13
            assert inv[0,L//2]!=0
            tails.append(dict(L=L,mu=mu,cd=cd,ratio=float(abs(ratio)),half_ring_tail=float(abs(inv[0,L//2])),inverse_error=float(np.max(abs(inv-exact)))))

# Signed barycentric rule on spacelike edge: causal, stable massive update at h=a.
causal=[]
for L in (31,64,127):
    for mu in (.05,.4,1.2):
        Q=slab(L,1,1,mu,.5,0,0);S=canonical(Q)
        C=1-mu*mu/2
        # Position update q^(n+1)+q^(n-1)= C(T+T^-1)q^n, exact.
        q0=np.zeros(L);qm=np.zeros(L);q0[0]=1
        prev=qm;cur=q0
        for t in range(1,12):
            nxt=C*(np.roll(cur,1)+np.roll(cur,-1))-prev
            dist=np.minimum(np.arange(L),L-np.arange(L))
            assert np.max(abs(nxt[dist>t]))==0
            prev,cur=cur,nxt
        # Equal-time canonical p is centered; its q→p block may span two cells in one step.
        # Actual q−q canonical Poisson brackets obey the field light cone.
        F=np.eye(2*L); commerr=0.; p_spacelike=float(abs(S[L+2,0]))
        for t in range(1,12):
            F=S@F;dist=np.minimum(np.arange(L),L-np.arange(L))
            commerr=max(commerr,float(np.max(abs(F[:L,L][dist>t]))))
        assert commerr<1e-10 and p_spacelike>0
        radii=np.linalg.eigvals(S)
        assert np.max(abs(abs(radii)-1))<1e-10
        causal.append(dict(L=L,mu=mu,cone_violation=0.,field_bracket_spacelike=commerr,canonical_p_one_step_range2=p_spacelike,spectral_radius=float(max(abs(radii))),cos_at_pi=float(-C)))
# Signed triangle rule remains exactly invariant under finite boosts on same embedded cell.
boost=[]
for i in range(120):
    a=rng.uniform(.2,2);m=rng.uniform(.1,2);x=np.array([[0.,0.],[0.,a],[a,a]])
    q=rng.normal(size=3);rap=rng.uniform(-2,2)
    B=np.array([[np.cosh(rap),np.sinh(rap)],[np.sinh(rap),np.cosh(rap)]])
    x2=x@B.T+rng.normal(size=2)
    C=moment(.5,0,0)
    H1=Hess(x,m,C);H2=Hess(x2,m,C)
    e=np.max(abs(H1-H2));assert e<1e-10
    boost.append(e)
print(json.dumps(dict(gluing=gluing,positive=positive,quadrature=quads,diagonal_stability=diagonal_stability,nonlocal_inverse=tails,causal=causal,boost_controls=len(boost),boost_max=max(boost)),indent=2))
