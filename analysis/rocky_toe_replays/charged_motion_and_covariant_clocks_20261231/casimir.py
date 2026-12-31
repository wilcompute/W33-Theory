"""Finite continuum Casimir shape stress on actual Csaszar×circle periods."""
import numpy as np,json,itertools
from scipy.linalg import eigh,expm
from scipy.special import kv,zeta
from scipy.optimize import brentq
from scipy.integrate import quad
G=np.array([[1.,-.5,0],[-.5,1.,0],[0,0,1.]])
vals,R=eigh(G);sqrtG=(R*np.sqrt(vals))@R.T
B=sqrtG@np.array([[-2,1,0],[1,3,0],[0,0,3]])
V=abs(np.linalg.det(B))
assert abs(V-21*np.sqrt(3)/2)<1e-12
H=[np.diag([1.,-1.,0.])/np.sqrt(2),np.diag([-1.,-1.,2.])/np.sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
 a=np.zeros((3,3));a[i,j]=a[j,i]=1/np.sqrt(2);H.append(a)
H=np.array(H);Q=np.array([[2*(a@b+b@a) for b in H] for a in H])
def grid(N):
 n=np.indices((2*N+1,)*3).reshape(3,-1).T-N
 return n[np.any(n,axis=1)]
ns=grid(15); const=V/(4*np.pi*np.pi)
def moments(shape,m,theta=(0,0,0),N=None,full=True):
 n=ns if N is None else grid(N);w=n@shape.T;r2=np.sum(w*w,axis=1);r=np.sqrt(r2);z=m*r
 # f(r²)=m² K_2(mr)/r², derivative recursion
 f=m*m*kv(2,z)/r2; fp=-m**3*kv(3,z)/(2*r**3); fpp=m**4*kv(4,z)/(4*r**4)
 phase=np.cos(2*np.pi*(n@np.asarray(theta)))
 energy=-const*np.dot(phase,f)
 if not full:return float(energy)
 D=2*np.einsum('ni,aij,nj->na',w,H,w); E=np.einsum('ni,abij,nj->nab',w,Q,w)
 g=-const*np.einsum('n,na->a',phase*fp,D)
 Hess=-const*(np.einsum('n,na,nb->ab',phase*fpp,D,D)+np.einsum('n,nab->ab',phase*fp,E))
 tr=-const*np.dot(phase,2/3*(m**4*kv(2,z)+m**3/r*kv(3,z)))
 assert abs(np.trace(Hess)-tr)<1e-9
 return float(energy),g,Hess,float(tr)
def axial(t):
 return expm(H[1]*t)@B
def tail(shape,m,N):
 # shell ||n||∞=j has 24j²+2 points; r>=smin*j.
 # K_nu(z)<= e^-z sqrt(pi/(2z)) exp(nu²/(2z)) from cosh(t)>=1+t²/2.
 sig=np.linalg.svd(shape,compute_uv=False)[-1]
 def bound(j):
  r=sig*j;z=m*r
  return (24*j*j+2)*m*m/r**2*np.exp(-z+2/z)*np.sqrt(np.pi/(2*z))*const
 # monotonic j≥N+1 (prefactor polynomial rational decreases)
 return float(bound(N+1)+quad(bound,N+1,np.inf,epsabs=1e-16)[0])
def tail_hessian(shape,m,N):
 sig=np.linalg.svd(shape,compute_uv=False)[-1]; assert m*sig*(N+1)>1.5
 def KB(nu,z):return np.exp(-z+nu*nu/(2*z))*np.sqrt(np.pi/(2*z))
 def bd(j):
  r=sig*j;z=m*r
  return (24*j*j+2)*(m**4*KB(4,z)+2*m**3/r*KB(3,z))*const
 return float(5*(bd(N+1)+quad(bd,N+1,np.inf,epsabs=1e-16)[0]))
def collapse():
    # A primitive character-trivial direction exists for every ternary sector.
    sph=np.indices((301,17,17)).reshape(3,-1).T-np.array([150,8,8])
    sph=sph[np.any(sph,axis=1)]; rows=[]
    basis=np.eye(3,dtype=int)
    for a in itertools.product(range(3),repeat=3):
        n=next(np.array(z) for z in itertools.product((-1,0,1),repeat=3)
               if any(z) and np.dot(a,z)%3==0)
        # This n has a ±1 entry, so extend with two coordinate vectors.
        U=next(np.column_stack([n,b,c]) for b,c in itertools.combinations(basis,2)
               if abs(round(np.linalg.det(np.column_stack([n,b,c]))))==1)
        vv=B@n;norm=np.linalg.norm(vv);d=vv/norm;P=np.outer(d,d)
        Pphase=np.cos(2*np.pi*(sph@U.T@np.array(a))/3)
        assert np.dot(a,n)%3==0
        for l in (.5,.25,.125):
            S=l*P+(np.eye(3)-P)/np.sqrt(l);shape=S@B@U
            assert abs(abs(np.linalg.det(shape))-V)<1e-9
            w=sph@shape.T;r=np.linalg.norm(w,axis=1);m=.7
            e=-const*np.dot(Pphase,m*m*kv(2,m*r)/(r*r))
            leading=-V*zeta(4)/(np.pi**2*(l*norm)**4)
            rows.append(dict(twist=a,primitive=n.tolist(),scale=l,energy=float(e),massless_parallel_leading=float(leading),ratio=float(e/leading)))
    return rows
def scale_stress():
    rows=[]
    for m in (.3,.7,1.,2.):
        r=np.linalg.norm(ns@B.T,axis=1)
        f=m*m*kv(2,m*r)/r**2; dm=-m*m*kv(1,m*r)/r
        E=-const*sum(f); Em=-const*sum(dm)
        pressure=(E-m*Em)/(3*V); w=pressure/(E/V)
        assert w>1/3
        eps=1e-4
        # a-scaling changes volume and mass; E(aB,m)=E(B,am)/a.
        def escale(a):return moments(B,a*m,full=False)/a
        pfd=-(escale(1+eps)-escale(1-eps))/(6*V*eps)
        assert abs(pfd-pressure)<1e-7
        rows.append(dict(m=m,energy=E,pressure=pressure,w=w,finite_pressure=pfd))
    # Summing 27 ternary twist sectors is the Bloch cover spectrum.
    m=.7;n=ns
    W=np.array([np.cos(2*np.pi*(n@np.array(a))/3) for a in itertools.product(range(3),repeat=3)])
    mask=np.all(n%3==0,axis=1);assert max(abs(W.sum(axis=0)-27*mask))<1e-10
    r=np.linalg.norm(n@B.T,axis=1);f=m*m*kv(2,m*r)/r**2
    twist_sum=-const*np.dot(W.sum(0),f)
    cover_energy=27*moments(3*B,m,N=5,full=False)
    assert abs(twist_sum-cover_energy)<1e-10
    return dict(rows=rows,cover=dict(m=m,twist_sum=float(twist_sum),cover_energy=float(cover_energy),trivial_sector=moments(B,m,full=False),volume_ratio=27))
def comparison():
    # Three cubic Bravais classes at fixed native volume.
    shapes={'cubic':np.eye(3),'fcc':np.array([[0,1,1],[1,0,1],[1,1,0.]]),'bcc':np.array([[-1,1,1],[1,-1,1],[1,1,-1.]])}
    out=[]
    for name,C0 in shapes.items():
        C0=C0*(V/abs(np.linalg.det(C0)))**(1/3)
        for mass in (.7,1.,2.):
            E,g,H,t=moments(C0,mass)
            assert np.linalg.norm(g)<1e-7
            out.append(dict(shape=name,mass=mass,periodic_fermionic_energy=-E,fermion_shape_eigenvalues=eigh(-H,eigvals_only=True).tolist(),hessian_tail=tail_hessian(C0,mass,15)))
        E1,g1,H1,_=moments(C0,.7);E2,g2,H2,_=moments(C0,2.)
        out.append(dict(shape=name,masses=[.7,2.],equal_count_light_fermion_heavy_boson_energy=E2-E1,shape_eigenvalues=eigh(H2-H1,eigvals_only=True).tolist()))
    return out
def main():
 rows=[]
 for m in (.7,1.,2.):
  t0=brentq(lambda t:moments(axial(t),m)[1][1],-.25,.25,xtol=1e-12)
  for t in (-.8,0.,t0,.8):
   shape=axial(t);e,g,h,tr=moments(shape,m);ev=eigh(h,eigvals_only=True);bb=tail(shape,m,15)
   e12=moments(shape,m,N=12,full=False);b12=tail(shape,m,12)
   assert abs(e12-e)<=b12+bb+1e-12
   assert tr<0
   rows.append(dict(m=m,t=t,stationary=abs(t-t0)<1e-9,energy=e,gradient=g.tolist(),hessian=h.tolist(),eigenvalues=ev.tolist(),trace=tr,tail_energy_bound=bb,hessian_operator_tail_bound=tail_hessian(shape,m,15),N12_difference=abs(e12-e)))
  assert np.linalg.norm(moments(axial(t0),m)[1])<1e-9
 # At actual original metric, assess all 27 supplied ternary holonomy backgrounds.
 twists=[]
 for a in itertools.product(range(3),repeat=3):
  theta=np.array(a)/3;e,g,h,tr=moments(B,.7,theta)
  twists.append(dict(twist=a,energy=e,gradient=g.tolist(),trace=tr,eigenvalues=eigh(h,eigvals_only=True).tolist()))
 assert min(twists,key=lambda r:r['energy'])['twist']==(0,0,0)
 # independent proper-time integral for four single windings.
 integrals=[]
 for w in [B[:,0],B[:,1],B[:,2],B[:,0]+B[:,1]]:
  rr=w@w;m=.7;num=-V/(32*np.pi**2)*quad(lambda s:np.exp(-m*m*s-rr/(4*s))/s**3,0,np.inf,epsabs=1e-12)[0]
  ref=-const*m*m*kv(2,m*np.sqrt(rr))/rr
  assert abs(num-ref)<1e-10
  integrals.append(dict(norm2=float(rr),integral=num,bessel=ref))
 # independent finite difference Hessian at seed.
 e,g,h,tr=moments(B,.7);eps=1e-3;fd=[]
 for a in range(5):
  ep=moments(expm(eps*H[a])@B,.7,full=False);em=moments(expm(-eps*H[a])@B,.7,full=False)
  est=(ep+em-2*e)/eps**2
  assert abs(est-h[a,a])<1e-5
  fd.append(dict(direction=a,analytic=float(h[a,a]),finite=float(est)))
 return dict(period_gram=(B.T@B).tolist(),volume=V,rows=rows,twists=twists,proper_time=integrals,finite_hessian=fd,collapse=collapse(),fermionic_comparison=comparison(),scale_stress=scale_stress())
if __name__=='__main__':print(json.dumps(main(),indent=2))
