"""Quaternionic Hopf connection, homogeneous SU(2) interpolation on the unit cylinder."""
import numpy as np,json
from scipy.integrate import quad
def run():
    I=1j;T=-I*np.array([[[0,1],[1,0]],[[0,-I],[I,0]],[[1,0],[0,-1]]])
    assert np.allclose(T[0]@T[1]-T[1]@T[0],2*T[2])
    def f(x):return (1+np.tanh(x))/2
    def action(x):
        t=f(x);v=.5/np.cosh(x)**2
        electric=v*T
        magnetic=np.array([(t*t-t)*(T[j]@T[k]-T[k]@T[j]) for j,k in [(1,2),(2,0),(0,1)]])
        assert np.allclose(electric,-magnetic)
        return 2*np.pi**2*(abs(electric)**2+abs(magnetic)**2).sum()
    S=quad(action,-24,24)[0]
    assert abs(S-8*np.pi**2)<1e-8
    rows=[dict(t=t,abelian=t*t,CS=3*t*t-2*t**3,magnetic=48*np.pi**2*t*t*(1-t)**2) for t in np.linspace(0,1,9)]
    # canonical angle with tanh time dependence and width 1/m
    cost=[]
    for r in json.load(open('pulse_window.json'))['rows']:
        a=np.pi*r['turns']
        cost.append(dict(m=r['m'],peak_speed_over_m=a,f_max_GeV=2.435e18*np.sqrt(6)/a,
            initial_kinetic_equivalent_GeV=2.435e18*np.sqrt(6*r['fraction'])/a))
    return dict(action=S,curve=rows,pulse=cost)
if __name__=='__main__':print(json.dumps(run(),indent=2))