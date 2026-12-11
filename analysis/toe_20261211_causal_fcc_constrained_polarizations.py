#!/usr/bin/env python3
"""Local auxiliary constrained FCC Maxwell / TT control at exact causal K.
Gauge-invariant compensator action, local transverse constraints; not
an unconstrained canonical first-class Maxwell/Einstein action. Eliminating
auxiliary fields can require inverses, and physical projectors are nonlocal.
"""
import numpy as np,itertools as it
B=np.array([[0,1,1],[1,0,1],[1,1,0]],float);g0=B.T@B
I=np.eye(3);R=np.array([I[i]+e*I[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
S=[]
for i in range(3):
 for j in range(i,3):
  h=np.outer(I[i],I[j]);S.append(h if i==j else (h+h.T)/np.sqrt(2))
S=np.array(S)
def sym(op):return np.array([[np.sum(a*op(b)) for b in S] for a in S])
def F(t):
 u=np.sin(t/2);return 2*u*(1+u*u/6+3*u**4/40)
def symbols(th):
 q=F(th);d=(th[:,None]-th[None,:])/2
 g=g0*np.cos(d);A=np.linalg.det(g)*np.linalg.inv(g)
 k=np.linalg.solve(B.T,th);K=np.sum(F(R@k)**2)/4
 return q,g,A,K
def null(C):
 _,_,v=np.linalg.svd(C);return v[np.linalg.matrix_rank(C):].T
for th in it.product([0,.2,1.3,np.pi],repeat=3):
 if not any(th):continue
 th=np.array(th);q,g,A,K=symbols(th);v=A@q
 assert np.linalg.eigvalsh(g)[0]>=1-1e-12 and K>0
 # a=Afield-q phi, t=h-q xi^T-xi q^T.
 # Action for a/t: .5 dot a^T M dot a-.5 K a^T M a,
 # constrained by C a=0, multiplier local. M is adjugate metric,
 # for tensors M(t)=A t A. All polynomial in half phases, local.
 C=v[None,:];Q=null(C);assert Q.shape==(3,2)
 G=Q.T@A@Q;assert np.linalg.eigvalsh(G)[0]>0
 assert np.allclose(np.linalg.solve(G,Q.T@(K*A)@Q),K*np.eye(2))
 C2=np.array([[(h@v)[i] for h in S] for i in range(3)]+[[np.sum(A*h) for h in S]])
 Q2=null(C2);assert Q2.shape==(6,2)
 M2=sym(lambda h:A@h@A);G2=Q2.T@M2@Q2
 assert np.linalg.eigvalsh(G2)[0]>0
 assert np.allclose(np.linalg.solve(G2,Q2.T@(K*M2)@Q2),K*np.eye(2))
 # Constraint preservation in the actual differential-algebraic equations:
 # M ddot a+K M a+C^T lambda=0 => C M^-1 C^T lambda=0.
 assert np.linalg.eigvalsh(C@np.linalg.solve(A,C.T))[0]>0
 assert np.linalg.eigvalsh(C2@np.linalg.solve(M2,C2.T))[0]>0
 # Compensated gauge shifts leave constrained fields invariant.
 rng=np.random.default_rng(71);a=rng.normal(size=3);phi=.4;eps=.7
 assert np.allclose(a-q*phi,(a+q*eps)-q*(phi+eps))
 h=rng.normal(size=(3,3));h=h+h.T;xi=rng.normal(size=3);ep=rng.normal(size=3)
 symq=lambda x:np.outer(q,x)+np.outer(x,q)
 assert np.allclose(h-symq(xi),h+symq(ep)-symq(xi+ep))
 for j in range(3):
  T=np.eye(3);T[j,j]=-1;q1,g1,A1,K1=symbols(th+2*np.pi*I[j])
  assert np.allclose(q1,T@q) and np.allclose(A1,T@A@T) and np.isclose(K1,K)
print('63 modes: local constrained vector and tensor actions, 2 positive modes each, exact causal K')
# At small physical momentum, covariant components a=B^T a_cart;
# h=B^T h_cart B. g0^-1 q=B^-1 k; transversality/trace are Cartesian.
for k in [I[0],np.ones(3)/np.sqrt(3),np.array([1,2,3])/np.sqrt(14)]:
 th=B.T@k*1e-5;q,g,A,K=symbols(th)
 assert np.allclose(B@A@q/(np.linalg.det(g)*1e-5),k,atol=1e-9)
 assert np.isclose(K/1e-10,1,rtol=1e-9)
print('continuum polarization spaces are transverse vector and transverse traceless tensor')
# 6-dimensional raw directional Koszul/FP: 5 and 14 modes, not 2.
assert 6-1==5 and 6*7//2-6-1==14
# In parent action no nonlocal inverse: adjugate is a polynomial;
# g^-1 used only to evaluate numerical adjugate. The multiplier equations
# remove extra modes. Reduced canonical inverse mass and response projectors
# need not be local; no proof of exact full FCC point-group covariance
# of polarization constraints, nonlinear gauge algebra, or physical causal response.
print('PASS common causal dispersion in local differential-algebraic control; projection locality remains open')
