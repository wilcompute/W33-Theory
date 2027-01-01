"""Ternary calibrated cubic Fano conference clock; self-contained.
Python NumPy/SciPy/SymPy. Replay python fano_clock.py > fano_clock.json.
"""
import itertools,math,json
from collections import Counter,defaultdict
import numpy as np
import sympy as sp
from scipy.optimize import linprog

# Frozen exact cubicConference.phaseMatrix, prior history_law_20270101/fano/fano.json
phase=[[-1,0,1,1,0,0,0,2],[0,-1,1,0,1,0,1,1],[1,1,-1,1,0,2,1,1],[1,0,1,-1,1,2,2,0],
       [0,1,0,1,-1,0,2,0],[0,0,2,2,0,-1,2,1],[0,1,1,2,2,2,-1,2],[2,1,1,0,0,1,2,-1]]
p=np.array(phase);omega=np.exp(2j*np.pi/3)
M=np.where(p<0,0,omega**p)
I=np.eye(8);U=M/math.sqrt(7)
assert np.max(abs(M@M.conj().T-7*I))<1e-12 and np.max(abs(M-M.T))<1e-12
# realification of complex linear vs conjugate-linear maps
def realify(A):return np.block([[A.real,-A.imag],[A.imag,A.real]])
def anti(A):return np.block([[A.real,A.imag],[A.imag,-A.real]])
R=anti(U);J=realify(1j*np.eye(8));Z=-1j*J
assert np.max(abs(R@R-np.eye(16)))<1e-12 and np.max(abs(R@J+J@R))<1e-12
prof=np.array(phase)
# Exact real integer Gram charpoly in Z[omega], using pair representation a+bw, w^2=-1-w.
def ring(A,B):
 a,b=A;c,d=B
 ac=a@c;bd=b@d
 return ac-bd,a@d+b@c-bd
def adj(A):
 a,b=A;return (a-b).T,-b.T
def ringmat(S):
 s=p[np.ix_(S,S)]
 a=(s==0).astype(np.int64)-(s==2).astype(np.int64)
 b=(s==1).astype(np.int64)-(s==2).astype(np.int64)
 return a,b
