#!/usr/bin/env python3
"""Exact compact fermionic sign obstruction and finite-density transverse response."""
import itertools,math,json
import numpy as np
from scipy.linalg import eigvalsh,eigh,expm
from scipy.optimize import brentq

def compact_ring(U,K,h,R,phi,fermion=True):
    bg=np.array([1,0,1,0]);states=[]
    for sites in itertools.combinations(range(4),2):
      occ=np.array([int(i in sites) for i in range(4)])
      q=bg-occ;fix=np.cumsum(q)
      for n in range(-R,R+1):
        e=fix+n
        if max(abs(e))<=R:states.append((sites,tuple(e)))
    ids={x:i for i,x in enumerate(states)};n=len(states)
    H=np.zeros((n,n),complex);H[np.diag_indices(n)]=[U/2*np.dot(e,e)+K for _,e in states]
    # explicit physical transition maps
    for i,(sites,e) in enumerate(states):
      occ=set(sites);ep=tuple(a+1 for a in e)
      if (sites,ep) in ids:
        j=ids[(sites,ep)];H[j,i]-=K/2;H[i,j]-=K/2
      for l in range(4):
        a,b=l,(l+1)%4
        if a not in occ or b in occ:continue
        new=tuple(sorted((occ-{a})|{b}));ep=list(e);ep[l]+=1
        dest=(new,tuple(ep))
        if dest not in ids:continue
        # CAR sign from annihilation c_a then creation c_b
        s=(-1)**(sum(x<a for x in occ)+sum(x<b for x in occ-{a})) if fermion else 1
        assert s==(-1 if fermion and l==3 else 1)
        j=ids[dest];amp=-h*s*np.exp(1j*phi*(l==3))
        H[j,i]+=amp;H[i,j]+=amp.conjugate()
        q2=bg-np.array([int(x in new) for x in range(4)])
        ee=np.array(ep);assert np.array_equal(ee-np.roll(ee,1),q2)
    assert np.max(abs(H-H.conj().T))<1e-12
    # connected graph from actual nonzero transitions
    adj=abs(H-np.diag(np.diag(H)))>1e-12;seen={0};stack=[0]
    while stack:
        v=stack.pop()
        for w in np.flatnonzero(adj[v]):
            if int(w) not in seen:seen.add(int(w));stack.append(int(w))
    assert len(seen)==n
    vals=eigvalsh(H)
    if fermion and abs(phi-np.pi)<1e-9:
        A=H-np.diag(np.diag(H));assert max(abs(A.imag.ravel()))<1e-10 and max(A.real.ravel())<=1e-12
    # signed frustrated cycle in exact physical graph at phi=0
    occ={0,2};e=[0,0,0,0];path=[ids[(tuple(sorted(occ)),tuple(e))]]
    for a,b in [(0,1),(2,3),(1,2),(3,0)]:
        occ.remove(a);occ.add(b);e[a]+=1;path.append(ids[(tuple(sorted(occ)),tuple(e))])
    path.append(path[0])
    hol=1+0j
    for i,j in zip(path,path[1:]):
        amp=-H[j,i]/abs(H[j,i]);hol*=amp
    assert abs(hol-(np.exp(1j*phi)*(-1 if fermion else 1)))<1e-10
    return vals[0],vals[1]-vals[0],n,len(seen),[float(hol.real),float(hol.imag)]

def ring_tests():
    out=[]
    for U,K,h in [(1,.2,1),(1,1,1),(1,4,1),(.2,1,1),(4,1,1),(1,1,.2),(1,1,2),(1,8,2)]:
      for R in [4,8]:
        fs=[compact_ring(U,K,h,R,p,True) for p in [0,.1,.5,np.pi/2,np.pi]]
        bs=[compact_ring(U,K,h,R,p,False) for p in [0,np.pi]]
        assert fs[0][0]>fs[-1][0]+1e-10 and all(x[0]>=fs[-1][0]-1e-10 for x in fs)
        assert abs(fs[-1][0]-bs[0][0])<1e-10
        assert abs(fs[0][0]-bs[-1][0])<1e-10
        out.append(dict(U=U,K=K,h=h,R=R,physical_states=fs[0][2],connected_states=fs[0][3],
          phases=[0,.1,.5,np.pi/2,np.pi],fermion_energies=[float(x[0]) for x in fs],
          fermion_flux_zero_minus_pi=float(fs[0][0]-fs[-1][0]),
          fermion_zero_phi_curvature_approx=float(2*(fs[1][0]-fs[0][0])/.1**2),
          fermion_pi_gap=fs[-1][1],flux_zero_cycle_holonomy=fs[0][-1],flux_pi_cycle_holonomy=fs[-1][-1],
          hard_core_boson_energies=[float(x[0]) for x in bs]))
    return out

