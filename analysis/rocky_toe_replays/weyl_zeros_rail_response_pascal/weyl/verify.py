import json
import numpy as np

I2=np.eye(2); I4=np.eye(4)
x=np.array([[0,1],[1,0]]); y=np.array([[0,-1j],[1j,0]]); z=np.diag([1,-1])
eta=.25; M=1.25; v=1.6; lam=1.4; Om=.7; g=.3
f=np.sqrt([eta,1-eta]); pf=np.outer(f,f)
Hf=np.kron(I2,pf); L=np.kron(I2,f[:,None])*lam/np.sqrt(2)
S=np.kron(I2,np.array([[1.],[0.]]))
zero=np.zeros((2,2))
def H(k):
    a,b,c=k
    return M*np.kron(z,np.diag([0,1]))+np.kron(v*np.sin(a)*x+v*np.sin(b)*y+(-np.cos(c)+2-np.cos(a)-np.cos(b))*z,pf)
def reg(h):
    return np.block([[h,L,L],[L.T,Om*I2,zero],[L.T,zero,-Om*I2]])
def sing(h):
    return np.block([[h,g*I4],[g*I4,-h]])
k0=np.array([0,0,np.pi/2]); h=H(k0)
ss=[]
for w in [1e-2,1e-3,1e-4,1e-5]:
    r=[(1j*w*np.trace(S.T @ np.linalg.inv(1j*w*np.eye(8)-m)[:4,:4] @ S)/2).real for m in (reg(h),sing(h))]
    ss.append([w,*r,r[1]/w**2])
assert abs(ss[-1][1]-.5)<1e-8 and abs(ss[-1][3]-1/g**2)<1e-7
slopes=[]
for j in range(3):
    step=np.eye(3)[j]*1e-5
    slopes.append(np.min(np.abs(np.linalg.eigvalsh(reg(H(k0+step)))))/1e-5)
assert np.allclose(slopes,[.2,.2,.125],atol=1e-5)
gap=10
err=0
for a in np.linspace(-np.pi,np.pi,12,endpoint=False):
    for b in np.linspace(-np.pi,np.pi,12,endpoint=False):
        for c in np.linspace(-np.pi,np.pi,12,endpoint=False):
            h=H((a,b,c)); k=sing(h)
            gap=min(gap,np.min(np.abs(np.linalg.eigvalsh(k))))
            zz=.17j
            err=max(err,np.max(np.abs(np.linalg.inv(zz*np.eye(8)-k)[:4,:4]-(zz*I4+h)@np.linalg.inv((zz**2-g**2)*I4-h@h))))
assert gap>g-1e-12 and err<1e-12
print(json.dumps(dict(reg_pole_and_zero_diagnostic=ss,regular_slopes=slopes,half_gap=gap,green_residual=err),indent=2))

