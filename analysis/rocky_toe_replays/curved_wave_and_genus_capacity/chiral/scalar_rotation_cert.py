"""Directed local (s,z) obstruction for a charge-six finite supercell match."""
from native_gap_roundoff import *
from scipy.sparse import csc_matrix
from scipy.linalg import svd,norm
from functools import lru_cache
from fractions import Fraction
q=6
import sys
cases={
  'positive':(Fraction(1,20),.5452892410707004,.008787417189305053),
  'negative':(Fraction(-1,10),.6383577018410325,.016933119282899815),
}
name=sys.argv[1]
t,s0,z0=cases[name]
x0,y0=-1.8305008114425958,-.25837384742226066
alpha=complex(float((1-t*t)/(1+t*t)),float(2*t/(1+t*t)))
L=16
emb=np.array([2*((4*x+u)*16+4*y+v)+spin for x,y in w.xy
        for u,v in [(0,0),(0,1),(0,2),(0,3),(1,0),(1,1)] for spin in (0,1)])
Uplus=np.array([[-1,0],[0,1j],[1j,0],[0,1]],complex)
Uminus=np.array([[1,0],[0,-1j],[1j,0],[0,1]],complex)
pr=lambda M: (Uplus.conj().T@M@Uminus)/2
F=1j*pr(w.Bz).conj().T
assert np.array_equal(F.conj().T@F,np.eye(2))
S=[F@pr(w.g5@Y) for Y in (np.eye(4),w.gamma[0],w.gamma[1])]
assert np.array_equal(S[0],S[0].conj().T)
assert np.array_equal(S[0]@S[0],np.eye(2))
@lru_cache(None)
def rad(t):
    tt=iv.mpf(t)
    def cert(v):
        lo=down(v.a); hi=up(v.b); mid=(lo+hi)/2
        return mid,up(max(mid-lo,hi-mid))
    c,ce=cert(iv.cos(tt)); s,se=cert(iv.sin(tt))
    return c+1j*s,us(ce,se)