def characteristic(A):
 a,b=A;n=len(a);B=(np.eye(n,dtype=np.int64),np.zeros((n,n),np.int64))
 tr=[]
 for k in range(1,n+1):
  B=ring(B,A);r,s=np.trace(B[0]),np.trace(B[1]);assert s==0
  tr.append(int(r))
 # elementary symmetric coefficients using Newton, exact integer division
 c=[1]
 for k in range(1,n+1):
  s=sum(c[k-j]*tr[j-1]for j in range(1,k+1));assert s%k==0
  c.append(-s//k)
 return tuple(c)
def psl_perms():
 # projective coordinates for native chart dictionary
 coord=[7,0,1,4,5,6,2,3];inv={x:i for i,x in enumerate(coord)};out=set()
 for a,b,c,d in itertools.product(range(7),repeat=4):
  if (a*d-b*c)%7!=1:continue
  f=[]
  for x in coord:
   if x==7:y=7 if c==0 else a*pow(c,-1,7)%7
   else:y=7 if (c*x+d)%7==0 else (a*x+b)*pow((c*x+d)%7,-1,7)%7
   f.append(inv[y])
  out.add(tuple(f))
 assert len(out)==168
 return sorted(out)
def phase_expected(vals,theta,kind):
 # On paired CS planes, overlap 0 and 1 use endpoint multiplicities, avoid double-counted common space.
 z=[];common=0
 for lam in vals:
  if lam>7-1e-8:
   common+=1
   z.append(1. if kind=='single' else np.exp(2j*theta))
  else:
   c2=0. if abs(lam)<1e-8 else max(0,min(1,lam/7))
   if kind=='single':
    beta=2*math.asin(math.sqrt(1-c2)*math.sin(theta/2))
    z.extend([np.exp(1j*beta),np.exp(-1j*beta)])
   else:
    beta=2*math.asin(math.sqrt(c2)*math.sin(theta/2))
    z.extend([np.exp(1j*(theta+beta)),np.exp(1j*(theta-beta))])
 z += [1.]*(8-len(z))
 assert len(z)==8
 return np.array(z)
def dist(z,w):
 # unordered eigenvalue multiset matching (including multiplicities)
 from scipy.optimize import linear_sum_assignment
 a,b=linear_sum_assignment(abs(z[:,None]-w[None,:]))
 return float(np.max(abs(z[a]-w[b])))
def test_subsets():
 theta=2*np.pi/3;rows=defaultdict(lambda:defaultdict(list));maxerr=0.;infinite=0
 for s in range(1,8):
  for S in itertools.combinations(range(8),s):
   N=ringmat(S);H=ring(N,adj(N));poly=characteristic(H)
   vals=np.linalg.eigvalsh(M[np.ix_(S,S)]@M[np.ix_(S,S)].conj().T)
   assert abs(vals.sum()-s*(s-1))<1e-8 and vals.min()>-1e-9 and vals.max()<7+1e-9
   D=np.diag([omega if i in S else 1 for i in range(8)]);Dreal=realify(D)
   # Actual single-step real orthogonal quantum update, not antiunitary.
   T=Dreal@R;W=D@U@D.conj().T@U.conj().T
   # Real-linear T^2 is realification of W.
   err=max(float(np.max(abs(T@T-realify(W)))),float(np.max(abs(T.T@T-np.eye(16)))),
           float(np.max(abs(T@J+J@T))),dist(np.linalg.eigvals(W),phase_expected(vals,theta,'single')))
   # Two-reference comparator T'=R_D R.
   W2=D@U@D@U.conj().T
   err=max(err,float(np.max(abs(Dreal@R@Dreal.T@R-realify(W2)))),dist(np.linalg.eigvals(W2),phase_expected(vals,theta,'double')))
   maxerr=max(maxerr,err);assert err<1e-8,(S,vals,err)
   hasint=any(1e-8<lam<7-1e-8 for lam in vals)
   assert hasint==(2<=s<=6)
   infinite+=hasint
   rows[s][poly].append(S)
 # Exact PSL2(7) orbits of 4-subsets, independent of eigenvalues.
 perms=psl_perms();orbitrows=[]
 for s in range(1,8):
  seen=set();allsets=list(itertools.combinations(range(8),s))
  for S in allsets:
   if S in seen:continue
   orb={tuple(sorted(g[i]for i in S))for g in perms};seen|=orb
   _,oy=next((k,v)for k,v in rows[s].items()if S in v)
   poly=characteristic(ring(ringmat(S),adj(ringmat(S))))
   assert all(t in oy for t in orb)
   orbitrows.append(dict(size=s,representative=S,orbit_size=len(orb),gram_charpoly=list(poly)))
 results=[]
 x=sp.symbols('x')
 for s,polys in sorted(rows.items()):
  for pol,sets in sorted(polys.items()):
   S=sets[0];vals=np.maximum(0,np.linalg.eigvalsh(M[np.ix_(S,S)]@M[np.ix_(S,S)].conj().T))
   polystr=str(sp.factor(sum(k*x**(s-i)for i,k in enumerate(pol))))
   results.append(dict(subset_size=s,count=len(sets),representative=S,gram_charpoly=list(pol),factor=polystr,
                squared_singular_values=[float(v)if abs(v)>1e-9 else 0. for v in vals],
                single_echo_split=[0. if abs(v-7)<1e-9 else float(2*math.asin(math.sqrt(1-min(1,v/7))*math.sin(theta/2)))for v in vals]))
 assert infinite==238
 return dict(classes=results,PSL_orbits=orbitrows,infinite_order_subsets=infinite,max_phase_and_realification_error=maxerr)

def qubit_readout():
 # s=2 lambda=1: cos beta=-2/7, and half-angle β lies irrational multiple of pi.
 beta=math.acos(-2/7);rows=[]
 for n in [2,3,4,5,8,16,32,64,128,256]:
  th=(2*beta*np.arange(n))%(2*np.pi);t=np.sort(th);g=np.diff(np.r_[t,t[0]+2*np.pi]);maxgap=max(g);arc=2*np.pi-maxgap
  radius=math.sin(arc/2) if maxgap>np.pi else 1.
  optimum=(1+radius)/n
  # If origin in convex hull, constructive optimal POVM lambda_i( I+r_i.sigma )
  if maxgap<=np.pi+1e-12:
   r=np.array([np.cos(th),np.sin(th)])
   res=linprog(np.arange(n)*0.,A_eq=np.vstack([np.ones(n),r]),b_eq=[1,0,0],bounds=(0,None),method='highs')
   assert res.success and np.max(abs(r@res.x))<1e-9
   achieved=float(2*res.x.sum()/n)
   assert abs(optimum-achieved)<1e-9
  rows.append(dict(hypotheses=n,maximum_gap=float(maxgap),optimal_guess=optimum,dimension_bound=2/n))
 # Confirm finite-time no perfect orthogonality/perfect recurrence via exact rational recurrence.
 # 2 cos(nβ)=a_n/7^n, a_0=2,a_1=-4. a_(n+1)=-4 a_n-49 a_(n-1), nonzero mod7.
 a,b=2,-4
 for n in range(1,101):
  assert b%7!=0
  a,b=b,-4*b-49*a
 return dict(beta=beta,beta_per_pi=beta/np.pi,qubit_optimal_readout=rows,nonintegral_recurrences_checked=100)

def physical_ternary_implementation():
 # The actual 3-label permutation connection has blocks a->phase_ij-a.
 B=np.zeros((24,24),int)
 for i,j in itertools.product(range(8),repeat=2):
  if i==j:continue
  for a in range(3): B[3*j+(int(p[j,i])-a)%3,3*i+a]=1
 assert np.array_equal(B,B.T)
 Sq=B@B
 for i,j in itertools.product(range(8),repeat=2):
  assert np.array_equal(Sq[3*i:3*i+3,3*j:3*j+3],7*np.eye(3,dtype=int)if i==j else 2*np.ones((3,3),int))
 # Exact odd polynomial for sign(B); no gap ambiguity in this supplied choice.
 a,b,c=sp.symbols('a b c')
 sol=sp.solve([a+b+c-1,a+7*b+49*c-1/sp.sqrt(7),a+49*b+2401*c-sp.Rational(1,7)],[a,b,c])
 pol=[float(sol[x])for x in (a,b,c)]
 R24=pol[0]*B+pol[1]*(B@B@B)+pol[2]*np.linalg.matrix_power(B,5)
 assert np.max(abs(R24@R24-np.eye(24)))<1e-12
 # Fourier coordinates with z modes (conj exponent), z conjugate modes.
 F=np.array([[omega**(-a*k)/math.sqrt(3)for k in range(3)]for a in range(3)])
 W=np.kron(np.eye(8),F);T0=W.conj().T@R24@W
 plus=[3*i+1 for i in range(8)];minus=[3*i+2 for i in range(8)]
 assert np.max(abs(T0[np.ix_(plus,minus)]-U))<1e-12
 assert np.max(abs(T0[np.ix_(minus,plus)]-U.conj()))<1e-12
 mx=0.
 for k in range(1,8):
  for S in itertools.combinations(range(8),k):
   Dr=np.zeros((24,24),int)
   for i in range(8):
    for a in range(3):Dr[3*i+(a+int(i in S))%3,3*i+a]=1
   T=Dr@R24
   assert np.max(abs(T.T@T-np.eye(24)))<1e-12
   Q=W.conj().T@T@T@W;D=np.diag([omega if i in S else 1 for i in range(8)])
   e=np.max(abs(Q[np.ix_(plus,plus)]-D@U@D.conj().T@U.conj().T))
   mx=max(mx,float(e));assert e<1e-12
 return dict(dimension=24,actual_label_shift_order=3,standard_sector_dimension=16,
  sign_polynomial={str(x):str(sp.simplify(sol[x]))for x in sp.symbols('a b c')},
  physical_echo_identity_residual=mx)
def thermal_discriminator():
 # Exact normalized trace, moments and partition-function sign.
 f=[sp.Rational(0)]*2+[sp.Rational(6,7)]*2+[sp.Rational(9,7)]*4
 t=[sp.Rational(9,14)]*6+[sp.Rational(3,2)]*2
 avg=lambda a:sum(a)/8
 mf,mt=avg(f),avg(t);vf=avg([x*x for x in f])-mf**2;vt=avg([x*x for x in t])-mt**2
 assert mf==mt==sp.Rational(6,7) and vf==2*vt==sp.Rational(27,98)
 x=sp.symbols('x')
 diff=2*(1-x)**2*(1+x+x*x)*(1+x+x*x-x**3)
 assert sp.expand(diff-(2+2*x**4+4*x**6-6*x**3-2*x**7))==0
 return dict(free_spectrum=list(map(str,f)),torsion_spectrum=list(map(str,t)),mean=str(mf),free_variance=str(vf),torsion_variance=str(vt),partition_difference_factor=str(sp.factor(diff)))

def main():
 out=test_subsets();out['qubit_clock']=qubit_readout();out['physical_ternary']=physical_ternary_implementation();out['thermal_discriminator']=thermal_discriminator()
 return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
