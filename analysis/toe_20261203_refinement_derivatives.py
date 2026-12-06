"""Ward-source, determinant and nonlinear cap tests."""
from itertools import combinations
import json

import numpy as np
from scipy.linalg import expm
from scipy.special import polygamma
import sympy as sp

from toe_20261203_curved_lorentzian_sourced_tent import assemble
from toe_20261203_dynamical_scalar_tent import gravity_gradient, scalar_gradient
from toe_20261203_lorentzian_double_tent import ETA
from toe_20261203_quartic_pachner_corner import stiffness
from toe_20261203_regge_iterated_stellar import squared


def matter_source():
    fixed = np.array([[0,0,0,0],[-.48,0,0,0],[.48,0,0,0],[0,1,1,1],
                      [0,1,-1,-1],[0,-1,1,-1],[0,-1,-1,1]])
    cells = [(0,apex,*[j for j in range(3,7) if j!=omit])
             for apex in [1,2] for omit in range(3,7)]

    def geometry(center):
        points = fixed.copy()
        points[0] = center
        return {squared(a,b):(points[a]-points[b])@ETA@(points[a]-points[b])
                for cell in cells for a,b in combinations(cell,2)}

    def on_shell_action(center,profile):
        edges = geometry(center)
        _,field,_ = scalar_gradient(cells,edges,sorted(edges),profile)
        points = fixed.copy()
        points[0] = center
        total = 0.
        for cell in cells:
            frame = points[list(cell[1:])]-points[cell[0]]
            gradient = np.linalg.solve(frame,field[list(cell[1:])]-field[cell[0]])
            total += abs(np.linalg.det(frame))*(gradient@ETA@gradient)/48
        return total

    rows,curved = [],[]
    for center in [np.zeros(4),np.array([.02,.04,-.03,.05]),np.array([-.03,.05,.02,-.02])]:
        edges = geometry(center)
        labels,_,live,areas,angles = assemble(cells,edges)
        jac = np.stack([2*(center-fixed[labels[i][1]])@ETA for i in live])
        assert np.linalg.matrix_rank(jac)==4
        h = (areas.T@angles)[np.ix_(live,live)]
        assert np.linalg.norm(h@jac)<1e-10
        projector = jac@np.linalg.pinv(jac)
        for profile in [(1,1,0,0,0,0),(1,.25,.3,-.4,.8,0),(0,1,1,-1,1,-1)]:
            force,_,_=scalar_gradient(cells,edges,labels,profile)
            f = force[live]
            weak = projector@f
            measured = []
            for tangent in np.eye(4)*1e-6:
                # Differentiate the independently evaluated embedded action.
                measured.append((on_shell_action(center+tangent,profile)-
                                 on_shell_action(center-tangent,profile))/2e-6)
            correction = np.linalg.pinv(jac).T@np.array(measured)
            assert np.linalg.norm(correction-weak)<2e-7
            update = -np.linalg.pinv(h,rcond=1e-9)@(f-correction)
            residual = np.linalg.norm(h@update+f-correction)
            assert residual<2e-7
            rows.append({"center":center.tolist(),"boundary_scalar":profile,
                         "weak_force_before":float(np.linalg.norm(weak)),
                         "linearized_residual_after":float(residual)})
            if np.linalg.norm(weak)>.01:
                for curvature in [.001,.003,.006]:
                    target = edges.copy()
                    for i in live:
                        edge = labels[i]
                        target[edge] += curvature*(1 if edge[1]<=2 else -.63)
                    new_force,_,_ = scalar_gradient(cells,target,labels,profile)
                    actual = projector@new_force[live]
                    remaining = projector@(new_force[live]-correction)
                    assert np.linalg.norm(remaining)<np.linalg.norm(actual)
                    angle = gravity_gradient(cells,edges,target)[-1]
                    curved.append({"center":center.tolist(),"boundary_scalar":profile,
                                   "curvature_parameter":curvature,"max_angle_change":angle,
                                   "weak_force_before":float(np.linalg.norm(actual)),
                                   "weak_force_after_fixed_flat_counterterm":float(np.linalg.norm(remaining))})
    assert max(row["weak_force_before"] for row in rows)>.1
    return {"flat":rows,"curved_weak_matter_source":curved}


