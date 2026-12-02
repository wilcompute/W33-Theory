"""Native seam winding via exact finite-rank stabilization, quadrature (not certified integers).
Run at repository root with baseline native dependencies."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
import sys,subprocess,json,itertools
import numpy as np
from scipy.linalg import eigh,svdvals
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/'analysis'))
BASE='2c8a226249afc0228aacc9fe287b809311ec8fee'
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
ed,vol,J,*_=construction();vol=np.asarray(vol,int);g,g5=clifford()
for mod in list(sys.modules.values()):
    f=getattr(mod,'__file__',None)
    if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):
        p=Path(f).relative_to(ROOT).as_posix()
        assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip(),p
p='data/w33_pass11956_local_electric_metric.json'
assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip()


# Full Cartan chiral determinant curvature, via analytic spectral derivatives.
from itertools import combinations
rng=np.random.default_rng(48312)
weights=np.r_[-np.eye(5),[np.eye(5)[a]+np.eye(5)[b] for a,b in combinations(range(5),2)]]
# Three primitive cocharacters covering all five coordinates (partition3+2)
C=np.array([[1,0,0,0,-1],[0,1,0,-1,0],[0,0,1,-1,0]])
q=(weights@C.T).astype(int)
assert not all(any(np.array_equal(-w,v) for v in q) for w in q)
# Random compact link coordinates in each Cartan direction.
S=np.array([g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))) for e in range(len(ed))])
T=g5@(-np.eye(4)+g[3])/2
rng=np.random.default_rng(22026)
A=rng.normal(size=(len(ed)+80,3));A/=np.max(abs(A))
# Spatial- and temporal-link tangent directions with all five coordinates.
v=rng.normal(size=A.shape);w=rng.normal(size=A.shape)
v/=np.max(abs(v));w/=np.max(abs(w))
def kernel(a,b,c):
    phase=np.exp(1j*(a@c));dv=b@c;dw=(w@c)
    H=np.kron(np.eye(80),39.5*g5).astype(complex);X=np.zeros_like(H);Y=X.copy()
    for e,(i,j) in enumerate(ed):
        k=slice(4*i,4*i+4);l=slice(4*j,4*j+4);M=S[e]*phase[e]
        for R,F in [(H,M),(X,1j*dv[e]*M),(Y,1j*dw[e]*M)]:R[k,l]+=F;R[l,k]+=F.conj().T
    for i in range(80):
        e=len(ed)+i;k=slice(4*i,4*i+4);M=T*phase[e]
        for R,F in [(H,M),(X,1j*dv[e]*M),(Y,1j*dw[e]*M)]:R[k,k]+=F+F.conj().T
    return H,X,Y
def evalcur(a,c):
    H,X,Y=kernel(a,v,c);ev,U=eigh(H,check_finite=False);p=ev>0
    ep=ev[p];em=ev[~p];Up=U[:,p];Um=U[:,~p]
    dx=(Um.conj().T@X@Up)/(ep[None,:]-em[:,None]);dy=(Um.conj().T@Y@Up)/(ep[None,:]-em[:,None])
    # F=-i Tr P[dP,dP]=2 Im Tr dx^*dy
    return float(2*np.imag(np.vdot(dx,dy))),float(min(abs(ev))),int(sum(p))

# Finite-dimensional radial measure primitive about a nonzero chiral background.
# Parameter square [0,h]^2, exact gap bound using actual site row sums.
h=.002;a0=.3*A
def rowbound(c):
    vq=np.abs(v@c);wq=np.abs(w@c);out=np.zeros(80)
    for e,(i,j) in enumerate(ed):
        val=np.linalg.norm(S[e],2)*(vq[e]+wq[e]);out[i]+=val;out[j]+=val
    out+=2*np.linalg.norm(T,2)*(vq[len(ed):]+wq[len(ed):])
    return float(h*max(out))
basevals=[evalcur(a0,c) for c in q]
lower=min(x[1]-rowbound(c) for x,c in zip(basevals,q))
assert lower>0
def f(x,y):return sum(evalcur(a0+x*v+y*w,c)[0] for c in q)
# Radial connection A=(-y,x) integral_0^1 s F(sx,sy) ds.
from numpy.polynomial.legendre import leggauss
def quad(n):
    a,b=leggauss(n);return (a+1)/2,b/2
def square_flux(n):
    a,b=quad(n);return h*h*sum(b[i]*b[j]*f(h*x,h*y) for i,x in enumerate(a) for j,y in enumerate(a))
# Exact determinant-overlap holonomy (discrete polygon); each charge independent.
def hol(n):
    coords=[(h*i/n,0) for i in range(n)]+[(h,h*i/n) for i in range(n)]+[(h*(1-i/n),h) for i in range(n)]+[(0,h*(1-i/n)) for i in range(n)]
    total=0.;over=1.
    for c in q:
        frames=[]
        for x,y in coords:
            H,_,_=kernel(a0+x*v+y*w,v,c);ev,U=eigh(H,check_finite=False);frames.append(U[:,ev>0])
        phase=1+0j
        for i in range(len(frames)):
            O=frames[i].conj().T@frames[(i+1)%len(frames)];phase*=np.linalg.slogdet(O)[0]
            # lower bound on overlap from projector derivative, skip SVD
        total+=np.angle(phase)
    return float(total)
flux=square_flux(2)
a,b=quad(2)
# Integrate radial potential along right and top boundaries; others vanish.
radial=h*h*sum(b[i]*b[j]*a[j]*(f(a[j]*h,a[j]*a[i]*h)+f(a[j]*a[i]*h,a[j]*h)) for i in range(2) for j in range(2))
rows=[]
for n in (1,2,4):
    ph=hol(n);row=dict(edge_segments=n,phase=ph,flux=flux,abs_difference=abs(ph-flux));rows.append(row);print('RADIAL',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(h=h,uniform_gap_lower=lower,flux=flux,radial_line_integral=radial,rows=rows,scope='Finite star-shaped Cartan patch radial homotopy connection. Numerical quadrature and polygon overlap, not a gauge-local measure current or full nonabelian refinement.')),flush=True)
