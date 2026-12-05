"""Directed transverse weak-winding certificate for uniform native m=1.5, r=2.
Depends on the pinned native_gap_roundoff.py and wilson_wall_reference.py."""
from native_gap_roundoff import *
for q in w.qs:
    _,maps,_=make_basis()
    D,de=factory(q)((0.,0.,0.))
    assert positive(D,de,5.) is not None
    for mu in (0,1):
        P=np.zeros_like(D)
        M=P.copy()
        e=w.vol[mu]
        a,b=w.ed[e]
        X,Y=maps[mu]
        ee_max=0.
        for x,y in w.xy:
            if (x,y)[mu]!=3: continue
            x1,y1=((x+1)%4,y) if mu==0 else (x,(y+1)%4)
            i=12*w.b_lut[x,y]+2*w.bi[a]
            j=12*w.b_lut[x1,y1]+2*w.bi[b]
            flux=-q*y/8 if mu==0 else q*x/2
            z,ze=phase(flux)
            ee_max=max(ee_max,us(um(ze,42),um(32,U,42)))
            P[i:i+2,j:j+2]=X*z
            M[j:j+2,i:i+2]=Y*z.conjugate()
        ix=np.flatnonzero(np.max(abs(P)+abs(M),axis=0)>0)
        r=len(ix)
        assert r==16
        V=np.c_[P[:,ix],M[:,ix]]
        R=la.solve(D,V,check_finite=False)
        res=product_error(D,R,V,V-D@R)
        # Each source stencil column is present on no more than two rows.
        # Rectangular source error, residual error and Schur matrix error.
        Rerr=up(us(um(up(math.sqrt(V.size)),res),um(up(math.sqrt(V.size)),ee_max),um(de,opupper(R)))/5.)
        A,C=np.split(R[ix,:],2,axis=1)
        worst=0.
        for k in range(64):
            z,ze=phase(k/32.)
            G=np.eye(r)+(z-1)*A+(z.conjugate()-1)*C
            Ger=us(um(4,Rerr),um(ze,us(opupper(A),opupper(C),um(2,Rerr))),
                   um(64,U,r,us(1,ma(A),ma(C),ma(G))))
            assert positive(G,Ger,.01) is not None
            Q,F,U0=la.lu(G,check_finite=False)
            # Q is an exact permutation: left application is exact.
            target=Q.T@G
            gap_err=us(Ger,um(r,product_error(F,U0,target,target-F@U0)))
            # determinant(Q F U0)/det(G_exact) differs from 1 by at
            # most (1+gap_err/.01)^r - 1. Compute the LU determinant
            # in directed complex interval arithmetic.
            perm=Q.argmax(axis=0)
            parity=sum(int(perm[i]>perm[j]) for i in range(r) for j in range(i+1,r))%2
            gprod=iv.mpc((-1)**parity)
            for t in U0.diagonal():
                gprod*=iv.mpc(float(t.real),float(t.imag))
            d0=up(abs(gprod-1).b)
            a0=up(((1+iv.mpf(gap_err)/iv.mpf(.01))**r-1).b)
            bound=up(us(d0,a0)/down(1-a0))
            worst=max(worst,bound)
        # det(I+(z-1)A+(z^-1-1)C) has degree support [-16,16].
        # Grid Fourier is exact for all coefficients. Sample error vs 1
        # bounds each coefficient of the difference; a factor of 33
        # gives the strict Rouché margin on the entire circle.
        assert um(2*r+1,worst)<1
        print('CERTIFIED',q,mu,'winding zero','sample disc',worst,
              'circle disc upper',um(2*r+1,worst),flush=True)