def polarization(L,mu,t=1.,g=.8,c=3.):
    n=L**3; p=2*np.pi*np.arange(L)/L
    cx=np.cos(p)[:,None,None];cy=np.cos(p)[None,:,None];cz=np.cos(p)[None,None,:]
    E=-2*t*(cx+cy+cz);occ=E<mu
    D=float(2*t*np.sum(occ*cy)/n)
    if not (0<occ.sum()<n):raise ValueError('nontrivial filling required')
    assert abs(D+E[occ].sum()/(3*n))<1e-12
    assert D>0
    results=[]
    for step in [1,2]:
      k=2*np.pi*step/L; shift=np.roll(E,-step,axis=0);nextocc=np.roll(occ,-step,axis=0)
      de=shift-E;J2=4*t*t*np.broadcast_to(np.sin(p)[None,:,None]**2,E.shape)
      mask=occ&~nextocc; gaps=de[mask];mat=J2[mask];assert np.all(gaps>0)
      weights=2*gaps*mat/n;W=float(weights.sum());W2=float(np.sum(occ*4*t*cx*(1-math.cos(k))*J2)/n)
      assert abs(W-W2)<1e-11
      maxgap=4*t*abs(math.sin(k/2));assert max(gaps,default=0)<=maxgap+1e-12
      Wbound=16*t**3*occ.mean()*(1-math.cos(k));assert W<=Wbound+1e-12
      def Pi(w):return D+float(np.sum(weights/(w*w-gaps*gaps)))
      lam=4*math.sin(k/2)**2
      # exterior-band root above bound. when c>2t, bare photon frequency is outside all particle-hole energies.
      bare=c*math.sqrt(lam);assert bare>maxgap
      root=brentq(lambda w:w*w-c*c*lam-g*Pi(w),bare,math.sqrt(c*c*lam+g*D)+2)
      low=math.sqrt(c*c*lam+g*D)
      upper=math.sqrt(c*c*lam+g*D+g*W/(low*low-maxgap*maxgap))
      assert low<=root+1e-10 and root<=upper+1e-10
      static=float(D-np.sum(weights/(gaps*gaps)))
      chi_density=float(2*np.sum(1/gaps)/n)
      partial_slices=int(np.count_nonzero(np.any(occ,axis=0)&~np.all(occ,axis=0)))
      density_lower=2*partial_slices/(n*maxgap) if step==1 else 0.
      assert chi_density+1e-12>=density_lower
      screened=g/(lam+g*chi_density)
      stability=c*c*lam+g*static
      # Exact reciprocal star-oscillator model of the quadratic kernel.
      # For U=1, offdiag stiffness sqrt(g * particle-hole weight).
      star_error=None;star_residue_error=None
      if L==16:
          A=np.zeros((1+len(gaps),1+len(gaps)))
          A[0,0]=c*c*lam+g*D
          A[1:,1:]=np.diag(gaps*gaps)
          A[0,1:]=A[1:,0]=np.sqrt(g*weights)
          assert stability>0
          vv,ww=eigh(A,subset_by_index=[len(gaps),len(gaps)])
          star_error=abs(math.sqrt(vv[0])-root)
          expect=1/(1+g*np.sum(weights/(root*root-gaps*gaps)**2))
          star_residue_error=abs(float(ww[0,0]**2)-expect)
          assert star_error<1e-10 and star_residue_error<1e-10
      
      # first pole residue in quadratic photon Green D_A=U/[w²−c²λ−gPi]
      # relative to oscillator residue at same frequency is [1−g dPi/d(w²)]^{-1}
      z=1/(1+g*np.sum(weights/(root*root-gaps*gaps)**2))
      results.append(dict(k=k,step=step,particle_hole_count=int(mask.sum()),max_particle_hole=float(max(gaps,default=0)),particle_hole_bound=maxgap,
          W=W,W_identity_error=abs(W-W2),W_bound=Wbound,kernel_at_vacuum_light_frequency=Pi(bare),
          static_kernel=static,plasma_root=root,plasma_root_lower=low,plasma_root_upper=upper,
          predicted_zero_momentum_plasma_gap=math.sqrt(g*D),photon_relative_residue=float(z),
          magnetic_residue_Lscaled=L*lam*float(z)/(2*root),
          static_density_response=chi_density,partial_slice_count=partial_slices,density_response_lower=density_lower,
          screened_coulomb_kernel=screened,unscreened_coulomb_kernel=g/lam,quadratic_stability=stability,
          star_oscillator_root_error=star_error,star_oscillator_residue_error=star_residue_error))
    return dict(L=L,mu=mu,t=t,g=g,c=c,N=n,filled=int(occ.sum()),rho=float(occ.mean()),D=D,results=results)

