"""Closed all-rank polar frame exchange spectrum from orbital table and kernel dual polar recurrence."""
import sympy as sp, json
from pathlib import Path
def nb(n,q):return (q**n-1)//(q-1)
def gb(n,k,q):
 a=sp.Integer(1)
 for i in range(k):a*=sp.Rational(q**(n-i)-1,q**(k-i)-1)
 assert a.q==1
 return int(a)
def count(m,k,q):return gb(m,k,q)*__import__('math').prod(q**(m-i-1)+1 for i in range(k))
def quotient(m,q):
 k=m-1;r=nb(k,q);n=2*k+1
 A=sp.zeros(n);L=sp.zeros(n)
 F=lambda d:2*d;D=lambda d:2*d-1
 for d in range(k+1):
  u=nb(d,q);a=F(d)
  if d:
   A[a,F(d-1)]=u;A[a,D(d)]=2*(q-1)*u;A[a,a]=(q-1)**2*u
   L[a,D(d)]=2*u;L[a,a]=2*(q-1)*u
  if d<k:
   A[a,F(d+1)]=q*q*(r-u);L[a,D(d+1)]=2*q*(r-u)
 for d in range(1,k+1):
  v=nb(d-1,q);u=nb(d,q);a=D(d)
  if d>1:A[a,D(d-1)]=q*v;L[a,D(d-1)]=v
  A[a,a]=q*(q-1)*v+q**d;A[a,F(d)]=(q-1)*q**d
  L[a,F(d-1)]=q**(d-1);L[a,a]=q*r-1;L[a,F(d)]=q**d
  if d<k:A[a,D(d+1)]=q*q*(r-u);L[a,D(d+1)]=q*(r-u)
 S=r*sp.eye(n)+A+L
 # all-dimensional quotient decomposition: kernel of L+2 via f_F(d).
 K=sp.zeros(n,k)
 for d in range(1,k+1):K[D(d),d-1]=1
 for d in range(k+1):
  if d:K[F(d),d-1]=-sp.Rational(nb(d,q),q**d)
  if d<k:K[F(d),d]=-sp.Rational(q*(r-nb(d,q)),q**d)
 T=sp.zeros(k)
 for d in range(1,k+1):
  i=d-1;T[i,i]=q**d-q+1
  if d>1:T[i,i-1]=q*nb(d-1,q)
  if d<k:T[i,i+1]=q*(r-nb(d,q))
 assert (L+2*sp.eye(n))*K==sp.zeros(n,k)
 assert A*K==K*T and A*S==S*A
 # characteristic polynomial of explicit tridiagonal checked exactly via determinant recurrence.
 x=sp.symbols('x');p0=sp.Integer(1);p1=x-T[0,0]
 for i in range(1,k):p0,p1=p1,sp.expand((x-T[i,i])*p1-T[i,i-1]*T[i-1,i]*p0)
 kernel=[1+q*(q*nb(k-1-j,q)-nb(j,q)) for j in range(k)]
 assert sp.expand(p1-sp.prod(x-a for a in kernel))==0
 # spectrum of image H from exact incidence theorem.
 dual=[nb(m-j,q)-nb(j,q) for j in range(m)]
 pairs=[(q*(a-1),r+nb(m,q)-q-2+(q+1)*a) for a in dual]+[(a,r-2+a) for a in kernel]
 assert len(set(pairs))==n
 return A,L,S,pairs,kernel
def multiplicities(m,q,A,S,pairs):
 # separate integer joint values in one linear combination; compute trace by base diagonal entry.
 sep=1+2*max(abs(a) for a,s in pairs);ev=[a+sep*s for a,s in pairs];assert len(set(ev))==len(ev)
 C=A+sep*S;n=len(ev);F=count(m,m-1,q)
 v=sp.zeros(1,n);v[0,0]=1;tr=[]
 for i in range(n):
  tr.append(F*v[0,0]);v=v*C
 V=sp.Matrix([[a**j for a in ev] for j in range(n)]);M=V.inv()*sp.Matrix(tr)
 assert all(z.q==1 and z>0 for z in M) and sum(M)==F
 return list(map(int,M))
for src,q0 in [('orbital_spectrum.json',2),('orbital_prime.json',None)]:
 for o in json.loads(Path(__file__).with_name(src).read_text()):
  q=o.get('q',q0);m=o['rank'];A,L,S,pairs,ks=quotient(m,q)
  assert A==sp.Matrix(o['A']) and L==sp.Matrix(o['L'])
  assert set(pairs)==set(map(tuple,o['joint_eigenvalues']))
out=[]
for q in (2,3,5,7,11):
 for m in range(2,16):
  A,L,S,pairs,ks=quotient(m,q)
  if m<=10:
   M=multiplicities(m,q,A,S,pairs)
  else:M=None
  out.append({'q':q,'rank':m,'joint_eigenvalues':[list(x) for x in pairs],'multiplicities':M,'kernel_A':ks,'kernel_spectrum_formula':'1+q*(q*[m-2-j]_q-[j]_q)'})
print(json.dumps({'checked_rank_field_pairs':len(out),'spectra':out},indent=2))
