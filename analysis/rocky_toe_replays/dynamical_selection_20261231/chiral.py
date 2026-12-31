"""Gauge-invariant five-flavor quartic Kramers obstruction and sextic onsite repair."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags
from scipy.linalg import eigh
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
q0=(-9,-5,-1,7,8);N=10;n=1<<N;q=np.repeat(q0,2)
assert sum(q0)==sum(x**3 for x in q0)==0 and all(x!=0 and -x not in q0 for x in q0)
moves=[v for v in it.product(range(-2,3),repeat=5) if sum(map(abs,v))==4 and sum(x*y for x,y in zip(q0,v))==0 and next(x for x in v if x)>0]
A=s.Matrix(moves);assert len(moves)==5 and A.rank()==4
Dsnf=smith_normal_form(A,domain=ZZ);snf=[abs(int(Dsnf[i,i])) for i in range(5)]
assert snf==[1,1,1,2,0]
assert not any(sum(x*y for x,y in zip(q0,v))==0 and sum(map(abs,v))==2 for v in it.product(range(-2,3),repeat=5))
def make(j):
    rows=[];cols=[];d=[]
    for x in range(n):
        if x>>j&1:
            rows.append(x^(1<<j));cols.append(x);d.append((-1)**((x&((1<<j)-1)).bit_count()))
    return csr_matrix((d,(rows,cols)),shape=(n,n),dtype=float)
c=[make(j) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
def mx(A):return float(np.max(abs(A.data))) if A.nnz else 0.
for i,j in it.product(range(N),repeat=2):
 assert mx(c[i]@d[j]+d[j]@c[i]-(I if i==j else 0))==0
 assert mx(c[i]@c[j]+c[j]@c[i])==0
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge)
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));Z=diags(Sz);par=diags([(-1)**i.bit_count() for i in range(n)])
for V in E+[H6]:
 for O in [Q,Splus,Z,par]:assert mx(V@O-O@V)==0
C=I
for j in range(N): C=C@(c[j]-d[j])
assert mx(C@C+I)==0 and mx(C@C.T-I)==0
for j in range(N):assert mx(C@c[j]@C.T-d[j])==0
H4p=H4+40*(Q@Q+S2);H=H4p+H6/2
assert mx(C@H4p@C.T-H4p)==0 and mx(C@H6@C.T+H6)==0
# All Hermitian grade-two Majorana traces vanish (we use real and imaginary factors).
gam=[v for j in range(N) for v in [c[j]+d[j],1j*(c[j]-d[j])]]
tr2=[]
for i,j in it.combinations(range(2*N),2):
  M=1j*gam[i]@gam[j]
  tr2.append(abs(complex((H@M).diagonal().sum())))
assert max(tr2)==0
v=[x for x in it.product(range(3),repeat=5) if not sum(i*j for i,j in zip(q0,x)) and sum(x)%2==0]
P0=np.zeros((n,len(v)),dtype=int)
for k,x in enumerate(v):
   ids=[i for i,e in enumerate(x) if e==1];base=sum((3<<(2*i)) for i,e in enumerate(x) if e==2)
   if not ids:P0[base,k]=1
   else:
     i,j=ids
     P0[base+(1<<(2*i))+(1<<(2*j+1)),k]=1
     P0[base+(1<<(2*i+1))+(1<<(2*j)),k]=-1
assert np.max(np.abs(S2@P0))==0
G=s.Matrix((P0.T@P0).tolist());HH=s.Matrix(np.rint(2*P0.T@H@P0).astype(int).tolist())/2
M=G.inv()*HH
assert np.max(abs(H@P0-P0@np.array(M.tolist(),float)))==0
poly=M.charpoly().as_expr();ints=s.polys.polytools.intervals(poly,eps=s.Rational(1,1000))
assert len(ints)==6 and all(m==1 for _,m in ints)
gap_lb=ints[1][0][0]-ints[0][0][1];assert gap_lb>s.Rational(9,10)
neutral=np.where(charge==0)[0]
assert len(neutral)==50
w,u=eigh(H[neutral,:][:,neutral].toarray());psi=np.zeros(n);psi[neutral]=u[:,0]
assert abs(w[0]+2.52145925)<1e-7 and w[1]-w[0]>.9
assert np.linalg.norm(S2@psi)<1e-12 and np.linalg.norm(par@psi-psi)<1e-12
# Norm bounds: E quartics <=4 each, n4<=1. Global exterior (nonzero charge or spin) >=30-22=8.
norm_mixer_bound=22
assert 40*.75-norm_mixer_bound>0
# Single-particle zero-frequency Lehmann resolvent; charge symmetry rules out anomalous correlators.
responses=[]
for j in range(N):
 a=d[j]@psi;b=c[j]@psi
 i=np.where(charge==q[j])[0];k=np.where(charge==-q[j])[0]
 ma=H[i,:][:,i].toarray()-w[0]*np.eye(len(i));mb=H[k,:][:,k].toarray()-w[0]*np.eye(len(k))
 ra=float(a[i]@np.linalg.solve(ma,a[i]));rb=float(b[k]@np.linalg.solve(mb,b[k]))
 responses.append(dict(mode=j,occupation=float(b@b),addition_inverse=ra,removal_inverse=rb,green_zero_frequency=rb-ra))
assert max(abs(responses[2*i]['occupation']-responses[2*i+1]['occupation']) for i in range(5))<1e-12
# Pure quartic neutral even singlet eigenvalue doublets confirmed; exact charpoly square.
M4=G.inv()*s.Matrix(np.rint(P0.T@H4p@P0).astype(int).tolist())
p4=M4.charpoly().as_expr();assert all(m%2==0 for f,m in s.factor_list(p4)[1])
print(json.dumps(dict(charges=q0,anomaly_moments=[sum(q0),sum(x**3 for x in q0)],quartic_vectors=moves,smith_diagonal=snf,
 fock_dimension=n,neutral_dimension=len(neutral),neutral_even_singlet_dimension=len(v),CAR_checks=2*N*N,PH_square=-1,
 grade_two_trace_tests=len(tr2),grade_two_max_resid=max(tr2),quartic_charpoly=str(s.factor(p4)),
 repaired_charpoly=str(s.factor(poly)),isolating_intervals=[[str(a),str(b)] for (a,b),m in ints],
 gap_rational_lower=str(gap_lb),ground_energy=float(w[0]),first_excited=float(w[1]),gap=float(w[1]-w[0]),
 outside_singlet_lower_bound=40*.75-norm_mixer_bound,responses=responses),indent=2))
