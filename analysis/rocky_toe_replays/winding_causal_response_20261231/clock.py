"""Exact spectrum compensation, clock-stage backreaction, and quantum rotor geometric phase."""
import math,itertools as it,json
import numpy as np
from scipy.linalg import expm,eigh,eigvalsh
phi=(1+math.sqrt(5))/2
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
kron=lambda a,b,c:np.kron(np.kron(a,b),c)
a,b=1.,phi;S=a*a+b*b;P=a*b;theta_max=math.acos(2*P/S)
def compensate(theta):
 disc=S*S-4*(P/math.cos(theta))**2
 if disc < -1e-12:return None
 d=math.sqrt(max(0.,disc));A=math.sqrt((S-d)/2);B=math.sqrt((S+d)/2)
 return A,B,(B*B-A*A)/(b*b-a*a)
def expct(v,O):return float(np.vdot(v,O@v).real)
rng=np.random.default_rng(43117)
spectra=[];checks=0;maxerr=0
for theta in [0.,.05,.2,.35,.44,theta_max,-.25]:
 A,B,d=compensate(theta);c=math.cos(theta);s=math.sin(theta)
 assert abs(d*d-(1-4*math.tan(theta)**2))<1e-12
 H=A*kron(X,I,X)+B*kron(I,X,c*X+s*Z)
 eig=eigvalsh(H);expected=np.sort(np.repeat([a+b,a-b,-a+b,-a-b],2))
 assert np.max(abs(eig-expected))<1e-12
 Rplus=a+b;Rminus=b-a
 for t in [0.,.12,.47,1.13,math.pi/(2*a),math.pi/(2*b),2.,5.]:
  E=expm(-1j*t*H);ca=math.cos(2*a*t);cb=math.cos(2*b*t)
  for _ in range(5):
   m=rng.normal(size=2)+1j*rng.normal(size=2);m/=np.linalg.norm(m)
   v=E@np.kron([1,0,0,0],m)
   za=expct(v,kron(Z,I,I));zb=expct(v,kron(I,Z,I));pair=expct(v,kron(Z,Z,I))
   orient=expct(v,kron(Y,X,I));orient2=expct(v,kron(X,Y,I))
   fy=2*A*B*s*math.sin(Rplus*t)*math.sin(Rminus*t)/(Rplus*Rminus)*expct(m,Y)
   want=[((1+d)*ca+(1-d)*cb)/2,((1-d)*ca+(1+d)*cb)/2,ca*cb,fy,-fy]
   got=[za,zb,pair,orient,orient2];err=np.max(abs(np.array(want)-got))
   assert err<1e-12
   assert abs(pair-za*zb+math.tan(theta)**2*(ca-cb)**2)<1e-12
   maxerr=max(maxerr,float(err));checks+=1
 t=math.pi/(2*a);event_error=(1-d)*(1+math.cos(math.pi*b/a))/4
 spectra.append(dict(theta=theta,A=A,B=B,d=d,raw_gate_commutator_norm=2*abs(s),max_native_spectral_residual=float(np.max(abs(eig-expected))),slow_native_event_failure=event_error))
assert compensate(theta_max+.001) is None
# Rotor Hamiltonian in original periodic Fourier modes |m, spin>.
# Conserved q=m+Z/2. q block basis |q-1/2,up>, |q+1/2,down>.
def fourier_rotor(A,B,theta,ss,tt,mmax,M):
 modes=list(range(-mmax,mmax+1));idx={(m,z):2*i+z for i,m in enumerate(modes) for z in [0,1]}
 H=np.zeros((2*len(modes),)*2,complex)
 for m in modes:
  for z in [0,1]:H[idx[m,z],idx[m,z]]=m*m/(2*M)+(A*ss+B*tt*math.cos(theta))*(1-2*z)
  if m+1 in modes:
   i,j=idx[m,0],idx[m+1,1];H[i,j]=H[j,i]=B*tt*math.sin(theta)
 return H,idx
