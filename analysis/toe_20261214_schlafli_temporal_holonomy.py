"""Five independent TOE controls. Run with Python/NumPy/SciPy."""
import itertools as it
from collections import Counter, deque
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigvalsh
from scipy.integrate import solve_ivp

J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]],dtype=int)
V=np.array(list(it.product(range(3),repeat=4)),dtype=int)
P=np.array([v for v in V if any(v) and v[np.flatnonzero(v)[0]]==1])
I={tuple(v):i for i,v in enumerate(P)}
pairs=list(it.combinations(range(4),2))
def norm(v): return tuple(v*int(v[np.flatnonzero(v)[0]])%3)
def rank(A):
    A=np.array(A,dtype=int).copy()%3; k=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[k:,j])
        if not len(nz): continue
        i=k+nz[0]; A[[k,i]]=A[[i,k]]; A[k]=A[k]*A[k,j]%3
        mask=np.arange(len(A))!=k
        A[mask]=(A[mask]-A[mask,j,None]*A[k])%3; k+=1
        if k==len(A): break
    return k
def spectrum(A):
    return {str(float(k)):int(v) for k,v in sorted(Counter(np.round(eigvalsh(A),9)).items())}
def geometry():
    # Generate planes by direct span of all pairs of projective vectors.
    allplanes=sorted({tuple(sorted(I[norm((a*v+b*w)%3)] for a,b in [(1,0),(0,1),(1,1),(1,2)]))
                      for v,w in it.combinations(P,2)})
    planes=[l for l in allplanes if P[l[0]]@J@P[l[1]]%3]
    assert len(allplanes)==130 and len(planes)==90
    lookup={l:i for i,l in enumerate(planes)}
    comp=[lookup[tuple(j for j,v in enumerate(P) if all(v@J@P[k]%3==0 for k in l))] for l in planes]
    assert all(comp[comp[i]]==i and comp[i]!=i for i in range(90))
    masks=[sum(1<<j for j in l) for l in planes]
    by=[[i for i,l in enumerate(planes) if j in l] for j in range(40)]
    full=(1<<40)-1; spreads=[]
    def rec(covered,sel):
        if covered==full: spreads.append(tuple(sorted(sel))); return
        # fixed first uncovered point, independent of minimum-branch heuristic.
        j=next(j for j in range(40) if not covered>>j&1)
        for i in by[j]:
            if not masks[i]&covered: rec(covered|masks[i],sel+[i])
    rec(0,[])
    assert len(spreads)==459 and len(set(spreads))==459
    closed=[s for s in spreads if tuple(sorted(comp[i] for i in s))==s]
    assert len(closed)==27
    B=np.array([[int(not set(s)&set(t)) for t in closed] for s in closed],int)
    assert np.all(B.sum(1)==16) and np.array_equal(B@B,16*np.eye(27,dtype=int)+10*B+8*(np.ones((27,27),int)-np.eye(27,dtype=int)-B))
    tris=[t for t in it.combinations(range(27),3) if all(B[i,j]==0 for i,j in it.combinations(t,2))]
    assert len(tris)==45 and all(sum(i in t for t in tris)==5 for i in range(27))
    G=[(np.eye(4,dtype=int)+t*np.outer(v,J@v))%3 for v in P for t in [1,2]]
    perms=[np.array([lookup[tuple(sorted(I[norm(g@P[k]%3)] for k in l))] for l in planes]) for g in G]
    unseen=set(spreads); orbits=[]
    while unseen:
        s=min(unseen); q=[s]; reached={s}
        for x in q:
            for pm in perms:
                y=tuple(sorted(int(pm[i]) for i in x))
                if y not in reached: reached.add(y); q.append(y)
        unseen-=reached
        orbits.append({"size":len(reached),"stabilizer":51840//len(reached),"complement_in_orbit":tuple(sorted(comp[i] for i in s)) in reached})
    assert sorted(o["size"] for o in orbits)==[27,216,216]
    A=np.zeros((90,90),int)
    for pm in perms:A[np.arange(90),pm]+=1
    assert np.all(A.sum(1)==80) and np.array_equal(A,A.T)
    # Schreier chart transports and closed-path holonomy, using BFS sections.
    R={0:np.eye(4,dtype=int)}; q=[0]
    for i in q:
        for g,pm in zip(G,perms):
            j=int(pm[i])
            if j not in R:R[j]=g@R[i]%3; q.append(j)
    def inv(g): return -J@g.T@J%3
    hol={tuple((inv(R[int(pm[i])])@g@R[i]%3).ravel()) for i in q for g,pm in zip(G,perms)}
    # Greedy generator closure; every observed holonomy must lie in resulting subgroup.
    eye=np.eye(4,dtype=int); gens=[]; closure={tuple(eye.ravel())}
    for h in sorted(hol):
        if h in closure: continue
        gens.append(np.array(h).reshape(4,4)); queue=[eye]; closure={tuple(eye.ravel())}
        for x in queue:
            for g in gens:
                y=g@x%3; key=tuple(y.ravel())
                if key not in closure:closure.add(key);queue.append(y)
    assert len(closure)==576 and len(R)==90
    # All 90 chart direct sum multiplicities and ten-chart balance.
    incidence=np.array([[int(j in l) for j in range(40)] for l in planes])
    weighted=incidence+8*incidence[comp]
    assert np.all(weighted.sum(0)==81)
    assert all(np.all(weighted[list(s)].sum(0)==9) for s in spreads)
    return {"planes":len(planes),"spreads":len(spreads),"closed_spreads":len(closed),
            "orbits":orbits,"schlafli_spectrum":spectrum(B),"GQ24_triples":len(tris),
            "chart_transfer_spectrum":spectrum(A),"Schreier_distinct":len(hol),"holonomy_order":len(closure),
            "holonomy_generators":len(gens),"example_closed_spread":[planes[i] for i in closed[0]]}

def temporal():
    # g_spatial=a(t)^-2 I, unit lapse, equal layer durations .5.
    def M(a,k):
        w=a*k; rho=a**-3; s=np.sin(w/2); c=np.cos(w/2)
        return np.array([[c,s/(rho*w)],[-rho*w*s,c]])
    rows=[]
    for k in [.1,.03,.01,.003,2.0]:
        T=M(2,k)@M(1,k); tr=np.trace(T)/2
        expected=np.cos(k/2)*np.cos(k)-17/8*np.sin(k/2)*np.sin(k)
        assert abs(tr-expected)<1e-12 and abs(np.linalg.det(T)-1)<1e-12
        rows.append({"k":k,"half_trace":float(tr),"stable":bool(abs(tr)<=1),
                     "scalar_speed":float(np.arccos(tr)/k) if abs(tr)<=1 else None,
                     "growth_per_period":float(np.arccosh(abs(tr))) if abs(tr)>1 else 0})
    assert abs(rows[3]["scalar_speed"]-np.sqrt(27/8))<1e-5 and not rows[-1]["stable"]
    # Smooth periodic scale a(t)=1.5+.5cos(2pi t); compare Floquet matrices.
    # R=6[-a''/a+3(a'/a)^2] in proper time for scale factor 1/a.
    def smooth(k,xi):
        def ode(t,vec):
            a=1.5+.5*np.cos(2*np.pi*t); ap=-np.pi*np.sin(2*np.pi*t); app=-2*np.pi**2*np.cos(2*np.pi*t)
            R=6*(-app/a+3*(ap/a)**2)
            A=np.array([[0,a**3],[-k*k/a-xi*R/a**3,0]])
            return (A@vec.reshape(2,2)).ravel()
        T=solve_ivp(ode,[0,1],np.eye(2).ravel(),rtol=1e-10,atol=1e-12).y[:,-1].reshape(2,2)
        return float(np.trace(T)/2)
    smoothrows=[]
    for k in [.03,.2,1.,2.,3.]:
        m=smooth(k,0); c=smooth(k,1/6); expected=np.cos(1.5*k)
        assert abs(c-expected)<1e-8
        smoothrows.append({"k":k,"minimal_half_trace":m,"conformal_half_trace":c,"photon_half_trace":float(expected)})
    return {"photon_speed":1.5,"minimal_scalar_speed_limit":float(np.sqrt(27/8)),"layers":rows,"smooth":smoothrows}

def exchange():
    def pf(v): return (v[0]*v[5]-v[1]*v[4]+v[2]*v[3])%3
    def mat(v):
        A=np.zeros((4,4),int)
        for x,(i,j) in zip(v,pairs):A[i,j]=x;A[j,i]=-x
        return A%3
    def key(A):return tuple(int(A[i,j]%3) for i,j in pairs)
    F=np.column_stack([np.eye(4,dtype=int),-np.ones(4,dtype=int)])%3
    states=[v for v in it.product(range(3),repeat=6) if pf(v)]; index={v:i for i,v in enumerate(states)}
    results={}
    for name,edges in [("adjacent",[(i,i+1) for i in range(4)]),("all_pairs",list(it.combinations(range(5),2)))]:
        moves=[]
        for i,j in edges:
            for t in [1,2]:
                M=F.copy(); M[:,i]=(F[:,i]+t*(F[:,i]+F[:,j]))%3;M[:,j]=(F[:,j]-t*(F[:,i]+F[:,j]))%3
                moves.append(M[:,:4])
        A=np.zeros((len(states),len(states)),int)
        for i,v in enumerate(states):
            for m in moves:A[i,index[key(m.T@mat(v)@m)]]+=1
        assert np.array_equal(A,A.T)
        L=len(moves)*np.eye(len(A),dtype=int)-A
        ev=eigvalsh(L); ev[np.abs(ev)<1e-9]=0
        assert min(ev)>=0 and abs(sum(ev)-np.trace(L))<1e-7
        assert abs(ev@ev-np.sum(L*L))<1e-7
        times=[.03,.1,.3,1,3,10]
        ds=[float(2*t*np.sum(ev*np.exp(-t*ev))/np.sum(np.exp(-t*ev))) for t in times]
        results[name]={"zero_modes":int(sum(ev==0)),"gap":float(min(ev[ev>0])),
                       "largest_eigenvalue":float(max(ev)),"heat_spectral_dimension":list(zip(times,ds)),
                       "trace":int(np.trace(L)),"trace_square":int(np.sum(L*L))}
    assert results["adjacent"]["zero_modes"]==8 and results["all_pairs"]["zero_modes"]==2
    return results

def code_and_projection():
    # Weighted shortened RM: support x5=0,1, puncture origin.
    pts=np.array([v for v in it.product(range(3),repeat=5) if v[-1]!=2 and any(v)],int)
    w=(pts[:,-1]-2)%3
    mons=[a for a in it.product(range(3),repeat=5) if sum(a)<=2]
    M=np.array([np.prod(pts**np.array(a),axis=1)%3 for a in mons])
    assert len(pts)==161 and rank(M)==20 and rank(M[1:])==19
    # Every product of <=4 polynomials tested with nonzero weights.
    checked=0
    for k in range(1,5):
        for ix in it.combinations_with_replacement(range(len(M)),k):
            assert np.sum(w*np.prod(M[list(ix)],axis=0))%3==(2 if not any(ix) else 0)
            checked+=1
    x=(1-pts[:,0]**2)%3
    z=np.where(np.all(pts[:,2:]==0,axis=1)&(pts[:,0]!=2),np.where(pts[:,0]==0,1,2),0)
    assert np.count_nonzero(x)==53 and np.count_nonzero(z)==5 and np.all(M[1:]@z%3==0) and M[0]@z%3!=0
    # Closed T3 gauge projector over two relevant temporal holonomy coordinates.
    ys=list(it.product(range(3),repeat=2)); counts=Counter()
    for a,b,x1,x2 in it.product(range(3),repeat=4):
        hist=np.bincount([(a*b*(x1*y1+x2*y2))%3 for y1,y2 in ys],minlength=3)
        assert hist[1]==hist[2]
        amp=int(hist[0]-hist[1]); assert amp in [0,9]
        counts[amp//9]+=1
    assert counts=={1:49,0:32}
    return {"code":{"n":161,"k":1,"dX":53,"dZ":5,"X_rank":19,"Z_rank":141,
                    "weighted_monomial_checks":checked,"weight_counts":dict(Counter(map(int,w)))},
            "closed_gauge_projection":{"surviving":counts[1],"annihilated":counts[0],"phase_checks":81*9}}

def holonomy():
    # All subspaces S<=V; all subgroups containing Z are preimages.
    planes=sorted({tuple(sorted(I[norm((a*v+b*w)%3)] for a,b in [(1,0),(0,1),(1,1),(1,2)])) for v,w in it.combinations(P,2)})
    spaces={0:[[]],1:[[i] for i in range(40)],2:planes,
            3:[tuple(j for j,w in enumerate(P) if v@J@w%3==0) for v in P],4:[list(range(40))]}
    hist=Counter(); residual=Counter(); no_center=Counter(); sm_candidates=0
    for k,ss in spaces.items():
        for s in ss:
            a=rank(P[list(s),:2]) if s else 0; b=rank(P[list(s),2:]) if s else 0
            dim=14+(3**(2-a)-1)+8*(3**(2-b)-1)
            hist[(k,a,b,dim)]+=1
            residual[(a,b)]+=1
            if a==0 or b==0:sm_candidates+=1
            isotropic=not s or np.all(P[list(s)]@J@P[list(s)].T%3==0)
            if isotropic:no_center[(k,dim+162//3**k)]+=3**k
    assert sum(hist.values())==212 and sum(no_center.values())==481
    # Root system for E6 from tetracode words with first coordinate zero.
    # root vectors scaled by 3 in A2^3 ambient coordinates.
    unit=np.eye(3,dtype=int); weights=3*unit-np.ones((3,3),int)
    roots=[]
    for j in range(3):
        for a,b in it.permutations(range(3),2):
            r=np.zeros((3,3),int);r[j]=3*(unit[a]-unit[b]);roots.append(r)
    # neutral codeword (0,1,-1,1) and its negative.
    for a,b,c in it.product(range(3),repeat=3):
        r=np.array([weights[a],-weights[b],weights[c]])
        roots.extend([r,-r])
    assert len(roots)==72
    # second-plane clock in factors 2,3: evaluate with torus exponent (0,-1,-2).
    # root charges sum r dot h /3 (integer), take mod 3.
    h=np.array([[0,-1,-2],[0,-1,-2],[0,0,0]])
    fixed=np.array([r.ravel() for r in roots if np.sum(r*h)%9==0])
    assert len(fixed)==24
    # identify D4: one irreducible simply laced root component rank4 with 24 roots.
    R=fixed@fixed.T; unseen=set(range(24)); comps=[]
    while unseen:
        q=[min(unseen)]; seen=set(q)
        for i in q:
            for j in np.flatnonzero(R[i]):
                j=int(j)
                if j not in seen:seen.add(j);q.append(j)
        unseen-=seen;comps.append([len(seen),int(np.linalg.matrix_rank(fixed[list(seen)]))])
    assert comps==[[24,4]]
    # G2 toral root charge: alpha short charge0, beta long charge1 (order5).
    positive=[(1,0),(0,1),(1,1),(2,1),(3,1),(3,2)]
    invariant=[r for r in positive if r[1]%5==0];assert invariant==[(1,0)]
    types1=["A2","U1^2","0"];types2=["E6","D4+U1^2","G2"]
    return {"center_containing_subgroups":sum(hist.values()),"center_free_subgroups":sum(no_center.values()),
            "center_containing_census":[{"rank":k,"projection_ranks":[a,b],"fixed_dim":d,"count":c} for (k,a,b,d),c in sorted(hist.items())],
            "residual_types":[{"ranks":[a,b],"type":types1[a]+"+"+types2[b],"count":c} for (a,b),c in sorted(residual.items())],
            "center_free_census":[{"rank":k,"fixed_dim":d,"count":c} for (k,d),c in sorted(no_center.items())],
            "E6_clock_invariant_root_components":comps,"G2_order5_fixed_positive_roots":invariant,
            "SM_Lie_algebra_example":"A2+G2 -> A2+A1+U1"}
def main():
    results={}
    for name,f in [("geometry",geometry),("temporal",temporal),("exchange",exchange),
                   ("weighted_code_and_projection",code_and_projection),("holonomy",holonomy)]:
        results[name]=f();print(name,json.dumps(results[name]),flush=True)
    Path(__file__).with_name(Path(__file__).stem+"_results.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":main()
