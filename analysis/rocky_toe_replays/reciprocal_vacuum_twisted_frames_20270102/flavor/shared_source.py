"""Rank-one common left spurion and minimal relative CP interference; not a fit."""
from pathlib import Path
import numpy as np, sympy as S, json
def main():
 e=S.symbols('epsilon',real=True)
 R=S.Matrix([[S.Rational(3,5),-S.Rational(48,65),S.Rational(20,65)],[S.Rational(4,5),S.Rational(36,65),-S.Rational(15,65)],[0,S.Rational(5,13),S.Rational(12,13)]])
 assert R.T*R==S.eye(3) and R.det()==1
 U0=S.diag(0,2,5); D0=R*S.diag(0,3,7); x=S.Matrix([1,1,1]); yu=S.Matrix([1,0,0]); yd=S.Matrix([1,1,0])
 U=U0+S.I*e*x*yu.T;D=D0+S.I*e*x*yd.T
 dU=S.factor(U.det());dD=S.factor(D.det())
 assert dU==10*S.I*e and dD==S.Rational(147,5)*S.I*e
 H=U*U.conjugate().T;K=D*D.conjugate().T;C=H*K-K*H
 C0=C.subs(e,0);C1=C.diff(e).subs(e,0)
 linear=S.simplify(3*S.trace(C0*C0*C1)/S.I)
 assert linear!=0 and S.trace(C0**3)==0
 # if both right vectors are exclusively original null columns, both Gram matrices real
 Dnull=D0+S.I*e*x*yu.T
 assert all(S.simplify(S.im(z))==0 for z in Dnull*Dnull.conjugate().T)
 assert all(S.simplify(S.im(z))==0 for z in H)
 assert S.simplify(S.trace((H*(Dnull*Dnull.conjugate().T)-(Dnull*Dnull.conjugate().T)*H)**3))==0
 nu=np.array(U0,float);nd=np.array(D0,float);xx=np.array(x,float);y1=np.array(yu,float);y2=np.array(yd,float)
 rows=[]
 for q in [.01,.001,.0001,.00001]:
  u=nu+1j*q*xx@y1.T;d=nd+1j*q*xx@y2.T
  a,su,_=np.linalg.svd(u);b,sd,_=np.linalg.svd(d);V=a.conj().T@b
  J=(V[2,1]*V[1,0]*V[2,0].conj()*V[1,1].conj()).imag
  rows.append(dict(eps=q,m_u_over_eps=float(su[-1]/q),m_d_over_eps=float(sd[-1]/q),Vtd_over_eps=float(abs(V[0,2])/q),J_over_eps=float(J/q)))
 print('det',dU,dD,'CP derivative/i',linear,'controls',rows)
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(detU=str(dU),detD=str(dD),trace_commutator_cube_derivative_div_i=str(linear),null_only_source_CP_zero=True,rows=rows,scope='Constructed common rank-one source with one complex amplitude; no instanton amplitude derived or physical fit'),indent=2)+'\n')
if __name__=='__main__':main()