def link_precision(length, eigenvalue, count):
    root = np.sqrt(eigenvalue)
    half = length/2
    if count is None:
        parity = np.array([root*np.tanh(half*root),root/np.tanh(half*root)])
        tangent = eigenvalue/2*np.array([1/np.cosh(half*root)**2,-1/np.sinh(half*root)**2])
    else:
        parity, tangent = np.zeros(2),np.zeros(2)
        for k, shift in enumerate([.5,0.]):
            a = np.pi*(np.arange(1,count+1)-shift)
            den = a*a+eigenvalue*half*half
            summed = 2*eigenvalue*half*np.sum(1/den)
            diff = eigenvalue*np.sum((a*a-eigenvalue*half*half)/den**2)
            tail = eigenvalue*polygamma(1,count+1-shift)/np.pi**2
            parity[k] = summed+2*half*tail
            tangent[k] = diff+tail
        parity[1] += 1/half
        tangent[1] -= 1/(2*half**2)
    def step(sides):
        return (sides.sum()*np.eye(2)+(sides[0]-sides[1])*np.fliplr(np.eye(2)))/2
    return step(parity),step(tangent)


def ward_and_measure():
    lengths = [.37,.91,1.3,.61,.92,.74]
    xi = np.array([.4,-.2,.7,.1,-.3,.5])
    rows = []
    for count in [4,8,16,32,None]:
        defects,log_errors,derivative_errors = [],[],[]
        for lam in np.linspace(.09,16.09,120):
            k, dk, d = [np.zeros((6,6)) for _ in range(3)]
            exact,approximated = [],[]
            for i,ell in enumerate(lengths):
                j = (i+1)%6
                local,tangent = link_precision(ell,lam,count)
                strict,tangent_strict = link_precision(ell,lam,None)
                at = np.ix_([i,j],[i,j])
                k[at] += local
                dk[at] += (xi[j]-xi[i])*tangent
                d[at] += np.diag([-xi[i],xi[j]])@local/2
                exact.append(strict)
                approximated.append(local)
                error = np.linalg.norm(tangent-tangent_strict,ord=2)
                if count:
                    bound = ((ell/2)**2*lam**2*polygamma(3,count+.5)/(2*np.pi**4))
                    assert error<=bound+1e-12
                derivative_errors.append(error)
            defects.append(np.linalg.norm(dk+d.T@k+k@d))
            a,b = sum(x[1,1] for x in [exact[0],exact[1]]),sum(x[1,1] for x in approximated[:2])
            log_errors.append(abs(np.log(b/a))/2)
        rows.append({"auxiliaries":count,"max_ward_residual_on_grid":float(max(defects)),
                     "max_middle_log_normalization_error":float(max(log_errors)),
                     "max_length_derivative_error_on_grid":float(max(derivative_errors))})
    assert rows[-1]["max_ward_residual_on_grid"]<1e-12
    assert rows[0]["max_ward_residual_on_grid"]/rows[3]["max_ward_residual_on_grid"]>100
    return rows


def nonlinear_cap():
    # Chosen linear base symplectic form, with independent canonical cap pairs.
    base = np.array([[0,2.,.7,0],[-2.,0,0,0],[-.7,0,0,-1.],[0,0,1,0]])
    pair = np.array([[0,1.],[-1.,0]])
    omega = np.zeros((6,6))
    omega[:4,:4],omega[4:,4:] = base,pair
    poisson = np.linalg.inv(omega)
    quad = np.array([[1.,.2,.1,0],[.2,-.4,.3,0],[.1,.3,.7,0],[0,0,0,0]])
    linear = np.array([.2,.6,.4,0])
    flow = -poisson[:4,:4]@quad
    affine = -poisson[:4,:4]@linear
    generator = np.zeros((5,5))
    generator[:4,:4],generator[:4,4] = flow,affine
    rows = []
    for beta in [-.7,0.,.4,.9]:
        y = np.array([.31,.24,.62,.37])
        # Set beta to zero by flowing for parameter beta, since {beta,C}=-1.
        transform = expm(beta*generator)
        lifted = transform@np.r_[y,1.]
        observable = np.c_[transform[:4,:4],(generator@lifted)[:4],np.zeros(4)]
        dc = np.r_[-quad@y-linear,0,1.]
        assert np.linalg.norm(observable@poisson@dc)<1e-12
        gauge = np.array([0,0,0,-.5,1.,0])
        constraints = np.stack([dc,gauge])
        dirac = poisson-poisson@constraints.T@np.linalg.inv(constraints@poisson@constraints.T)@constraints@poisson
        relational = observable@dirac@observable.T
        assert np.linalg.norm(relational-poisson[:4,:4])<1e-12
        rows.append({"beta":beta,"bare_shear_bracket":float(dirac[0,1]),
                     "relational_shear_bracket":float(relational[0,1])})
    z1,z2,q,p = sp.symbols("z1 z2 q p")
    cap1,cap2 = z1*z2+q*z1,z2**2/2+q
    x = sp.Matrix([z1,z2,q,p])
    a,b = [sp.Matrix([sp.diff(f,v) for v in x]) for f in (cap1,cap2)]
    multi_bracket = sp.factor((a.T@sp.Matrix(poisson[:4,:4]).applyfunc(sp.nsimplify)@b)[0])
    assert multi_bracket != 0
    return {"single_constraint":rows,"example_two_cap_constraint_bracket":str(multi_bracket)}


