import numpy as np,json
from scipy.optimize import least_squares
D=np.array([20*np.pi-47.5402081369316,46-30.90744474173924,45-30.119281475631592])
T=np.array([[26/3,6,4],[8/3,0,1],[1/3,3,2],[10/3,0,2],[1,1,0],[2,0,0]]).T
def masses(x):
 A,B=np.exp(x[:2]);rho=np.tanh(x[2]);C=rho*np.sqrt(A*B)
 m2=np.array([4*A/9,16*A/9,A/9+B+2*C/3,A/9+B-2*C/3,A+B-2*C,A+B+2*C])
 return np.sqrt(np.maximum(m2,1e-300))
def shifts(x):return T@(1-21*np.log(masses(x)))/(12*np.pi)
def resid(x):return shifts(x)-D
rng=np.random.default_rng(123);res=[]
for _ in range(64):
 z=least_squares(resid,rng.uniform([-14,-14,-4],[8,8,4]),bounds=([-60,-60,-15],[60,60,15]),max_nfev=400,ftol=1e-12,xtol=1e-12,gtol=1e-12)
 res.append((np.linalg.norm(z.fun),z.x.tolist()))
best=min(res,key=lambda x:x[0]);x=best[1];m=masses(x)
print(json.dumps(dict(residual_norm=float(best[0]),fit_displacements=m.tolist(),residuals=resid(x).tolist(),parameters=x,ratio_squares=float((m[4]**2+m[5]**2)/(m[2]**2+m[3]**2)),sharp_independent_ratio_squares=40.85510921**4,bounds="numerical multistart comparator only"),indent=2))
