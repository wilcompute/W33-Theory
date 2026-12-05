"""Local Maxwell x Z3 flow control; python3, NumPy required."""
import itertools as it
import numpy as np


def shell(L):
    grid = np.arange(L)
    k = np.stack(np.meshgrid(grid, grid, grid, indexing="ij"), axis=-1)
    d = np.exp(2j*np.pi*k/L)-1
    return d.reshape(-1, 3)


def check_poles():
    print("L, omega_axis, L*omega_axis, relative_equal_momentum_frequency_difference")
    for L in (4, 8, 16, 32, 64):
        d = shell(L)
        cone = np.linalg.norm(d, axis=1)
        # Check each component's contribution, using all nonzero wavevectors.
        z = d[1:]
        norms = cone[1:]
        D = np.einsum("ni,nj->nij",z,z.conj())
        K = norms[:,None,None]**2*np.eye(3)-D
        P = K/norms[:,None,None]**2
        assert np.max(abs(np.trace(P,axis1=1,axis2=2)-2)) < 1e-13
        assert np.max(abs(P@P-P)) < 1e-13
        assert np.max(abs((P@z[:,:,None]))) < 1e-13
        w = min(norms)
        assert np.isclose(w,2*np.sin(np.pi/L))
        a=abs(d[(L**2)+L+1,0])
        assert np.isclose(cone[(L**2)+L+1], np.sqrt(3)*a)
        # Distinct equal-length integer momenta (3,0,0) and (2,2,1).
        p = cone[3*L**2]
        q = cone[2*L**2+2*L+1]
        print(f"{L:2}, {w:.9f}, {L*w:.9f}, {f"{abs(p-q)/p:.9f}" if L>=8 else "n/a"}")
    # For the lowest momentum take E_y: a single-exponential correlator,
    # verified using exact oscillator ladder factors through level 6.
    w=2*np.sin(np.pi/8)
    an=np.diag(np.sqrt(np.arange(1,7)),1)
    Em=1j*np.sqrt(w/2)*(an.T-an)
    tau=.7
    im=float(np.vdot(Em[:,0],np.exp(-tau*w*np.arange(7))*Em[:,0]).real)
    assert abs(im-w/2*np.exp(-tau*w))<1e-14
    assert np.count_nonzero(Em[:,0])==1
    print(f"L8 E_y one-pole residue={w/2:.9f}, C(tau=0.7)={im:.9f}")


def cube(L):
    sites=list(it.product(range(L),repeat=3))
    index={s:i for i,s in enumerate(sites)}
    def tick(s,a):
        return tuple((x+(a==b))%L for b,x in enumerate(s))
    def e(s,a):
        return 3*index[s]+a
    ps=[]
    for s in sites:
        for a,b in it.combinations(range(3),2):
            ps.append((e(s,a),e(tick(s,a),b),e(tick(s,b),a),e(s,b)))
    pm=np.zeros((len(ps),len(ps)))
    pm[np.arange(len(ps))[:,None],np.array(ps)]=[1,1,-1,-1]
    return sites, tick, e, pm


def check_flows():
    L=3
    sites,tick,e,pm=cube(L)
    signs=np.array([1,1,-1,-1])
    transitions=0
    for x in it.product(range(3),repeat=4):
        for a in [1,2]:
            y=(x+a*signs)%3
            if np.count_nonzero(x)==np.count_nonzero(y):
                assert np.all((y-a*signs)%3==x)
                transitions+=1
    assert transitions
    def charges(j):
        q=np.zeros(len(sites),dtype=np.int64)
        siteindex={s:i for i,s in enumerate(sites)}
        for x in sites:
            for a in range(3):
                q[siteindex[x]]+=j[e(x,a)]
                q[siteindex[tick(x,a)]]-=j[e(x,a)]
        return q%3
    def cut(j,a,k):
        return sum(j[e(x,a)] for x in sites if x[a]==k)%3
    j=np.zeros(3*L**3,dtype=int)
    for x in range(L):
        j[e((x,0,0),0)]=1
    assert np.count_nonzero(j)==L and not charges(j).any()
    assert [cut(j,0,k) for k in range(L)]==[1]*L
    for row in pm.astype(int):
        sel=row!=0
        assert all(np.count_nonzero((j[sel]+a*row[sel])%3)!=np.count_nonzero(j[sel]) for a in [1,2])
    j=np.zeros_like(j)
    path=[(0,0,0),(1,0,0),(1,1,0),(1,1,1),(0,1,1),(0,0,1),(0,0,0)]
    for x,y in zip(path,path[1:]):
        a=next(i for i in range(3) if x[i]!=y[i])
        if tick(x,a)==y: j[e(x,a)]=1
        else: j[e(y,a)]=2
    y=(j-pm[0].astype(int))%3
    assert not charges(j).any() and not charges(y).any()
    assert np.count_nonzero(j)==np.count_nonzero(y)==6
    assert all(cut(j,a,k)==cut(y,a,k)==0 for a in range(3) for k in range(L))
    print(f"Plaquette occupancy-preserving directed transitions over 81 local states: {transitions}; bent six-link loop move verified.")


def check_dressing():
    lam=.05
    print("L, dressed winding gap (Delta=1), vacuum-shift upper bound")
    for L in (3,4,5,6):
        sites,tick,e,C=cube(L)
        occupied=[e((x,0,0),0) for x in range(L)]
        weights=np.abs(C[:,occupied]).sum(axis=1)
        assert weights.sum()==4*L and weights.max()==1
        K=C.T@((1+lam*weights[:,None])*C)
        eigs=np.linalg.eigvalsh(K)
        frequencies=np.sqrt(eigs[eigs>1e-8])
        free=np.linalg.norm(shell(L),axis=1)
        assert len(frequencies)==2*(L**3-1)
        vacuum_shift=.5*frequencies.sum()-free.sum()
        upper=(2*lam/3)*L*free.mean()
        assert 0<vacuum_shift<upper<1
        print(f"{L:2}, {L+vacuum_shift:.9f}, {upper:.9f}")


if __name__=="__main__":
    check_poles()
    check_flows()
    check_dressing()
