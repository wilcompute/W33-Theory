"""First time derivative of E dot B for the previous conformally maximal packet."""
import json,sympy as s,numpy as np
def run():
    x,y,z=s.symbols('x y z',real=True)
    R=x*x+y*y+z*z
    grad=lambda f:s.Matrix([f.diff(q) for q in (x,y,z)])
    F=grad((R-1+2*s.I*z)/(R+1)).cross(grad(2*(x-s.I*y)/(R+1)))
    pt={x:1,y:0,z:0}
    assert F.subs(pt)==s.Matrix([-1,0,-s.I])
    curl=s.Matrix([F[2].diff(y)-F[1].diff(z),F[0].diff(z)-F[2].diff(x),F[1].diff(x)-F[0].diff(y)])
    assert s.re(F.subs(pt).dot(curl.subs(pt)))==0
    pt2={x:1/s.sqrt(2),y:1/s.sqrt(2),z:0}
    er=s.Matrix([1/s.sqrt(2),1/s.sqrt(2),0]);ez=s.Matrix([0,0,1])
    assert (F.subs(pt2)-(-er-ez+s.I*(er-ez))/s.sqrt(2)).applyfunc(s.simplify)==s.zeros(3,1)
    assert s.simplify(s.im(F.subs(pt2).dot(curl.subs(pt2))))==0
    shear=json.load(open('york_exact.json'))['A_xz_at_G001']
    phi=json.load(open('packet_series.json'))[-1]['psi_unit_x']
    return dict(phi=phi,G=.001,dt_EdotB=-2*shear*phi**-14,dt_F_squared_at_45_degrees=8*shear*phi**-14)
if __name__=='__main__':print(json.dumps(run(),indent=2))