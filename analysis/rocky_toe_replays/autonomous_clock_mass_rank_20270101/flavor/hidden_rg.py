"""Gauge-only hidden Spin(9) comparator, conditional a-maximization/thresholds."""
import sympy as s,json,math
CA=7;dimG=36;ns=8;nv=2;Ts=2;Tv=1;ds=16;dv=9;Cs=s.Rational(Ts*dimG,ds);Cv=s.Rational(Tv*dimG,dv)
T=ns*Ts+nv*Tv;TC=ns*Ts*Cs+nv*Tv*Cv
b0=3*CA-T;b1=6*CA**2-2*CA*T-4*TC;x=s.Rational(-b0,b1)
r=s.symbols('r',real=True);v=(T-CA-ns*Ts*r)/ (nv*Tv)
def atrial(r,v):
 return s.Rational(3,32)*(2*dimG+ns*ds*(3*(r-1)**3-(r-1))+nv*dv*(3*(v-1)**3-(v-1)))
def ctrial(r,v):
 return s.Rational(1,32)*(4*dimG+ns*ds*(9*(r-1)**3-5*(r-1))+nv*dv*(9*(v-1)**3-5*(v-1)))
A=atrial(r,v);roots=s.solve(s.diff(A,r),r)
rstar=next(z for z in roots if s.diff(A,r,2).subs(r,z)<0 and 0<z<1 and 0<v.subs(r,z)<1)
vstar=s.simplify(v.subs(r,rstar));assert 2*rstar>s.Rational(2,3) and 2*vstar>s.Rational(2,3)
au=atrial(s.Rational(2,3),s.Rational(2,3));ai=s.simplify(A.subs(r,rstar));ci=s.simplify(ctrial(rstar,vstar))
rsW=s.Rational(7,12);rvW=s.Rational(5,6);assert 2*rsW+rvW==2 and CA+ns*Ts*(rsW-1)+nv*Tv*(rvW-1)==0
out=dict(b0=b0,b1=int(b1),Casimir_spinor=str(Cs),Casimir_vector=str(Cv),two_loop_x=str(x),two_loop_alpha=float(4*math.pi*x),a_max_stationarity=str(s.factor(s.diff(A,r))),Rspinor_exact=str(rstar),Rvector_exact=str(vstar),Rspinor_numeric=float(rstar),Rvector_numeric=float(vstar),gamma_spinor=float(3*rstar-2),gamma_vector=float(3*vstar-2),aUV=float(au),aIR=float(ai),cIR=float(ci),spinor_meson_dimension=float(3*rstar),vector_meson_dimension=float(3*vstar),spinor_spinor_vector_dimension=float(s.Rational(3,2)*(2*rstar+vstar)),conditional_cubic_fixed_R=[str(rsW),str(rvW)],conditional_cubic_a=float(atrial(rsW,rvW)),threshold_exponents=dict(LambdaUV=3,m_spinor=16,m_vector=2,Lambda_pure_power=21),scope='no superpotential/gauge singlet couplings; U1 treated as IR spectator; candidate CFT not proof')
print(json.dumps(out,indent=2))
