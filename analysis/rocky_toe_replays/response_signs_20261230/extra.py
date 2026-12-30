#!/usr/bin/env python3
"""Recover U(1) curvature from phase-tagged population-only exchange records."""
import itertools,json
import numpy as np
import scipy.linalg as la
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form

def heawood():
    return sorted((i,7+j) for i in range(7) for j in ((i+d)%7 for d in (0,1,3)))

def cycles(n,edges,L):
    neighbors=[[] for i in range(n)]
    for i,j in edges:
        neighbors[i].append(j);neighbors[j].append(i)
    result=[]
    def grow(path):
        if len(path)==L:
            if path[-1] in neighbors[path[0]] and path[1]<path[-1]:result.append(path)
            return
        for j in neighbors[path[-1]]:
            if j>path[0] and j not in path:grow(path+[j])
    for i in range(n):grow([i])
    return result

def chord_indices(n,edges):
    parent=list(range(n))
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    chords=[]
    for k,(i,j) in enumerate(edges):
        a,b=root(i),root(j)
        if a==b:chords.append(k)
        else:parent[a]=b
    return chords

def cycle_rows(edges,cs,chords):
    rows=[]
    for c in cs:
        row=[0]*len(edges)
        for i,j in zip(c,c[1:]+c[:1]):
            k=edges.index(tuple(sorted((i,j))))
            row[k]=1 if i<j else -1
        rows.append([row[k] for k in chords])
    return Matrix(rows)

def u(H,t):
    return la.expm(-1j*t*H)

def pathprod(H,path):
    return np.prod([H[j,i] for i,j in zip(path,path[1:])])

# One phase layer, exactly nine population readings.  The Fourier
# coefficient e^{i alpha - i beta} selects the interference cross term.
def phase_cross(U1,U2,i,j,k,l,dephase=0.):
    amps=U2[j,:]*U1[:,i]
    w=np.exp(2j*np.pi/3)
    c=0j
    for a,b in itertools.product(range(3),repeat=2):
        z=amps.sum()+(w**a-1)*amps[k]+(w**b-1)*amps[l]
        p=(1-dephase)*abs(z)**2+dephase*sum(abs(amps)**2)
        c+=p*w**(b-a)/9
    assert abs(c-(1-dephase)*amps[k]*amps[l].conjugate())<1e-12
    return c

# Fully tagged alternative: arbitrary simple cycles, even or odd.
# pad the shorter branch by staying at the start; every intervening pair
# of sites differs. Two phase tags per layer. Test actual dense evolution.
def general_phase_cross(H,pathA,pathB,t):
    r,s=len(pathA)-1,len(pathB)-1
    n=max(r,s)
    pa=[pathA[0]]*(n-r)+pathA
    pb=[pathB[0]]*(n-s)+pathB
    assert all(a!=b for a,b in zip(pa[1:-1],pb[1:-1]))
    U=u(H,t)
    w=np.exp(2j*np.pi/3)
    total=0j
    i,j=pa[0],pa[-1]
    for digits in itertools.product(range(3),repeat=2*(n-1)):
        v=np.eye(len(H),dtype=complex)[:,i]
        for m in range(1,n):
            v=U@v
            v[pa[m]]*=w**digits[2*(m-1)]
            v[pb[m]]*=w**digits[2*(m-1)+1]
        v=U@v
        total+=abs(v[j])**2*w**(sum(digits[1::2])-sum(digits[::2]))
    total/=3**(2*(n-1))
    exact=np.prod([U[b,a] for a,b in zip(pa,pa[1:])])*np.prod([U[b,a] for a,b in zip(pb,pb[1:])]).conjugate()
    assert abs(total-exact)<1e-11
    return total

