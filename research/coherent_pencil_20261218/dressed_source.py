"""Binding, active charge and uniform-background response of anchored static defects."""
from crystal_field import axial
from fractions import Fraction as F
import json,numpy as np
import sympy as sp

def main():
    u,t=sp.symbols('u t',real=True)
    square=(1-u)**2
    signed=(1-u)/(1+u)
    def obstruction(V):
        return sp.factor((1-u)*sp.diff(V,u)+2*V)
    assert obstruction(square)==0 and obstruction(signed)!=0
    assert sp.simplify((square.subs(u,u+t*(1-u))-(1-t)**2*square))==0
    # K=48 E0, base energy E0=1, single extra exchange per unit per visit.
    K=48
    G=axial(300,list(range(0,33)))
    def solve(m,z,bg=0.):
        B=np.array([[G[abs(i-j)] for j in z] for i in z])
        m=np.array(m)
        field=np.linalg.solve(np.eye(len(m))+2*B*m[None,:]/K,np.full(len(m),1-bg))
        q=2*m*field
        E=m@field**2+.5*q@B@q/K
        assert abs(E-(1-bg)*sum(q)/2)<1e-11
        return float(E)
    out=[]
    for m,z in [([1],[0]),([2],[0]),([2,1],[0,1]),([1,2,4],[0,3,7]),([1,2,4,8],[0,2,5,10])]:
        E=solve(m,z)
        assert abs(solve(m,z,.15)/E-.85**2)<1e-12
        out.append([m,z,E,solve(m,z,.15)/E])
    a,b=solve([1],[0]),solve([3],[0])
    binding=[]
    for j in [1,2,4,8,16,32]:
        delta=solve([1,3],[0,j])-a-b
        newton=-8*a*b/(np.pi*K*4*j)
        predicted=-2*G[j]/K*a*b*(2-2*G[j]/K*(a+b))/(1-(2*G[j]/K)**2*a*b)
        assert delta<0 and abs(delta-predicted)<1e-12
        binding.append([4*j,delta,delta/newton])
    def ppn(V):
        return str(sp.expand(sp.series(V**2,u,0,3).removeO()).coeff(u,2)/8)
    print(json.dumps(dict(examples=out,binding=binding,signed_residual=str(obstruction(signed)),
        beta_if_spatial_factor_is_common=[ppn(square),ppn(signed)],G_lattice=8/(np.pi*K))))
if __name__=='__main__':main()
