import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
rows=[]
for L in [16,32,64,128]:
 k=2*np.pi*np.arange(L)/L;r=4*np.sin(k/2)**2
 R=r[:,None,None]+r[None,:,None]+r[None,None,:];inv=np.zeros_like(R);np.divide(1,R,out=inv,where=R>0)
 # Frobenius minimum norm h=(I-qq^T/r)*rho/(2r).
 mono=float(np.sum(inv**2)/(2*L**3));dip=float(np.sum(r[:,None,None]*inv**2)/(2*L**3));quad=float(np.sum((r[:,None,None]**2)*inv**2)/(2*L**3))
 # Scalar energy after imposing constraint; subtract uniform compensation.
 energy=float(-np.sum(inv)/(4*L**3))
 # Nonlocal dressing overlap with a translated source, normalized scalar contraction.
 overlap=np.fft.ifftn(inv**2/2).real
 rows.append(dict(L=L,monopole_norm_squared=mono,monopole_norm_squared_over_L=mono/L,dipole_norm_squared=dip,quadrupole_norm_squared=quad,energy=energy,overlap_distance_4=float(overlap[4,0,0]),overlap_distance_L_over4=float(overlap[L//4,0,0])))
# Exact integer compact line dressing with compensation at two boundary points.
# C=sum_i x_i (sum_{j!=i} H_j) h_ii + offdiag; H_j=2-x_j-x_j^-1.
# h_ii=x_i^-1 s_i f, s=(-1,1,1) => C h=2 H_x f.
# f triangle with height N, then H_x f=2delta_0-delta_-N-delta_N.
lines=[]
for N in [2,4,8,16,32]:
 f={j:N-abs(j) for j in range(-N+1,N)}
 out={j:2*f.get(j,0)-f.get(j-1,0)-f.get(j+1,0) for j in range(-N,N+1)}
 assert all(out[j]==(2 if j==0 else -1 if abs(j)==N else 0) for j in out)
 # source 4delta_0-2delta_+-N, unscaled metric norm 3 sum f².
 norm=3*sum(v*v for v in f.values());assert norm==N*(2*N*N+1)
 lines.append(dict(N=N,support_tensor_entries=3*len(f),norm_squared=norm,source={str(j):2*v for j,v in out.items() if v}))
print('RESULT '+json.dumps(dict(rows=rows,lines=lines,scope='Exact compact boundary-compensated scalar sources; Fourier minimum-norm real dressings on periodic neutralized lattice. Norm divergence is gauge-invariant minimum in supplied Frobenius metric, not quantum energy or commutator of full gravitational dressings.')),flush=True)