def main():
    edges=heawood();cs=cycles(14,edges,6);ch=chord_indices(14,edges)
    assert len(cs)==28 and len(ch)==8
    A=cycle_rows(edges,cs,ch)
    S=smith_normal_form(A,domain=ZZ)
    smith=[abs(int(S[i,i])) for i in range(8)]
    assert smith==[1]*8
    # Sixcycles generate integral cycle lattice; find explicit integer
    # inversion using a unimodular 8-row minor rather than just rational rank.
    rows=list(A.tolist())
    basis=None
    rng=np.random.default_rng(2095)
    for trial in range(1000):
        ids=sorted(rng.choice(len(cs),size=8,replace=False))
        B=A[ids,:]
        if abs(B.det())==1:basis=ids;break
    assert basis is not None
    inverse=np.array(A[basis,:].inv().tolist(),dtype=int)
    times=[.12,.06,.03]
    maxpass=0.;maxgauge=0.;maxphase=0.;maxrecon=0.;errors={str(t):[] for t in times}
    samples=[]; extrap_errors=[]; dephase_residual=0.
    for seed in range(5):
        rg=np.random.default_rng(seed+5301)
        H=np.zeros((14,14),complex)
        mag=rg.uniform(.65,1.35,len(edges))
        phi=rg.uniform(-np.pi,np.pi,len(edges))
        # gauge fix tree: native cycle coordinates are chord phases
        Hphi=np.zeros(len(edges));Hphi[ch]=phi[ch]
        for (i,j),a,p in zip(edges,mag,Hphi):
            H[j,i]=a*np.exp(1j*p);H[i,j]=H[j,i].conjugate()
        D=np.diag(np.exp(1j*rg.uniform(-np.pi,np.pi,14)))
        Hg=D@H@D.conjugate().T
        prev=None
        for t in times:
            U=u(H,t);V=u(H,2*t);Ug=u(Hg,t);Vg=u(Hg,2*t)
            Ur=u(H.conjugate(),t);Vr=u(H.conjugate(),2*t)
            maxpass=max(maxpass,np.max(abs(abs(U)**2-abs(Ur)**2)))
            e=[];angles=[];Ratios=[]
            for c in cs:
                pa=c[:4]; pb=[c[0],c[5],c[4],c[3]]
                i,j,k,l=c[0],c[3],c[1],c[5]
                exact=pathprod(H,pa)*pathprod(H,pb).conjugate()
                cross=phase_cross(U,V,i,j,k,l)
                crossg=phase_cross(Ug,Vg,i,j,k,l)
                crossr=phase_cross(Ur,Vr,i,j,k,l)
                for d in (.3,1.):
                    cd=phase_cross(U,V,i,j,k,l,d)
                    dephase_residual=max(dephase_residual,abs(cd-(1-d)*cross))
                maxgauge=max(maxgauge,abs(cross-crossg))
                maxphase=max(maxphase,abs(crossr-cross.conjugate()))
                tilde=cross/(4*t**6)
                Ratios.append(tilde/exact)
                e.append(abs(tilde/exact-1))
                angles.append(np.angle(tilde))
            errors[str(t)].append(max(e))
            if prev is not None:extrap_errors.append(float(max(abs((4*np.array(Ratios)-prev)/3-1))))
            prev=np.array(Ratios)
            # Recover chord phases modulo 2pi by integer inverse.
            pred=inverse@np.array(angles)[basis]
            recon=np.max(abs(np.angle(np.exp(1j*(pred-Hphi[ch])))))
            if t==times[-1]:maxrecon=max(maxrecon,recon)
            if seed==0 and t==times[-1]:
                samples=[float(x) for x in np.angle(np.exp(1j*(pred-Hphi[ch])))]
    assert maxpass<1e-12 and maxgauge<1e-12 and maxphase<1e-12
    errs=[max(errors[str(t)]) for t in times]
    assert errs[-1]<.02 and all(errs[i+1]<.3*errs[i] for i in range(2))
    # General tagged cycle rule (triangle, square, pentagon, hexagon,
    # heptagon), with onsite potentials deliberately included.
    general=[]
    for L in (3,4,5,6,7):
        H=np.diag(np.linspace(-.3,.2,L)).astype(complex)
        for i in range(L):
            j=(i+1)%L
            H[j,i]=np.exp(1j*(.13+.17*i));H[i,j]=H[j,i].conjugate()
        r=L//2;s=L-r
        pa=list(range(r+1));pb=[0]+list(range(L-1,r-1,-1))
        exact=pathprod(H,pa)*pathprod(H,pb).conjugate()
        val=general_phase_cross(H,pa,pb,.08)
        relative=val/((-1j)**r*(1j)**s*.08**L*exact)
        assert abs(relative-1)<.15
        general.append(dict(length=L,phases=3**(2*(max(r,s)-1)),relative_error=float(abs(relative-1))))
    return dict(heawood_vertices=14,edges=21,cycles=28,chords=ch,cycle_lattice_smith=smith,
        unimodular_basis=[int(x) for x in basis],inverse=inverse.tolist(),
        five_weight_fields=5,heawood_phase_measurements=5*3*28*9*5,
        passive_conjugation_residual=float(maxpass),pulse_gauge_invariance_residual=float(maxgauge),
        pulse_conjugation_residual=float(maxphase),
        dephase_residual=float(dephase_residual),max_Richardson_errors=[max(extrap_errors[::2]),max(extrap_errors[1::2])],
        times=times,max_wilson_complex_relative_errors=[float(x) for x in errs],
        max_chord_phase_error_at_smallest_time=float(maxrecon),
        example_chord_phase_errors=samples,general_cycles=general)
if __name__=='__main__':print(json.dumps(main(),indent=2))