def zero():return np.zeros((512,512),complex)
def dataset():
    D,maps,origin_err=make_basis()
    for j in range(0,len(D),2):D[j:j+2,:]=F@D[j:j+2,:]/8
    N=zero(); N[np.ix_(emb,emb)]=D
    missing=np.setdiff1d(np.arange(256),emb[::2]//2)
    for j in missing:N[2*j:2*j+2,2*j:2*j+2]=S[0]
    Np,Nm=zero(),zero()
    for x,y in w.xy:
        for mu,(e,(P0,M0)) in enumerate(zip(w.vol,maps)):
            P,M=F@P0/8,F@M0/8
            a,b=w.ed[e]
            x1,y1=((x+1)%4,y) if mu==0 else (x,(y+1)%4) if mu==1 else (x,y)
            i=emb[12*w.b_lut[x,y]+2*w.bi[a]]
            j=emb[12*w.b_lut[x1,y1]+2*w.bi[b]]
            flux=(-q*y/8 if mu==0 else q*x/2 if mu==1 and y==3 else 0)
            f,_=phase(flux)
            t=x0 if mu==0 and x==3 else y0 if mu==1 and y==3 else 0.
            link=f*rad(t)[0]
            if mu==2:
                Np[i:i+2,j:j+2]+=P*link
                Nm[j:j+2,i:i+2]+=M*link.conjugate()
            else:
                N[i:i+2,j:j+2]+=P*link
                N[j:j+2,i:i+2]+=M*link.conjugate()
    R=np.kron(2*np.eye(256),S[0])
    for x in range(16):
        for y in range(16):
            for mu in (0,1):
                i=2*(16*x+y)
                j=2*(16*((x+1)%16)+y) if mu==0 else 2*(16*x+(y+1)%16)
                flux=-q*y/128 if mu==0 else q*x/8 if y==15 else 0
                f,_=phase(flux)
                t=x0 if mu==0 and x==15 else y0 if mu==1 and y==15 else 0.
                link=f*rad(t)[0]
                block=(-S[0]+S[mu+1])*link/2
                R[i:i+2,j:j+2]+=block
                R[j:j+2,i:i+2]+=block.conj().T
    K=np.kron(np.eye(256),S[0])
    Rp=(np.eye(512)-K)/2; Rm=(-np.eye(512)-K)/2
    # F is exactly a signed Gaussian permutation; origin Schur error scales by 1/8.
    assert np.all(np.sum(np.abs(F)>0,axis=0)==1)
    # Per-row/column at most eight scalar hop entries; each dyadic phase and
    # each bounded interval-radian phase enclosure has error at most 2^-49.
    assert max([phase(-q*y/128)[1] for y in range(16)]
               +[phase(q*x/8)[1] for x in range(16)]
               +[phase(-q*y/8)[1] for y in range(4)]
               +[phase(q*x/2)[1] for x in range(4)]
               +[rad(t)[1] for t in [0.,x0,y0,z0]])<2**-49
    assert max(map(ma,[N,Np,Nm,R,Rp,Rm]))<32
    err=us(up(origin_err/8),2**-33)
    return N,Np,Nm,R,Rp,Rm,err
N,Np,Nm,R,Rp,Rm,err=dataset()
R,Rp,Rm=alpha*R,alpha*Rp,alpha*Rm
# Unit Gaussian phase is exactly rational; coefficient inputs and products
# are enclosed by this additional operator error (512 rows; |entries|<32).
err=us(err,2**-33)
if '--atomized' in __import__('sys').argv:
    # Covers the actual finite-time order-128 native atomization endpoint
    # in the same embedding. Its time-zero change is constant in all three
    # spatial torons and linear in the mixing s, so H2 is unchanged.
    gI=Fraction(7,4); M=21; B=30; order=128
    atom_error=B*B/gI/8*2*((M-gI)/(M+gI))**order
    assert atom_error < Fraction(1,2**23)
    err=us(err,2**-23)
    print('covering actual atomized order',order,'time radius',2*order-1,
          'norm perturbation <',float(atom_error))
z=rad(z0)[0]
Dn=N+z*Np+z.conjugate()*Nm; Dr=R+z*Rp+z.conjugate()*Rm
D=(1-s0)*Dn+s0*Dr
Ds=Dr-Dn
Dz=1j*(z*((1-s0)*Np+s0*Rp)-z.conjugate()*((1-s0)*Nm+s0*Rm))
Q,sv,Vh=svd(D,full_matrices=False,check_finite=False)
V=Vh.conj().T; Qh=Q.conj().T
n=len(D); I=np.eye(n)
for A in (Q,V):
    Ah=A.conj().T
    assert us(opupper(Ah@A-I),um(n,product_error(Ah,A,I,I-Ah@A)))<2**-20
W=1.000002
def transform(A):
    C=Qh@A
    T=C@V
    er=us(um(n,dot_err(C,V)),um(W,n,dot_err(Qh,A)),um(W,W,err))
    return T,er
D1,d1=transform(D)
A1,e1=transform(Ds); A2,e2=transform(Dz)
Lin=np.array([[A1[-1,-1].real,A2[-1,-1].real],[A1[-1,-1].imag,A2[-1,-1].imag]])
li=np.linalg.inv(Lin)
qinv=us(opupper(li),2**-32)
assert us(opupper(np.eye(2)-li@Lin),2**-32)<2**-24
g0=float(2.0**np.floor(np.log2(sv[-2]/2)))
minor=D1[:-1,:-1]
Ii=np.eye(n-1,dtype=complex)
X=la.solve(minor,Ii,check_finite=False)
xn=opupper(X)
eres=us(um(n-1,product_error(minor,X,Ii,Ii-minor@X)),um(d1,xn))
assert eres<1 and down(down(1-eres)/xn)>g0,(eres,xn,sv[-2:])

# For p=(s,z), combine directional second derivatives by triangle
# from the mixed term and z second derivative; s is affine.
H2=um(W,W,us(um(2,us(opupper(Rp-Np),opupper(Rm-Nm),2**-30)),
             max(us(opupper(Np),opupper(Nm)),us(opupper(Rp),opupper(Rm))),2**-29))
L0=us(opupper(A1),opupper(A2),e1,e2)
r=2**-19
L1=us(L0,um(H2,r))
g=down(g0-um(L1,r))
assert g>0
b0=us(max(opupper(D1[-1:,:-1]),opupper(D1[:-1,-1:])),d1)
Lmix=us(max(opupper(A1[-1:,:-1]),opupper(A1[:-1,-1:])),
        max(opupper(A2[-1:,:-1]),opupper(A2[:-1,-1:])),e1,e2,um(H2,r))
b1=us(b0,um(Lmix,r))
eta=us(um(H2,r),um(2,b1,Lmix,up(1/g)),um(b1,b1,L1,up(1/g),up(1/g)),e1,e2)
kappa=us(um(qinv,eta),2**-24)
fzero=us(ma(D1[-1:,-1:]),d1,um(b0,b0,up(1/g0)))
inclusion=us(um(qinv,fzero),um(kappa,r))
assert kappa<1 and inclusion<r,(L0,H2,g,b0,b1,kappa,inclusion,r)
print(name,'phase',alpha,'q=6 fixed x,y',x0,y0,'center s,z',s0,z0)
print('radius',r,'minor floor everywhere',g,'source bound',err)
print('scalar residual bound',fzero,'contraction bound',kappa,'image radius upper',inclusion)
f_boundary=down(down(r-inclusion)/qinv)
g_boundary=down(min(g,f_boundary)/um(W,W,us(1,um(b1,up(1/g))),us(1,um(b1,up(1/g)))))
print('boundary singular gap lower',g_boundary,
      'preserves determinant winding under smaller arbitrary continuous perturbations')
