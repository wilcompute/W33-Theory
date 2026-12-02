"""Periodic neutral unit point mass pair. Solve metric via separate full-grid FFT."""
import numpy as np
for n in (16,32,64):
    rho=np.zeros((n,)*3); rho[(0,0,0)]=1; rho[(n//2,n//2,n//2)]=-1
    s=4*np.sin(np.pi*np.fft.fftfreq(n))**2
    r=s[:,None,None]+s[None,:,None]+s[None,None,:]
    x=np.fft.fftn(rho); hhat=np.zeros_like(x); hhat[r>0]=x[r>0]/(2*r[r>0])
    h=np.fft.ifftn(hhat).real
    lap=sum(np.roll(h,1,axis=i)+np.roll(h,-1,axis=i)-2*h for i in range(3))
    e=float(np.max(abs(lap+rho/2)))
    print(n, "max site residual",e, "h00(first neighbor)",h[1,0,0], "nonzero-mode pole ratio",float((r[1,0,0]*hhat[1,0,0]/x[1,0,0]).real))
    assert e<1e-12
