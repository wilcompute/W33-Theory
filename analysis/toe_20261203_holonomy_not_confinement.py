"""Exact finite counterexample: traceless SU(3) holonomy without confinement.

Represents diagonal SU(3) elements as omega-exponents (a,b,c) modulo 3.
An x-direction boundary seam has H=diag(1,omega,omega^2);
vertical links and interior links are the identity.
"""
import itertools, json

I=(0,0,0)
H=(0,1,2)
def mul(*xs):
    return tuple(sum(a[i] for a in xs)%3 for i in range(3))
def inv(a):
    return tuple(-x%3 for x in a)
def trace_type(a):
    # For a diagonal Z3-valued SU(3) matrix, trace is either 0 or 3*omega^k.
    s=set(a)
    return 'zero' if s=={0,1,2} else ('3*omega^'+str(a[0]) if len(s)==1 else 'other')
def element_x(i,L):
    return H if i%L==L-1 else I

def gauge_example(L=4,M=5):
    plaq=[]
    for i,j in itertools.product(range(L),range(M)):
        # Ux(i,j)*Uy(i+1,j)*Ux(i,j+1)^-1*Uy(i,j)^-1.
        p=mul(element_x(i,L),I,inv(element_x(i,L)),I)
        plaq.append(p)
    assert all(p==I for p in plaq)
    wx=mul(*(element_x(i,L) for i in range(L)))
    assert wx==H and trace_type(wx)=='zero'
    assert trace_type(I)=='3*omega^0'
    # Every contractible rectangle has trivial holonomy because the connection is flat.
    return dict(lattice=[L,M],flat_plaquettes=len(plaq),plaquette_trace='3',fundamental_noncontractible_trace='0',all_contractible_wilson_loops_trace='3',string_tension_from_contractible_loops=0,centre_symmetric_ux=H)

def compose(p,q):
    return tuple(p[q[i]] for i in range(3))
def invperm(p):
    return tuple(p.index(i) for i in range(3))
def torus_orbits(subgroup):
    commuting={(a,b) for a in subgroup for b in subgroup if compose(a,b)==compose(b,a)}
    unseen=set(commuting)
    count=0
    while unseen:
        a,b=next(iter(unseen))
        orb={(compose(compose(g,a),invperm(g)),compose(compose(g,b),invperm(g))) for g in subgroup}
        assert orb<=unseen
        unseen-=orb
        count+=1
    return count

def run():
    S3=list(itertools.permutations(range(3)))
    C3=[(0,1,2),(1,2,0),(2,0,1)]
    C2=[(0,1,2),(0,2,1)]
    identity=[(0,1,2)]
    ground_dimensions=dict(D_S3=torus_orbits(S3),D_C3=torus_orbits(C3),D_C2=torus_orbits(C2),D_trivial=torus_orbits(identity))
    assert ground_dimensions==dict(D_S3=8,D_C3=9,D_C2=4,D_trivial=1)
    return dict(flat_holonomy_counterexample=gauge_example(),conditional_pure_gauge_quantum_double_torus_ground_dimensions=ground_dimensions)
if __name__=='__main__':print(json.dumps(run(),indent=2))
