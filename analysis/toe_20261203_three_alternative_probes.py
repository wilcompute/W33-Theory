"""Independent null-lattice, Gaussian information and qutrit moment probes."""
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb

import numpy as np
from scipy.special import j0, xlogy


def finite_geometry():
    points = np.array([v for v in product(range(3),repeat=4)
                       if next((x for x in v if x),0)==1])
    symplectic = np.block([[np.zeros((2,2),dtype=int),np.eye(2,dtype=int)],
                           [-np.eye(2,dtype=int),np.zeros((2,2),dtype=int)]])
    adjacency = (points@symplectic@points.T)%3==0
    np.fill_diagonal(adjacency,False)
    a = adjacency.astype(int)
    assert np.all(a@a==8*np.eye(40,dtype=int)-2*a+4)
    line_set = set()
    lookup = {tuple(v):i for i,v in enumerate(points)}
    for i,j in combinations(range(40),2):
        if not a[i,j]:
            continue
        indices = []
        for k,l in [(1,0),(0,1),(1,1),(1,2)]:
            v = (k*points[i]+l*points[j])%3
            v = (v*next(x for x in v if x))%3
            indices.append(lookup[tuple(v)])
        line_set.add(frozenset(indices))
    assert len(line_set)==40
    return points,a,sorted(line_set,key=lambda line:tuple(sorted(line)))


def gaussian_markov():
    _,a,_ = finite_geometry()
    left = [0]
    separator = np.flatnonzero(a[0]).tolist()
    remote = [i for i in range(40) if i not in left+separator]

    def entropy(q,p,ids):
        qi,pi = q[np.ix_(ids,ids)],p[np.ix_(ids,ids)]
        spectrum = np.sqrt(np.maximum(.25,np.linalg.eigvals(qi@pi).real))
        return np.sum(xlogy(spectrum+.5,spectrum+.5)-xlogy(spectrum-.5,spectrum-.5))

    rows = []
    for g in [.01,.04,.09,.21,.5]:
        k = (1+12*g)*np.eye(40)-g*a
        classical = np.linalg.inv(k)
        vals,vecs = np.linalg.eigh(k)
        root = (vecs*np.sqrt(vals))@vecs.T
        q,p = np.linalg.inv(root)/2,root/2
        order = left+remote
        def conditional(c):
            return (c[np.ix_(order,order)]-c[np.ix_(order,separator)]@
                    np.linalg.solve(c[np.ix_(separator,separator)],c[np.ix_(separator,order)]))
        class_cross = np.linalg.norm(conditional(classical)[0,1:])
        assert class_cross<1e-12
        quantum_cross = np.linalg.norm(conditional(q)[0,1:])
        assert quantum_cross>0
        # For the pure ABC ground state I(A:C|B)=I(A:C).
        info = entropy(q,p,left)+entropy(q,p,remote)-entropy(q,p,separator)
        assert info>0
        rows.append({"coupling":g,"classical_conditional_cross_covariance":float(class_cross),
                     "ground_state_measured_conditional_cross_covariance":float(quantum_cross),
                     "ground_state_quantum_conditional_mutual_information_nats":float(info)})
    return {"separator_size":len(separator),"remote_size":len(remote),"runs":rows}


def stabilizer_moments():
    _,_,lines = finite_geometry()
    counts = [0,0,0]
    for a,b in product(lines,repeat=2):
        counts[{0:0,1:1,4:2}[len(a&b)]] += 1
    assert counts==[1080,480,40]
    rows = []
    for power in [1,2,3,4]:
        potential = sum(Fraction(count,360**2)*Fraction(3)**(4-d+power*(d-2))
                        for d,count in enumerate(counts))
        haar = Fraction(1,comb(8+power,power))
        rows.append({"order":power,"frame_potential":str(potential),"haar_potential":str(haar),
                     "excess":str(potential-haar)})
    assert rows[1]["excess"]=="0" and rows[2]["excess"]=="2/1485"
    return {"ordered_plane_intersections_dimensions_0_1_2":counts,"moments":rows}


def causal_checkerboard():
    mass = 1.3
    rows = []
    for segments in [12,24,48,96]:
        step = 1/(2*segments)
        alpha = (mass*step)**2/4
        r = (1-alpha)/(1+alpha)
        green = np.zeros((segments+1,segments+1))
        green[0,:] = r**np.arange(segments+1)
        green[:,0] = green[0,:]
        for i in range(1,segments+1):
            for j in range(1,segments+1):
                green[i,j] = r*(green[i-1,j]+green[i,j-1])-green[i-1,j-1]
        formula = sum(comb(segments,k)**2*(r*r-1)**k*r**(2*(segments-k))
                      for k in range(segments+1))
        np.testing.assert_allclose(green[-1,-1],formula,atol=1e-12)
        omega = np.arccos(r*np.cos(np.linspace(-np.pi,np.pi,501)))
        assert np.all(np.isfinite(omega))
        rows.append({"segments":segments,"retarded_transfer":float(green[-1,-1]),
                     "absolute_continuum_error":float(abs(green[-1,-1]-j0(mass)))})
    assert rows[-1]["absolute_continuum_error"]<rows[0]["absolute_continuum_error"]/5
    return {"continuum_bessel":float(j0(mass)),"runs":rows,
            "dispersion":"cos(omega*h)=((1-alpha)/(1+alpha))*cos(k*h)"}


if __name__=="__main__":
    print(json.dumps({"gaussian_markov":gaussian_markov(),"stabilizer_moments":stabilizer_moments(),
                      "causal_checkerboard":causal_checkerboard()},indent=2))
