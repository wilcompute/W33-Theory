"""Quantum Z3 square disk coupled to the two-band Wilson-Chern model."""
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
from math import sqrt
from scipy.sparse.linalg import LinearOperator, eigsh, expm_multiply

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
W=np.exp(2j*np.pi/3)

class Disk:
    def __init__(self,l=3,b=3,J=2,g=.6,mode='quantum'):
        self.l,self.b,self.g=l,b,g
        V=l*b
        v=lambda x,y:x+l*y
        self.edges=[(v(x,y),v(x+1,y),0,x,y) for y in range(b) for x in range(l-1)]
        self.edges += [(v(x,y),v(x,y+1),1,x,y) for y in range(b-1) for x in range(l)]
        indexes={(d,x,y):i for i,(_,_,d,x,y) in enumerate(self.edges)}
        P=(l-1)*(b-1)
        q=3**P if mode=='quantum' else 1
        powers=3**np.arange(P)
        fs=(np.arange(q)[:,None]//powers[None,:])%3
        potential=J*np.count_nonzero(fs,axis=1)+g*2*len(self.edges)/3 if mode=='quantum' else np.zeros(1)
        self.V,self.q,self.fs,self.M=V,q,fs,2*V*q
        face=lambda x,y:x+(l-1)*y
        self.pump=indexes[0,min(1,l-2),0] # rim edge; adjacent plaquette receives probe flux
        rows,cols,vals=[],[],[]
        def terms(a,b,c):
            rows.extend(np.broadcast_to(a,(q,)).tolist())
            cols.extend(np.broadcast_to(b,(q,)).tolist())
            vals.extend(np.broadcast_to(c,(q,)).tolist())
        i=np.arange(q)*2*V
        for n in range(V):
            for s in range(2): terms(i+2*n+s,i+2*n+s,potential+(-1)**s)
        def matrix():
            a=coo_matrix((np.array(vals),(np.array(rows),np.array(cols))),shape=(self.M,self.M)).tocsr()
            rows.clear(); cols.clear(); vals.clear()
            return a
        H0=matrix(); B=None
        for e,(u,vv,d,x,y) in enumerate(self.edges):
            ae=-fs[:,[face(x,j) for j in range(y)]].sum(axis=1) if d==0 else np.zeros(q,int)
            hop=(Z+1j*(X if d==0 else Y))/2
            for s in range(2):
                for r in range(2):
                    terms(i+2*u+s,i+2*vv+r,hop[s,r]*W**(ae%3))
            if e==self.pump: B=matrix()
            else:
                h=matrix()
                H0=H0+h+h.getH()
            if mode!='quantum' or not g: continue
            # Coboundary for a one-unit positive electric shift on this original link.
            inc=np.zeros(P,int)
            if d==0:
                if y<b-1: inc[face(x,y)]+=1
                if y>0: inc[face(x,y-1)]-=1
            else:
                if x>0: inc[face(x-1,y)]+=1
                if x<l-1: inc[face(x,y)]-=1
            dest=2*V*(((fs+inc)%3)@powers)
            # Tree gauge: all vertical links plus bottom horizontals. The
            # correcting gauge equals 1 on the child component of a tree edge.
            for n in range(V):
                xx,yy=n%l,n//l
                chi=((d==0 and y==0 and xx>x) or (d==1 and xx==x and yy>y))
                for s in range(2):
                    terms(dest+2*n+s,i+2*n+s,-g*W**chi/3)
            shift=matrix()
            H0=H0+shift+shift.getH()
        self.H0,self.B=H0,B
        self.E0=np.sort(np.linalg.eigvalsh(Z)).tolist()
        self.region=np.tile(np.repeat([bool(n%l in (0,l-1) or n//l in (0,b-1)) for n in range(V)],2),q)
        self.R=np.tile(np.repeat(np.sin(2*np.pi*fs.sum(axis=1)/3),2*V),(1,)).ravel()
        self.faces=np.repeat(np.count_nonzero(fs,axis=1),2*V)
        self.Rlocal=np.repeat(np.sin(2*np.pi*fs[:,0]/3),2*V)
    def h(self,phi):
        a=np.exp(1j*phi)*self.B
        return self.H0+a+a.getH()
    def j(self,phi):
        # dH/dφ phase, oriented from source to destination.
        a=1j*np.exp(1j*phi)*self.B
        return a+a.getH()

def inner(p,O,p2=None):
    if p2 is None: p2=p
    return np.vdot(p,O@p2)

def state(d,H):
    # Deterministic initialization.
    seed=np.random.default_rng(441).normal(size=d.M)
    E,P=eigsh(H,k=1,which='SA',tol=1e-11,v0=seed)
    return E[0],P[:,0]

def boundary_window(d):
    energies=[]
    for phi in np.linspace(0,2*np.pi,17):
        H=d.h(phi)
        if d.M<100:
            e,u=np.linalg.eigh(H.toarray())
            idx=np.argsort(abs(e))[:4]
            e=e[idx]; u=u[:,idx]
        else:
            # For this test the gauge separation is ample. Shift zero physis
            # is recentered by the decoupled gauge vacuum energy.
            G=d.H0[::2*d.V,::2*d.V]
            Eg=eigsh(G,k=1,which='SA',tol=1e-10,return_eigenvectors=False)[0]-1
            e,u=eigsh(H,k=4,sigma=Eg,which='LM',tol=2e-9,v0=np.cos(np.arange(d.M)))
            e=e-Eg
        idx=e.argsort()
        energies.append(dict(phi=phi,e=e[idx].tolist(),
                             rim_weight=np.sum(abs(u[d.region][:,idx])**2,axis=0).tolist()))
    return energies

def krylov(d,H,P,E,n=30):
    v=d.R*P
    v-=np.vdot(P,v)*P
    w=np.linalg.norm(v)**2
    if w<1e-15: return dict(weight=w)
    Q=[]; beta=[]; alpha=[]; v/=np.sqrt(w)
    for _ in range(n):
        Q.append(v); u=H@v-E*v
        alpha.append(np.vdot(v,u).real)
        for _ in range(2):
            for q in Q: u-=np.vdot(q,u)*q
        b=np.linalg.norm(u)
        if b<1e-11: break
        beta.append(b); v=u/b
    T=np.diag(alpha)+np.diag(beta[:len(alpha)-1],1)+np.diag(beta[:len(alpha)-1],-1)
    ev,U=np.linalg.eigh(T)
    assert abs(sum(U[0]**2)-1)<1e-12
    assert abs(np.dot(ev,U[0]**2)-alpha[0])<1e-12
    return dict(weight=w,first_moment=alpha[0]*w,n_krylov=len(ev),
                finite_ritz_lowest=ev[0],finite_ritz_lowest_residue=w*U[0,0]**2,
                largest_line_energy=ev[np.argmax(U[0]**2)],largest_line_residue=w*max(U[0]**2),
                below_half=float(w*sum(U[0,ev<.5]**2)))

def cycle(d,T,N,initial=None,amplitude=2*np.pi):
    H=d.h(0)
    if initial is None:
        E,p=state(d,H); reference=True
    else:
        p=np.pad(initial,(0,d.M-len(initial)))
        E=inner(p,H).real; reference=False
    init=p.copy()
    R=lambda x:float(np.sum(abs(x[d.region])**2))
    rim0=R(p); flux0=float(np.dot(abs(p)**2,d.faces))
    maxnorm=0; integral=0; Qloop=0
    for j in range(N):
        dt=T/N
        phi=amplitude*(j+.5)/N
        h=d.h(phi); op=d.j(phi)
        q=expm_multiply(-1j*dt/2*h,p)
        p=expm_multiply(-1j*dt/2*h,q)
        # The disk cut includes every crossing bond, not the flux-thread bond.
        rimcomm=2*np.vdot(q[d.region],(h@q)[d.region]).imag
        integral+=dt*rimcomm
        Qloop+=dt*inner(q,op).real
        maxnorm=max(maxnorm,abs(np.vdot(p,p).real-1))
    end=R(p); assert abs(end-rim0-integral)<.01
    return dict(T=T,N=N,energy=E,initial_rim=rim0,rim_pumped=end-rim0,cut_integral=integral,
                prob_return=abs(np.vdot(init,p))**2,flux_initial=flux0,
                flux_final=float(np.dot(abs(p)**2,d.faces)),loop_current_integral=Qloop,
                max_norm_error=maxnorm,static_loop_spectrum=krylov(d,H,init,E) if reference else None)

def gauge_lift():
    # Independent unreduced 2x2 link Hilbert space, with every gauge transform.
    from itertools import product
    d=Disk(2,2)
    l=len(d.edges); V=d.V
    ap=3**np.arange(l); bdim=2*V
    ang=list(product(range(3),repeat=l))
    idx=lambda a:int(a@ap)*bdim
    c=np.zeros((3**l*bdim,d.M),complex)
    for f in range(3):
        can=np.array([0,-f,0,0])
        for k in product(range(3),repeat=V-1):
            ch=(0,)+k
            aa=(can+np.array([ch[u]-ch[v] for u,v,*_ in d.edges]))%3
            for n in range(V):
                for z in range(2): c[idx(aa)+2*n+z,f*bdim+2*n+z]=W**ch[n]/sqrt(3**(V-1))
    H=np.zeros((len(c),len(c)),complex)
    for aa in ang:
        a=np.array(aa); i=idx(a)
        hol=(a[0]-a[1]-a[2]+a[3])%3
        H[i:i+bdim,i:i+bdim]=np.kron(np.eye(V),Z)+np.eye(bdim)*(2*(hol!=0)+2*.6*l/3)
        for j,(u,v,ax,_,_) in enumerate(d.edges):
            B=(Z+1j*(X if ax==0 else Y))/2*W**a[j]
            if j==d.pump: B*=np.exp(.17j)
            H[i+2*u:i+2*u+2,i+2*v:i+2*v+2]+=B
            H[i+2*v:i+2*v+2,i+2*u:i+2*u+2]+=B.conj().T
            z=a.copy(); z[j]=(z[j]+1)%3; k=idx(z)
            H[k:k+bdim,i:i+bdim]-=.6/3*np.eye(bdim)
            H[i:i+bdim,k:k+bdim]-=.6/3*np.eye(bdim)
    err=float(np.max(abs(H@c-c@d.h(.17).toarray())))
    assert err<1e-12
    return dict(unreduced_dim=len(c),physical_dim=d.M,intertwiner_residual=err)

def exact_measure(d,seed):
    E,U=eigh(d.h(0).toarray(),driver='evd',check_finite=False)
    v=U[:,0]
    out={}
    for n,O in [('rim',d.R),('single_face',d.Rlocal)]:
        weights=abs(U.conj().T@(O*v))**2
        weights[0]=0
        gap=E-E[0]
        j=np.argmax(weights)
        out[n]=dict(weight=float(sum(weights)),first_moment=float(weights@gap),
                    low_half=float(sum(weights[gap<.5])),low_one=float(sum(weights[gap<1])),
                    lowest_bright=float(gap[np.flatnonzero(weights>1e-10)[0]]),
                    largest_line=float(gap[j]),largest_residue=float(weights[j]))
    B=np.pad(seed,(0,d.M-len(seed)))
    w=abs(U.conj().T@B)**2
    G=d.H0[::2*d.V,::2*d.V]
    Eg=eigsh(G,k=1,which='SA',tol=1e-10,return_eigenvectors=False)[0]-1
    i=np.argmax(w)
    out['bare_edge_seed']=dict(largest_line=float(E[i]-Eg),largest_weight=float(w[i]),
                      participation=float(1/sum(w*w)),within_middle=float(sum(w[abs(E-Eg)<.5])))
    return out

def chern(N=31,mass=1.0):
    states=np.zeros((N,N,2),complex)
    for x in range(N):
        for y in range(N):
            k,l=2*np.pi*np.array([x,y])/N
            H=-np.sin(k)*X-np.sin(l)*Y+(mass+np.cos(k)+np.cos(l))*Z
            states[x,y]=np.linalg.eigh(H)[1][:,0]
    total=0
    for x in range(N):
        for y in range(N):
            u,v,w,z=(states[j%N,k%N] for j,k in ((x,y),(x+1,y),(x+1,y+1),(x,y+1)))
            total+=np.angle(np.vdot(u,v)*np.vdot(v,w)*np.vdot(w,z)*np.vdot(z,u))
    return float(total/(2*np.pi))

if __name__=='__main__':
    d=Disk(mode='bare',g=0); q=Disk()
    h=q.h(.17)
    assert (h-h.getH()).nnz==0
    I=q.j(.17)
    err=(q.h(.1700001)-q.h(.1699999))/2e-7-I
    assert np.max(abs(err.data))<1e-8
    ev,vec=np.linalg.eigh(d.h(0).toarray())
    edge=vec[:,np.argmin(abs(ev-.2))]
    assert np.sum(abs(edge[d.region])**2)>.98
    cs=[chern(31,m) for m in (1.,3.)]
    assert np.isclose(abs(cs[0]),1) and abs(cs[1])<1e-10
    result=dict(chern=cs,matched_edge_cycles={'bare':cycle(d,5,120,edge),'quantum':cycle(q,5,120,edge),'quantum_hold':cycle(q,5,120,edge,amplitude=0.)},bare=boundary_window(d),quantum=boundary_window(q),physical_dimension=q.M,gauge_lift=gauge_lift(),exact_measure=exact_measure(q,edge),
                bare_cycles=[cycle(d,5,n) for n in (60,120)],
                quantum_cycles=[cycle(q,5,n) for n in (60,120)])
    print(json.dumps(result,indent=2))