rotor=[];rotcheck=0;maxrot=0
for theta in [.1,.25,.4,theta_max]:
 A,B,d=compensate(theta)
 for ss,tt in it.product([-1,1],repeat=2):
  z=A*ss+B*tt*math.cos(theta);x=B*tt*math.sin(theta);R=math.hypot(z,x);cc=z/R
  # Berry holonomy independent numerical link product around actual eigenvector loop;
  # product of <u_{j+1}|u_j> yields e^(i gamma).
  berry=[]
  for band in [0,1]:
   vecs=[]
   for az in np.linspace(0,2*math.pi,2001,endpoint=False):
    h=z*Z+x*(math.cos(az)*X+math.sin(az)*Y)
    vecs.append(eigh(h)[1][:,band])
   vprod=1+0j
   for p,q in zip(vecs,np.roll(vecs,-1,axis=0)):
    c0=np.vdot(q,p);vprod*=c0/abs(c0)
   gamma=(1 if band==0 else -1)*math.pi*(1-cc)
   assert abs(vprod-np.exp(1j*gamma))<1e-5
   berry.append(float(np.angle(vprod)))
  for inertia in [1.,4.,16.,64.]:
   H,idx=fourier_rotor(A,B,theta,ss,tt,6,inertia)
   # Actual finite Fourier rotor: all interior q sectors exactly invariant.
   for q in [-4.5,-1.5,.5,2.5,4.5]:
    ids=[idx[(int(q-.5),0)],idx[(int(q+.5),1)]]
    mask=np.ones(len(H),bool);mask[ids]=False
    assert np.max(abs(H[np.ix_(ids,np.flatnonzero(mask))]))==0
    ev=eigvalsh(H[np.ix_(ids,ids)])
    base=(q*q+.25)/(2*inertia);dR=math.hypot(z-q/(2*inertia),x)
    expected=np.array([base-dR,base+dR]);err=np.max(abs(ev-expected));assert err<1e-12;maxrot=max(maxrot,float(err))
    # Large I first-order adiabatic band energies incl geometric scalar.
    adiab=np.array([-R+(q+cc/2)**2/(2*inertia)+(1-cc*cc)/(8*inertia),R+(q-cc/2)**2/(2*inertia)+(1-cc*cc)/(8*inertia)])
    # crude Taylor bound from sqrt expansion away from small R singularity
    if abs(q/(2*inertia))<R/2:assert np.max(abs(ev-adiab))<=2*(q/(2*inertia))**2/R+1e-12
    rotcheck+=1
  rotor.append(dict(theta=theta,s=ss,t=tt,R=R,cos_chi=cc,berry_numeric=berry))
# Exact first-order redshift mismatch for compensated clocks at q=3/2.
shift=[]
for theta in [.1,.25,.4,theta_max]:
 A,B,d=compensate(theta);c=math.cos(theta);q=1.5
 rp0=a+b;rm0=b-a;zp=A+B*c;zm=A-B*c
 da=-q/4*(zp/rp0-zm/rm0);db=-q/4*(zp/rp0+zm/rm0)
 mismatch=da/a-db/b
 if abs(theta-theta_max)<1e-10:assert abs(mismatch)<1e-12
 else:assert abs(mismatch)>1e-6
 vals=[]
 for inertia in [10.,100.,1000.,10000.]:
  rp=math.hypot(zp-q/(2*inertia),B*math.sin(theta));rm=math.hypot(zm-q/(2*inertia),B*math.sin(theta))
  aa=(rp-rm)/2;bb=(rp+rm)/2
  vals.append(float(inertia*((aa-a)/a-(bb-b)/b)))
 assert abs(vals[-1]-mismatch)<1e-3
 shift.append(dict(theta=theta,first_order_fractional_mismatch=mismatch,finite_inertia_scaled_mismatch=vals))
print(json.dumps(dict(phi=phi,max_compensable_turn_radians=theta_max,max_compensable_turn_degrees=theta_max*180/math.pi,static_spectra=spectra,clock_population_and_orientation_checks=checks,max_clock_formula_residual=maxerr,rotor_exact_blocks=rotcheck,max_rotor_energy_residual=maxrot,rotor_berry=rotor,rotor_frequency_mismatch=shift),indent=2))
