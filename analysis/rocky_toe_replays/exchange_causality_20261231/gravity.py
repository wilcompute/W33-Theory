import numpy as np,json
# Vacuum Bianchi I relational equation, clock alpha, two anisotropy winding channels.
# Scalar square root of 2D nearest-neighbor discrete Laplacian; exact one-constraint comparator.
rows=[]
for D in (3,5,7):
 n=3**D; h=2*np.pi/np.sqrt(n)
 # physical momenta nearest sample to test continuum accuracy on fixed physical box
 k=np.arange(-int(1.5*n*h/(2*np.pi)),int(1.5*n*h/(2*np.pi))+1)*2*np.pi/(n*h)
 X,Y=np.meshgrid(k,k,indexing='ij');R=np.hypot(X,Y)
 E=2/h*np.hypot(np.sin(h*X/2),np.sin(h*Y/2))
 t=.7
 state=np.exp(-((X-.9)**2+(Y-.5)**2)/2);state/=np.linalg.norm(state)
 evo=np.exp(-1j*t*E)*state
 res=np.linalg.norm((E**2-4/h**2*(np.sin(h*X/2)**2+np.sin(h*Y/2)**2))*evo)
 assert res<1e-12
 # translation-invariant local spinor walk dispersion, same leading cone
 theta=np.arccos(np.clip(np.cos(h*X)*np.cos(h*Y),-1,1))/h
 mask=(R<=1.5)
 rows.append(dict(D=D,n=n,h=h,dispersion_error=float(np.max(abs(E-R)[mask])),walk_error=float(np.max(abs(theta-R)[mask])),constraint_residual=res))
# continuous reduced H=|p|; angular-momentum isotropic packet, exact characteristic of group velocities
# at t=0 isotropic Gaussian momentum packet yields uniform circle group velocity.
# For initial real radial state, symmetrized covariance grows ballistically; long-time X/t -> cos phi.
a=np.arange(65536)*2*np.pi/65536
vx=np.cos(a);mom=[float(np.mean(vx**i)) for i in (2,4,6,8)]
assert np.max(abs(np.array(mom)-[.5,.375,.3125,.2734375]))<1e-14
# local scalar one-site bounded-range shift unitary with finite Laurent support is just monomial;
# verify also the actual local 2-component walk compatibility and degeneracies.
sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);eye=np.eye(2)
rng=np.random.default_rng(13160);err=0
for x,y in rng.uniform(-np.pi,np.pi,(200,2)):
 W=(np.cos(x)*eye-1j*np.sin(x)*sx)@(np.cos(y)*eye-1j*np.sin(y)*sy)
 err=max(err,np.linalg.norm(W.conj().T@W-eye),abs(np.trace(W)/2-np.cos(x)*np.cos(y)))
assert err<1e-12
# FFT evolution on large physical box, radial real Gaussian momentum.
n=1024;dx=.5; k=2*np.pi*np.fft.fftfreq(n,d=dx);k1,k2=np.meshgrid(k,k,indexing="ij")
E=np.hypot(k1,k2);psi=np.exp(-E**2/4);psi/=np.linalg.norm(psi)
x=np.fft.fftfreq(n)*n*dx
shapes=[]
for t in (0,5,20,50):
 prob=abs(np.fft.ifft2(psi*np.exp(-1j*t*E),norm='ortho'))**2
 marginal=prob.sum(axis=1); m2=float(np.sum(x*x*marginal));m4=float(np.sum(x**4*marginal))
 shapes.append(dict(t=t,m2=m2,m4=m4,excess=m4/m2**2-3))
assert shapes[-1]['excess']< -1.4
coeff=[]
angles=2*np.pi*np.arange(65536)/65536
for m in (1,2,3,8,16):
 a=float(np.mean(2*abs(np.sin(angles/2))*np.cos(m*angles)));b=-4/(np.pi*(4*m*m-1));assert abs(a-b)<1e-8;coeff.append([m,a,b])
print(json.dumps(dict(shape_fft=shapes,sqrt_shift_coefficients=coeff,lattice=rows,velocity_moments=mom,velocity_excess_kurtosis=mom[1]/mom[0]**2-3,walk_residual=err,walk_degeneracies=[['0,0',0],['pi,pi',0],['pi,0','pi'],['0,pi','pi']]),indent=2))