def geometric_cycle():
    R = sp.Rational
    points = sp.zeros(1,4).col_join(sp.diag(1,2,3,4)).col_join(sp.Matrix([
        [R(2,19),R(6,19),R(3,19),R(16,19)],[R(7,11),R(8,13),R(5,7),R(9,10)]]))
    affine = sp.ones(7,1).row_join(points)
    templates = []
    for cell in combinations(range(7),5):
        outside = sorted(set(range(7))-set(cell))
        diff = sp.eye(7)[outside,:]-affine[outside,:]@affine[list(cell),:].inv()@sp.eye(7)[list(cell),:]
        templates.append((cell,diff[:,5:]))
    phases = {}
    for theta in np.linspace(0,2*np.pi,520,endpoint=False):
        height = sp.Matrix([round(100000*np.cos(theta)),round(100000*np.sin(theta))])
        vals = [(cell,diff@height) for cell,diff in templates]
        if all(all(val) for cell,val in vals):
            cells = frozenset(cell for cell,val in vals if all(x>0 for x in val))
            phases.setdefault(cells,list(map(int,height)))
    meshes = list(phases)
    boundary = [0,1,2,3,4,6]
    hessians,pivots,moves = [],[],[]
    for index,cells in enumerate(meshes):
        other = meshes[(index+1)%len(meshes)]
        removed,added = cells-other,other-cells
        region = sorted(set().union(*map(set,removed|added)))
        assert len(region)==6
        circuit = affine[region,:].T.nullspace()[0]
        expected = {frozenset(tuple(y for y in region if y!=x)
                              for x,v in zip(region,circuit) if sp.sign(v)==side)
                    for side in [-1,1]}
        assert {removed,added}==expected
        moves.append([len(removed),len(added)])
        k = stiffness(points,sorted(cells))
        effective,interior = k.extract(boundary,boundary),k[5,5]
        if interior:
            coupling = k.extract(boundary,[5])
            effective -= coupling@coupling.T/interior
        pivots.append(interior or sp.Integer(1))
        hessians.append(effective)
    assert any(sorted(move)==[2,4] for move in moves) and [3,3] in moves
    ranks = [(hessians[(i+1)%len(meshes)]-h).rank() for i,h in enumerate(hessians)]
    assert set(ranks)=={0,1}
    assert sp.prod(pivots[i]/pivots[(i+1)%len(meshes)] for i in range(len(meshes)))==1
    sample = sp.Matrix([0,0,0,0,0,1])
    energies = [str((sample.T@h@sample)[0]/2) for h in hessians]
    assert len(set(energies))>1
    return {"moves":moves,"rational_heights":list(phases.values()),"boundary_jump_ranks":ranks,
            "nonaffine_boundary_energies":energies,"interior_pivots":list(map(str,pivots))}


if __name__ == "__main__":
    print(json.dumps({"matter_source":matter_source(),"fcc_ward_measure":ward_and_measure(),
                      "nonlinear_cap":nonlinear_cap(),"geometric_cycle":geometric_cycle()},indent=2))
