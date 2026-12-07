"""Half-filled 2D Wilson fermions with quantum Z3 links on open rectangles."""
import json
from itertools import combinations,product
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh,expm_multiply
W=np.exp(2j*np.pi/3)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1])
class Disk:
    def __init__(self,l,b,m=1,J=2,g=.6,quantum=True):
        self.g,self.J,self.l,self.b=g,J,l,b
        V=l*b; M=2*V; self.V,self.M=V,M
        bits=[sum(1<<j for j in js) for js in combinations(range(M),V)]
        takes=np.array([[(s>>j)&1 for j in range(M)] for s in bits])
        self.takes=takes; self.bits=np.array(bits)
        D=len(bits); self.D=D
        ind={s:j for j,s in enumerate(bits)}
        P=(l-1)*(b-1); q=3**P if quantum else 1
        self.q,self.dim=q,q*D
        p=3**np.arange(P)
        fs=np.arange(q)[:,None]//p%3
        self.fs=fs
        self.flux=np.repeat(np.count_nonzero(fs,axis=1),D)
        v=lambda x,y:x+l*y
        f=lambda x,y:x+(l-1)*y
        self.edges=[(v(x,y),v(x+1,y),0,x,y) for y in range(b) for x in range(l-1)]
        self.edges += [(v(x,y),v(x,y+1),1,x,y) for y in range(b-1) for x in range(l)]
        self.pump=0
        self.region=np.tile(takes[:,[j for j in range(M) if (j//2)//l==0]].sum(axis=1),q)
        h=sp.diags((m*(takes[:,::2]-takes[:,1::2]).sum(axis=1)[None,:]
                     +(J*self.flux[::D]+2*g*len(self.edges)/3 if quantum else np.zeros(q))[:,None]).ravel(),format='csr')
        self.h1=np.kron(np.eye(V),m*Z).astype(complex)
        self.b1=np.zeros_like(self.h1)
        for e,(u,v,d,x,y) in enumerate(self.edges):
            hop=(Z+1j*(X if d==0 else Y))/2
            target=self.b1 if e==self.pump else self.h1
            target[2*u:2*u+2,2*v:2*v+2]=hop
            if e!=self.pump: target[2*v:2*v+2,2*u:2*u+2]=hop.conj().T
            ae=-fs[:,[f(x,k) for k in range(y)]].sum(axis=1) if d==0 else np.zeros(q,int)
            block=onebody_edges(u,v,hop,bits,ind)
            B=sp.kron(sp.diags(W**(ae%3)),block,format='csr')
            if e==self.pump: self.B=B
            else: h=h+B+B.getH()
            if not quantum or not g: continue
            inc=np.zeros(P,int)
            if d==0:
                if y<b-1: inc[f(x,y)]+=1
                if y>0: inc[f(x,y-1)]-=1
            else:
                if x>0: inc[f(x-1,y)]+=1
                if x<l-1: inc[f(x,y)]-=1
            dest=((fs+inc)%3)@p
            # Restore tree gauge after original link-angle shift; include neutral charge background.
            ns=[n for n in range(V) if (d==0 and y==0 and n%l>x) or (d==1 and n%l==x and n//l>y)]
            chi=takes[:,[2*n+s for n in ns for s in range(2)]].sum(axis=1)-len(ns)
            S=sp.coo_matrix((np.tile(-g/3*W**(chi%3),q),
               ((dest[:,None]*D+np.arange(D)).ravel(),np.arange(q*D))),shape=h.shape).tocsr()
            h=h+S+S.getH()
        self.H0=h
    def h(self,phi):
        b=np.exp(1j*phi)*self.B
        return self.H0+b+b.getH()
    def current(self,phi):
        b=1j*np.exp(1j*phi)*self.B
        return b+b.getH()
def onebody_edges(u,v,hop,bits,ind):
    rows=[]; cols=[]; val=[]
    for i,z in enumerate(bits):
        for s,t in product(range(2),repeat=2):
            a,b=2*u+s,2*v+t
            if z>>a&1 or not(z>>b&1) or not hop[s,t]: continue
            dest=z^(1<<a)^(1<<b)
            interval=((1<<max(a,b))-1)^((1<<(min(a,b)+1))-1)
            rows.append(ind[dest]);cols.append(i);val.append(hop[s,t]*(-1)**((z&interval).bit_count()))
    return sp.coo_matrix((val,(rows,cols)),shape=(len(bits),len(bits))).tocsr()

def determinant(d,U):
    return np.linalg.det(U[np.nonzero(d.takes)[1].reshape(d.D,d.V),:])

def ed(d,H):
    es,us=eigsh(H,k=2,which='SA',v0=np.cos(np.arange(d.dim)),tol=1e-10)
    p=es.argsort()
    return es[p],us[:,p[0]]

def run(d,T,N,p,amp=2*np.pi):
    ini=p.copy()
    h0=d.h(0)
    def obs(x):
        w=abs(x)**2
        return float(w@d.region),float(w@d.flux)
    D0,F0=obs(p)
    dt=T/N
    Q=cut=0.
    for j in range(N):
        phi=amp*(j+.5)/N
        H=d.h(phi)
        mid=expm_multiply(-.5j*dt*H,p)
        P=d.current(phi)
        Q+=dt*np.vdot(mid,P@mid).real
        cut+=dt*2*np.vdot(d.region*mid,H@mid).imag
        p=expm_multiply(-.5j*dt*H,mid)
    D,F=obs(p)
    assert abs(np.vdot(p,p)-1)<2e-11
    assert abs(D-D0-cut)<.01
    absorbed=np.vdot(p,h0@p).real-np.vdot(ini,h0@ini).real
    work_residual=abs(absorbed-amp*Q/T)
    assert work_residual<.002
    return dict(T=T,steps=N,amplitude=amp,work_residual=work_residual,charge_change=D-D0,cut_integral=cut,cut_residual=abs(D-D0-cut),
                initial_charge=D0,initial_flux_defects=F0,final_flux_defects=F,
                flux_edge_current_integral=Q,return_probability=abs(np.vdot(ini,p))**2,
                absorbed_energy=absorbed)

def gauge_lift():
    # Explicit all-link Hilbert space, not gauge-fixed; lift by local gauge orbit projector.
    d=Disk(2,2)
    D=d.D; V=d.V; E=len(d.edges)
    L=3**E*D
    p=3**np.arange(E)
    c=sp.lil_matrix((L,d.dim),dtype=complex)
    H=sp.lil_matrix((L,L),dtype=complex)
    ind={int(s):i for i,s in enumerate(d.bits)}
    z=sp.diags((d.takes[:,::2]-d.takes[:,1::2]).sum(axis=1),dtype=float)
    I=sp.eye(D,format='csr')
    for f in range(3):
        can=np.array([0,-f,0,0])
        for chi0 in product(range(3),repeat=V-1):
            chi=np.array((0,)+chi0)
            a=(can+np.array([chi[u]-chi[v] for u,v,*_ in d.edges]))%3
            row=int(a@p)*D
            chars=W**((d.takes@np.repeat(chi,2)-chi.sum())%3)
            c[row:row+D,f*D:(f+1)*D]=sp.diags(chars/np.sqrt(27))
    for a0 in product(range(3),repeat=E):
        a=np.array(a0); i=int(a@p)*D
        hol=(a[0]-a[1]-a[2]+a[3])%3
        block=z+I*(2*(hol!=0)+2*.6*E/3)
        for k,(u,v,ax,_,_) in enumerate(d.edges):
            B=onebody_edges(u,v,(Z+1j*(X if ax==0 else Y))/2,list(map(int,d.bits)),ind)*W**a[k]
            if k==d.pump: B*=np.exp(.17j)
            block=block+B+B.getH()
            aa=a.copy(); aa[k]=(aa[k]+1)%3; j=int(aa@p)*D
            H[j:j+D,i:i+D]-=.6/3*I
            H[i:i+D,j:j+D]-=.6/3*I
        H[i:i+D,i:i+D]=block
    H=H.tocsr(); c=c.tocsr()
    delta=H@c-c@d.h(.17)
    err=float(np.max(abs(delta.data),initial=0))
    iso=float(np.max(abs((c.getH()@c-sp.eye(d.dim)).data),initial=0))
    assert err<1e-12 and iso<1e-12
    return dict(physical=d.dim,unreduced=L,intertwiner=err,isometry=iso)

def magnetic_measure(d,E,p):
    H=d.h(0)
    out={}
    for tag,obs in [('oriented_first_plaquette',np.repeat(np.sin(2*np.pi*d.fs[:,0]/3),d.D)),
                    ('even_total_flux_defects',d.flux)]:
        z=obs*p-np.vdot(p,obs*p)*p
        weight=np.vdot(z,z).real
        if weight<1e-13:
            out[tag]=dict(weight=weight); continue
        exact=d.dim<=220
        if exact:
            es,U=np.linalg.eigh(H.toarray())
            us=abs(U.conj().T@z)**2
            es=es-E
        else:
            # Reorthogonalized Lanczos; energies below are finite Ritz values.
            v=z/np.sqrt(weight)
            Q=np.empty((d.dim,64),complex)
            aa=[]; bb=[]
            for k in range(64):
                Q[:,k]=v
                w=H@v-E*v
                aa.append(np.vdot(v,w).real)
                for _ in range(2):
                    w-=Q[:,:k+1]@(Q[:,:k+1].conj().T@w)
                b=np.linalg.norm(w)
                if b<1e-11: break
                bb.append(b); v=w/b
            es,U=np.linalg.eigh(np.diag(aa)+np.diag(bb[:len(aa)-1],1)+np.diag(bb[:len(aa)-1],-1))
            us=weight*abs(U[0])**2
        moment=np.vdot(z,H@z-E*z).real
        np.testing.assert_allclose(us.sum(),weight,atol=1e-11)
        np.testing.assert_allclose(us@es,moment,atol=1e-11)
        out[tag]=dict(weight=weight,first_moment=moment,dimension=len(es),full_eigh=exact,
            lowest_bright=float(es[np.flatnonzero(us>1e-10)[0]]),
            weight_below_half=float(sum(us[es<.5])))
    return out

def cases(l,b,m,g):
    d=Disk(l,b,m=m,g=g); bare=Disk(l,b,m=m,g=0,quantum=False)
    e,u=np.linalg.eigh(bare.h1+bare.b1+bare.b1.conj().T)
    p0=determinant(bare,u[:,:bare.V])
    assert np.isclose(np.linalg.norm(p0),1)
    assert abs(np.vdot(p0,bare.h(0)@p0)-e[:bare.V].sum())<1e-11
    E,dressed=ed(d,d.h(0))
    quench=np.pad(p0,(0,d.dim-len(p0)))
    if g==0:
        assert abs(np.vdot(quench,dressed))**2>1-1e-10
    sweep=[]
    for phi in np.linspace(0,2*np.pi,17):
        es,_=ed(d,d.h(phi))
        sweep.append(float(es[1]-es[0]))
    # One rank-one orbital hop yields one pair of nonzero one-body
    # eigenvalues +/-1 for dH/dphi in each flux block; their exterior-power
    # infinitesimal representation still has norm <=1 at every filling.
    # Thus a nearest-angle grid scan bounds the gap down by 2*pi/16.
    lower=min(sweep)-2*np.pi/16
    assert lower>0
    protocols=[(bare,p0,'bare'),(d,dressed,'dressed'),(d,quench,'quenched')]
    runs={}
    for obj,p,tag in protocols:
        runs[tag]=[run(obj,T,N,p,amp) for T,N,amp in
                   ((3,72,2*np.pi),(6,144,2*np.pi),(12,288,2*np.pi),(6,144,0),(6,288,2*np.pi))]
    assert max(abs(run['charge_change']) for run in runs['dressed'] if run['return_probability']>1-1e-10)<1e-7
    if g!=0 and m==1:
        for obj,p,tag in protocols[:2]:
            runs[tag]+= [run(obj,T,int(T*24),p) for T in (24,48)]
    return dict(gap_lipschitz_lower=lower,size=[l,b],mass=m,g=g,dim=d.dim,overlap=abs(np.vdot(quench,dressed))**2,
                spectral_gap_scan=sweep,runs=runs,magnetic_measure=magnetic_measure(d,E[0],dressed))

def chern(m,N=31):
    U=np.empty((N,N,2),complex)
    for x,y in product(range(N),repeat=2):
        k,l=2*np.pi*np.array([x,y])/N
        H=-np.sin(k)*X-np.sin(l)*Y+(m+np.cos(k)+np.cos(l))*Z
        U[x,y]=np.linalg.eigh(H)[1][:,0]
    return sum(np.angle(np.prod([np.vdot(a,b) for a,b in zip(P,np.roll(P,-1,axis=0))]))
               for x,y in product(range(N),repeat=2)
               for P in [U[[x,(x+1)%N,(x+1)%N,x],[y,y,(y+1)%N,(y+1)%N]]])/(2*np.pi)

if __name__=='__main__':
    cs=[chern(m) for m in (1,3)]
    assert abs(abs(cs[0])-1)<1e-10 and abs(cs[1])<1e-10
    print(json.dumps(dict(chern=cs,lift=gauge_lift(),cases=[cases(*args) for args in
          ((2,2,1,.6),(2,3,1,.6),(2,2,3,.6),(2,2,1,0))]),indent=2))