# Independent exact many-flavor bounded-path influence functional for a small
# finite one-particle band, using grand canonical determinant and finite beta.
def influence_control():
    L=3;n=L*L;t=1.;mu=-.37
    H0=np.zeros((n,n),complex);edges=[]
    ind=np.arange(n).reshape(L,L)
    for x in range(L):
      for y in range(L):
        for a in range(2):
          i=ind[x,y];j=ind[(x+1)%L,y] if a==0 else ind[x,(y+1)%L]
          f=(math.sqrt(2/n)*math.cos(2*np.pi*x/L)) if a==1 else 0
          H0[i,j]-=t;H0[j,i]-=t;edges.append((i,j,f))
    H0-=mu*np.eye(n)
    dts=[.3,.4,.5,.4,.3];Avals=[.7,-.2,.45,-.2,.7];beta=sum(dts)
    def logZ(z):
      prod=np.eye(n,dtype=complex)
      for dt,A in zip(dts,Avals):
        H=np.zeros((n,n),complex)
        for i,j,f in edges:
          zeta=np.exp(1j*z*A*f);H[i,j]-=t*zeta;H[j,i]-=t*zeta.conjugate()
        H-=mu*np.eye(n);prod=expm(-dt*H)@prod
      sgn,lg=np.linalg.slogdet(np.eye(n)+prod)
      assert abs(sgn-1)<1e-10
      return float(lg)
    base=logZ(0.)
    # Analytic second Taylor coefficient of the palindromic product (avoid cancelling
    # almost identical log determinants in a finite difference). The three-by-three block
    # exponential returns its order 0,1,2 coefficients exactly up to matrix arithmetic.
    P0=np.eye(n,dtype=complex);P1=np.zeros((n,n),complex);P2=P1.copy()
    for dt,A in zip(dts,Avals):
        H1=np.zeros_like(H0);H2=np.zeros_like(H0)
        for i,j,f in edges:
            H1[i,j]-=1j*t*A*f; H1[j,i]+=1j*t*A*f
            H2[i,j]+=t*(A*f)**2/2; H2[j,i]+=t*(A*f)**2/2
        Z=np.zeros_like(H0);B0=-dt*H0; B1=-dt*H1; B2=-dt*H2
        ex=expm(np.block([[B0,B1,B2],[Z,B0,B1],[Z,Z,B0]]))
        E0,E1,E2=ex[:n,:n],ex[:n,n:2*n],ex[:n,2*n:]
        P0,P1,P2=E0@P0,E0@P1+E1@P0,E0@P2+E1@P1+E2@P0
    R1=np.linalg.solve(np.eye(n)+P0,P1);R2=np.linalg.solve(np.eye(n)+P0,P2)
    coeff=float(np.trace(R2-R1@R1/2).real)
    out=[]
    for M in [1,4,16,64,256,1024]:
      val=M*(logZ(1/math.sqrt(M))-base)
      out.append(dict(flavors=M,scaled_log_influence=val,quadratic_limit_estimate=coeff,absolute_error=abs(val-coeff)))
    return out

if __name__=='__main__':
    rings=ring_tests()
    polar=[polarization(L,mu) for L in [16,32,64,96,128] for mu in [-4.1,-2.3,.1]]
    print(json.dumps(dict(compact_fermionic_rings=rings,free_fermion_transverse_kernels=polar,
         bounded_path_large_flavor_control=influence_control(),
         ring_basis_total=sum(r['physical_states'] for r in rings),
         fermion_momentum_volume_total=sum(r['N'] for r in polar)),indent=2))
