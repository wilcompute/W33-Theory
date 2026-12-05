"""Local Z3 quantum link dynamics with gauge-conditioned matter scattering."""
from collections import defaultdict
from itertools import product
import cmath
import json
import math

N=6
sites=list(product(range(2),range(N)))
edges=[((y,x),(y,x+1)) for y in range(2) for x in range(N-1)]
edges += [((0,x),(1,x)) for x in range(N)]
eid={e:i for i,e in enumerate(edges)}
plaquettes=[{eid[((0,x),(0,x+1))]:1,
             eid[((0,x+1),(1,x+1))]:1,
             eid[((1,x),(1,x+1))]:-1,
             eid[((0,x),(1,x))]:-1}
            for x in range(N-1)]
# Only the lower lane is populated; no vertical matter hopping.
def q(a):
    return 0 if a==0 else (1 if a<=2 else -1)
def flavor(a):
    return (a-1)%2 if a else 0
def setat(t,i,x):
    return t[:i]+(x,)+t[i+1:]
def swap(t,i,j):
    return setat(setat(t,i,t[j]),j,t[i])
def div(e):
    d={s:0 for s in sites}
    for ((u,v),f) in zip(edges,e):
        d[u]+=f; d[v]-=f
    return d
def gauss(m,e):
    d=div(e)
    return all((d[(0,x)]-q(m[2*x])-q(m[2*x+1]))%3==0 and
               d[(1,x)]%3==0 for x in range(N))
def norm(state):
    return sum(abs(c)**2 for c in state.values())
def check(state):
    assert abs(norm(state)-1)<1e-11
    assert all(gauss(m,e) for m,e in state)

def matter_gate(state,i,j,ell=None,jangle=None,phase=True):
    out=defaultdict(complex)
    for (m,e),amp in state.items():
        a,b=m[i],m[j]
        e1=e
        if ell is not None:
            d=q(b)-q(a)
            E=e[ell]
            e1=setat(e,ell,(E+d)%3)
        if a and b:
            # On-site has no gauge link. In sourced replay only the link coin varies.
            chi=jangle[(E+2*d)%3] if ell is not None and jangle else math.pi/4
            s=(-1)**(flavor(a)*flavor(b)) if phase else 1
            out[(swap(m,i,j),e1)]+=s*math.cos(chi)*amp
            out[(m,e)]+=-1j*s*math.sin(chi)*amp
        else:
            out[(swap(m,i,j),e1)]+=amp
    return {k:v for k,v in out.items() if abs(v)>1e-15}

def magnetic(state,b,xi):
    # Plaquette shift has order 3, so exp[-i xi(B+B^†)]=c0+c1(B+B^†).
    c0=(cmath.exp(-2j*xi)+2*cmath.exp(1j*xi))/3
    c1=(cmath.exp(-2j*xi)-cmath.exp(1j*xi))/3
    out=defaultdict(complex)
    for (m,e),v in state.items():
        out[(m,e)]+=c0*v
        for t in (-1,1):
            out[(m,tuple((x+t*b.get(k,0))%3 for k,x in enumerate(e)))]+=c1*v
    return {k:v for k,v in out.items() if abs(v)>1e-15}

def simulate(separation, flavors=(0,0), xi=.21, eta=.37, jangle=None, phase=True):
    p,n=1,1+separation
    occupied=[0]*(2*N)
    occupied[2*p]=1+flavors[0] # R
    occupied[2*n+1]=3+flavors[1] # L
    init=[0]*len(edges)
    for x in range(p,n):init[x]=1 # lower-lane electric string
    state={(tuple(occupied),tuple(init)):1}
    states=[len(state)]
    check(state)
    for _ in range(3):
        for x in range(N):state=matter_gate(state,2*x,2*x+1,phase=phase)
        check(state)
        for x in range(N-1):
            state=matter_gate(state,2*x+1,2*(x+1),x,jangle,phase)
        check(state)
        state={(m,e):v*cmath.exp(-1j*eta*sum(x!=0 for x in e))
               for (m,e),v in state.items()}
        for plaquette in plaquettes:state=magnetic(state,plaquette,xi)
        check(state)
        states.append(len(state))
    return state,states

def record(state, counts):
    directions=defaultdict(float)
    flux=defaultdict(lambda:[0.,0.,0.])
    for (m,e),v in state.items():
        p,n=[next(i for i,a in enumerate(m) if q(a)==c) for c in (1,-1)]
        tag='R' if p%2==0 else 'L'
        directions[(p//2,n//2,tag)]+=abs(v)**2
        flux[tag][e[2]]+=abs(v)**2
    return dict(states_after_ticks=counts,
                outcomes=[[list(k),round(v,12)] for k,v in sorted(directions.items())],
                reflection_probability=round(sum(v for k,v in directions.items() if k[2]=='L'),12),
                central_flux_distribution_conditioned_on_plus_direction={
                    tag:[round(y/sum(xs),12) for y in xs] for tag,xs in sorted(flux.items())},
                expected_nonzero_electric_links=round(
                    sum(abs(v)**2*sum(a!=0 for a in e) for (m,e),v in state.items()),12))

def deflavor(state):
    return {(tuple(0 if a==0 else (1 if q(a)>0 else 3) for a in m),e):v
            for (m,e),v in state.items()}
def verify_flavors(sep,jangle=None):
    state,counts=simulate(sep,jangle=jangle)
    for fplus,fminus in product(range(2),repeat=2):
        actual=deflavor(simulate(sep,(fplus,fminus),jangle=jangle)[0])
        assert actual.keys()==state.keys()
        # On all outgoing flux and motion branches the only flavor change is CZ.
        s=(-1)**(fplus*fminus)
        assert max(abs(v-s*actual[k]) for k,v in state.items())<1e-11
    return record(state,counts)

if __name__=='__main__':
    # Basis-exhaustive signed link SWAP, including unphysical Gauss sectors.
    for a,b,E in product(range(5),range(5),range(3)):
        d=q(b)-q(a); En=(E+d)%3
        assert (En-q(b))%3==(E-q(a))%3
        assert (-En-q(a))%3==(-E-q(b))%3
        assert (En-d)%3==E and (E+2*d)%3==(En-2*d)%3
    for p in plaquettes:
        assert not any(div(tuple(p.get(k,0) for k in range(len(edges)))).values())
    constant={sep:verify_flavors(sep) for sep in (3,4)}
    for v in constant.values():assert abs(v['reflection_probability']-.5)<1e-10
    angle=[math.pi/6,math.pi/3,math.pi/3]
    sourced=verify_flavors(3,angle)
    control=record(*simulate(3,xi=0,jangle=angle))
    assert abs(control['reflection_probability']-.25)<1e-10
    xi=.21
    closed_form=.25+2/9*(1-math.cos(3*xi))
    assert abs(sourced['reflection_probability']-closed_form)<1e-11
    for xi1 in (.13,.37,.82):
        rr=record(*simulate(3,xi=xi1,jangle=angle))
        assert abs(rr['reflection_probability']-(.25+2/9*(1-math.cos(3*xi1))))<1e-11
    print(json.dumps(dict(link_basis_cases=75,plaquette_tests=len(plaquettes),
         constant_coin=constant, sourced_odd=sourced, zero_plaquette_control=control,
         sourced_closed_form=round(closed_form,12)),indent=2))
