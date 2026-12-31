"""Integral cycle coordinates and population-only flux tomography on symplectic quadrangles."""
import itertools as it, json, math, collections
import numpy as np
def geometry(q,rng):
    def norm(x):
        k=next(a for a in x if a); inv=pow(int(k),-1,q)
        return tuple(a*inv%q for a in x)
    p=[x for x in it.product(range(q),repeat=4) if any(x) and next(a for a in x if a)==1]
    idx={x:i for i,x in enumerate(p)}; n=len(p); assert n==(q+1)*(q*q+1)
    lines=set()
    for i,a in enumerate(p):
        for j in range(i+1,n):
            b=p[j]
            if (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%q: continue
            lines.add(tuple(sorted([j]+[idx[norm(tuple((a[k]+t*b[k])%q for k in range(4)))] for t in range(q)])))
    lines=sorted(lines);assert len(lines)==n and all(len(l)==q+1 for l in lines)
    adj=[[] for _ in range(2*n)]
    owner={}
    for l,vs in enumerate(lines):
        for u in vs:adj[u].append(n+l);adj[n+l].append(u)
        for u,v in it.combinations(vs,2):
            assert (u,v) not in owner;owner[u,v]=l
    par={0:-1};depth={0:0};Q=[0]
    for u in Q:
        for v in sorted(adj[u]):
            if v not in par:par[v]=u;depth[v]=depth[u]+1;Q.append(v)
    assert len(Q)==2*n and max(depth.values())==4
    def route(u,v):
        a=[u];b=[v]
        while a[-1] in par and par[a[-1]]!=-1:a.append(par[a[-1]])
        while b[-1] not in a:b.append(par[b[-1]])
        return a[:a.index(b[-1])+1]+b[-2::-1]
    cycles=[]
    for u in range(n):
        for v in adj[u]:
            if par[u]==v or par[v]==u:continue
            c=route(u,v)
            assert len(c)==8 and len(set(c))==8
            pp=[x for x in c if x<n];assert len(pp)==4
            assert all(tuple(sorted(e)) in owner for e in zip(pp,pp[1:]+pp[:1]))
            assert tuple(sorted((pp[0],pp[2]))) not in owner and tuple(sorted((pp[1],pp[3]))) not in owner
            cycles.append((u,v,c,pp))
    assert len(cycles)==q**4
    triangles=[(vs[0],u,v) for vs in lines for u,v in it.combinations(vs[1:],2)]
    E=len(owner);assert len(triangles)==n*q*(q-1)//2 and len(triangles)+len(cycles)==E-n+1
    # Integer cyclic cochains modulo 3,5,7: recover representative via exactly triangular elimination.
    for mod in (3,5,7):
        phase={e:int(rng.integers(mod)) for e in owner}
        def get(u,v):return phase[min(u,v),max(u,v)]*(1 if u<v else -1)%mod
        a={(u,n+l):(-get(vs[0],u) if u!=vs[0] else 0)%mod for l,vs in enumerate(lines) for u in vs}
        def av(u,v):return a[u,v] if u<n else -a[v,u]
        tau={(u,v): (get(u,v)-a[u,n+l]+a[v,n+l])%mod for (u,v),l in owner.items()}
        assert all(tau[vs[0],u]==0 for vs in lines for u in vs[1:])
        # Assign a' zero on tree. Recover each oriented non-tree chord by signed cycle evaluation.
        rec={e:0 for e in a}
        for u,v,c,pp in cycles:rec[u,v]=-sum(av(x,y) for x,y in zip(c,c[1:]+c[:1]))%mod
        # Exact gauge relating a to rec from tree.
        pot={0:0}
        for v in Q[1:]:pot[v]=(pot[par[v]]+av(par[v],v))%mod
        assert all((a[u,v]+pot[u]-pot[v])%mod==rec[u,v] for u,v in a)
        for (u,v),l in owner.items():
            assert (rec[u,n+l]-rec[v,n+l]+tau[u,v]-get(u,v)-pot[u]+pot[v])%mod==0
        # Loop extraction from point cycles minus local tau corrections equals incidence flux, up to orientation determined by c.
        def pathsum(cycle):return sum(get(x,y) for x,y in zip(cycle,cycle[1:]+cycle[:1]))%mod
        def tget(u,v):return tau[min(u,v),max(u,v)]*(1 if u<v else -1)
        for u,v,c,pp in cycles:
            assert (pathsum(pp)-sum(tget(x,y) for x,y in zip(pp,pp[1:]+pp[:1])))%mod==sum(av(x,y) for x,y in zip(c,c[1:]+c[:1]))%mod
        for r,u,v in triangles:assert pathsum([r,u,v])==tau[u,v]
    return dict(q=q,points=n,edges=E,cycle_rank=E-n+1,triangle_coordinates=len(triangles),quadrangle_coordinates=len(cycles),incidence_tree_depth=max(depth.values())), adj, triangles, cycles

def coeff(H,k,i=0,j=None):
    if j is None:j=len(H)-1
    v=np.eye(len(H),dtype=complex)[:,i];aa=[v[j]]
    for m in range(1,k+1):
        v=H@v*(-1j/m);aa.append(v[j])
    return sum(aa[m]*aa[k-m].conjugate() for m in range(k+1)).real
def cycle_H(weights,z,detune=0.):
    n=len(weights); H=np.zeros((n,n),complex)
    for i in range(n):
        j=(i+1)%n; H[j,i]=weights[i]*z[i]; H[i,j]=H[j,i].conjugate()
    H[1,1]=detune
    return H
def readflux(weights,z,V=.7):
    n=len(weights); f=(-1j)**(n-2); w=float(np.prod(weights));H=cycle_H(weights,z)
    ref=coeff(cycle_H(weights,np.ones(n)),n)
    c=math.factorial(n-1)/2*(coeff(H,n)-ref)+(f*w).real
    d=math.factorial(n)/2*(coeff(cycle_H(weights,z,V),n+1)-coeff(cycle_H(weights,z,-V),n+1))/(2*V)
    return (c+1j*d)/(f*w)
def walk_probs(H,t):
    d,v=np.linalg.eigh(H);U=(v*np.exp(-1j*t*d))@v.conj().T
    return abs(U)**2

rng=np.random.default_rng(1315801); geom=[]; w33=None
for q in (2,3,5,7):
    x,adj,tri,cyc=geometry(q,rng);geom.append(x)
    if q==3:w33=(adj,tri,cyc)
err={}
for n in range(3,11):
    worst=0.
    for _ in range(40):
        w=rng.uniform(.7,1.3,n); z=np.exp(1j*rng.uniform(-np.pi,np.pi,n))
        f=readflux(w,z,.93);worst=max(worst,abs(f-np.prod(z)))
    assert worst<1e-7;err[str(n)]=worst
# All 201 selected W33 loops of one randomized point connection: independent calibrated ring reads.
adj,tri,cyc=w33; rng2=np.random.default_rng(33)
pe={}
for l in range(40,80):
    for a,b in it.combinations(sorted(adj[l]),2):pe[a,b]=np.exp(1j*rng2.uniform(-np.pi,np.pi))
def zg(a,b):return pe[a,b] if a<b else pe[b,a].conjugate()
ww=[]
for cycle in list(tri)+[x[-1] for x in cyc]:
    z=np.array([zg(a,b) for a,b in zip(cycle,list(cycle[1:])+[cycle[0]])]); ww.append(abs(readflux(np.ones(len(z)),z)-np.prod(z)))
assert len(ww)==201 and max(ww)<1e-12
# Bipartite incidence graph: exact sign-of-flux blindness for passive zero-diagonal population records.
H=np.zeros((80,80),complex)
for i in range(40):
    for j in adj[i]:H[j,i]=np.exp(1j*rng.uniform(-np.pi,np.pi));H[i,j]=H[j,i].conjugate()
worst=0.
for t in (.1,.5,1.,2.,5.):
    worst=max(worst,np.max(abs(walk_probs(H,t)-walk_probs(H.conj(),t))))
assert worst<1e-12
# The two gauge classes are in fact different (some Wilson loop is non-real).
u,v,C,pp=cyc[0]; W=np.prod([H[b,a] for a,b in zip(C,C[1:]+C[:1])]);assert abs(W.imag)>1e-4
# A single calibrated diagonal perturbation breaks sign blindness on the selected isolated 8-cycle.
z=np.array([H[b,a] for a,b in zip(C,C[1:]+C[:1])])
rp=readflux(np.ones(8),z); assert abs(rp-W)<1e-9
# Passive sign ambiguity H->-H* survives any graph even with diagonals if no controls distinguish their signs.
R=H.copy(); R[0,0]=.41; R[40,40]=-.55
anti=max(float(np.max(abs(walk_probs(R,t)-walk_probs(-R.conj(),t)))) for t in (.1,.5,1.,2.,5.))
assert anti<1e-12
print(json.dumps(dict(geometry=geom,random_cycle_controls=320,random_cycle_max_residual=err,W33_loop_reads=201,W33_max_loop_error=float(max(ww)),incidence_conjugate_passive_probability_residual=float(worst),nonreal_W33_incidence_flux=[float(W.real),float(W.imag)],detuned_eight_cycle_flux_error=float(abs(rp-W)),universal_antiunitary_probability_residual=anti),indent=2))
