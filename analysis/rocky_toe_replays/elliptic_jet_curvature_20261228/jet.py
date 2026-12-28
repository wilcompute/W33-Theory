"""Degree-three theta jets. Reproduce with python jet.py > results.json (NumPy)."""
import json
import math
import numpy as np


def jets(z, tau, order=2, cutoff=7):
    # Gaussian frame, triangularly equivalent to the holomorphic jets.
    z = np.asarray(z)[..., None, None]
    m = np.arange(-cutoff, cutoff+1) + np.arange(3)[:, None]/3
    B = 6*np.pi/tau.imag
    e = np.exp(3j*np.pi*m*(tau*m+2*z)-B*z.imag**2/2)
    v = 1j*(6*np.pi*m+B*z.imag)/np.sqrt(B)
    return np.stack([(e*v**d).sum(axis=-1)/np.sqrt(math.factorial(d))
                     for d in range(order+1)], axis=-2)


def metric(z, tau):
    h = jets(z, tau)
    r = abs(np.linalg.qr(h.swapaxes(-1, -2), mode='r').diagonal(axis1=-2, axis2=-1))
    a, b, c = np.moveaxis(r, -1, 0)
    return 6*np.pi/tau.imag*(b/a)**2, a*c/b**2


def grid(tau, n):
    # Integrate over one magnetic cell in strips. Midpoints avoid flexes for even n.
    x = (np.arange(n)+.5)/(3*n)
    g, R = np.concatenate([np.stack(metric(u[:, None]+tau*x, tau))
                           for u in np.array_split(x, n//16)], axis=1)
    L = np.log(R)
    assert abs(g.mean()-3*np.pi/tau.imag) < 1e-8
    assert abs(np.average(R**2, weights=g)-1) < 1e-8
    return dict(n=n, rms=float(np.mean(L**2)**.5), mean_FS=float(np.average(L, weights=g)),
                mean_R2_FS=float(np.average(R**2, weights=g)),
                area=float(g.mean()*tau.imag), flat_fraction_abs_logR_lt_025=float((abs(L)<.025).mean()))


def curvature(z, tau, h=.0003):
    def f(w):
        return np.log(metric(w, tau)[0])
    lap = sum(-f(z+2*u)+16*f(z+u)-30*f(z)+16*f(z-u)-f(z-2*u)
              for u in (h, 1j*h))/(12*h*h)
    g, R = metric(z, tau)
    return float(np.max(abs(-lap/(2*g)-4*(1-R**2))))


def spectrum(z, tau, cutoff=7, order=8):
    H = jets(z, tau, order, cutoff)
    out = []
    for t in (3., 5., 2*np.pi, 8.):
        A = H*np.exp(-t*np.arange(len(H)))[:, None]
        s = np.linalg.svd(H.conj().T@A, compute_uv=False)
        out.append([float(t), *np.log(s[:-1]/s[1:]).tolist()])
    return out


def hesse(tau):
    v = jets(0,tau)[0]
    lam = sum(v**3)/(3*np.prod(v))
    p = (1+tau)/6
    a,b,c = abs(np.diag(np.linalg.qr(jets(p,tau,3)[[0,1,3]].T)[1]))
    C = 8/np.sqrt(3)*abs(lam**3-1)/(2+abs(lam)**2)**2
    assert abs(c*a*a/b**3-C)<1e-12
    # Crossover of the smallest eigenvalue on the scale delta ~ sqrt(alpha).
    rows = []
    for t in (4.,6.,8.):
        alpha = np.exp(-t)
        for u in (0, 1, 2, 1j):
            z = p+u*np.sqrt(alpha*tau.imag/(18*np.pi))
            H = jets(z,tau,8)
            A = H*np.exp(-t*np.arange(len(H)))[:,None]
            val = np.linalg.svd(H.conj().T@A,compute_uv=False)[-1]
            ratio = val/(alpha**3*c*c*(1+abs(u)**2))
            rows.append([t,str(u),float(ratio)])
            if t==8:
                assert abs(ratio-1)<.01
    return dict(lambda_parts=[float(lam.real),float(lam.imag)],C=float(C),crossover=rows)


def check(tau):
    p = (1+tau)/6
    flex = np.array([p+(a+b*tau)/3 for a in range(3) for b in range(3)])
    F = jets(flex, tau, 3)
    assert all(np.linalg.matrix_rank(h[:3], tol=1e-10)==2 and
               np.linalg.matrix_rank(h, tol=1e-10)==3 for h in F)
    V = F[:, 0]/np.linalg.norm(F[:, 0], axis=1)[:, None]
    sic = float(abs(abs(V@V.conj().T)**2-(.25+.75*np.eye(9))).max())
    assert sic < 1e-12
    z = np.array([.013+.021j, .11+.09*tau, .26+.27*tau, p])
    err = curvature(z, tau)
    assert err < 2e-6
    ordinary, special = spectrum(z[1], tau), spectrum(p, tau)
    for rows, expected in ((ordinary, [1,1]), (special, [1,2])):
        slope = (np.array(rows[-1][1:])-rows[-2][1:])/(8-2*np.pi)
        assert np.max(abs(slope-expected)) < .025
    R = metric(z[1], tau)[1]
    assert abs(ordinary[-1][1]-ordinary[-1][2]-2*np.log(R)) < .01
    return dict(hesse=hesse(tau),sic_error=sic, curvature_error=err, generic=ordinary, flex=special,
                generic_limit=float(2*np.log(R)), grid=[grid(tau,n) for n in (96,192,384)])


if __name__ == '__main__':
    print(json.dumps({name:check(t) for name,t in
                      [('square',1j), ('hex',np.exp(1j*np.pi/3)), ('long',2j)]}, indent=2))
