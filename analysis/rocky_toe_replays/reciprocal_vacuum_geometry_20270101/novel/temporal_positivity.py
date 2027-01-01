#!/usr/bin/env python3
"""Fixed native exchanges versus finite classical temporal memory.
Exact Eisenstein S_3 group algebra plus actual 27-dimensional replay.
Output: temporal_positivity.json. Depends only on Python and NumPy.
"""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

Z = (F(0), F(0))
I = (F(1), F(0))
OMEGA = (F(0), F(1))
PERMS = list(itertools.permutations(range(3)))
ID = (0, 1, 2)
SW12 = (1, 0, 2)
SW23 = (0, 2, 1)
SW13 = (2, 1, 0)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1]


def conj(a):
    return a[0] - a[1], -a[1]


def scale(x, a):
    return x * a[0], x * a[1]


def inv(p):
    return tuple(p.index(i) for i in range(3))


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def parity(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


def cycles(p):
    visited = set()
    n = 0
    for i in range(3):
        if i not in visited:
            n += 1
            while i not in visited:
                visited.add(i)
                i = p[i]
    return n


def ga(p=ID, z=I):
    return {p: z}


def ga_add(a, b):
    return {p: z for p in PERMS if (z := add(a.get(p, Z), b.get(p, Z))) != Z}


def ga_scale(x, a):
    return {p: scale(x, z) for p, z in a.items() if scale(x, z) != Z}


def ga_mul(a, b):
    out = {}
    for p, x in a.items():
        for q, y in b.items():
            r = compose(p, q)
            out[r] = add(out.get(r, Z), mul(x, y))
    return {p: z for p, z in out.items() if z != Z}


def ga_dag(a):
    return {inv(p): conj(z) for p, z in a.items()}


def tr(a):
    ans = Z
    for p, z in a.items():
        ans = add(ans, scale(3 ** cycles(p), z))
    return ans


def u(s):
    return ga_add(ga(ID, (F(1, 2), F(1, 2))), ga(s, (F(1, 2), F(-1, 2))))


def exact_standard_trace(a):
    ans = Z
    for p,z in a.items():
        ans = add(ans,scale({1:-1,2:0,3:2}[cycles(p)],z))
    return ans


def exact_controls():
    u1, u2, u3 = u(SW12), u(SW23), u(SW13)
    for t in (u1, u2, u3):
        assert ga_mul(t, ga_dag(t)) == ga()
        assert ga_mul(ga_mul(t, t), t) == ga()
    e = ga_scale(F(1, 2), ga_add(ga(), ga(SW23)))
    singlet = {p: (F(parity(p), 6), F(0)) for p in PERMS}
    pminus = ga_add(ga_scale(F(1, 2), ga_add(ga(), ga(SW23, (-F(1), F(0))))),
                    ga_scale(-1, singlet))
    assert ga_mul(pminus, pminus) == pminus
    assert tr(pminus) == (F(8), F(0))
    rho0 = ga_scale(F(1, 8), pminus)
    w = ga_mul(u1, u2)
    v = ga_mul(ga_mul(u1,u1),u3)
    # Standard irrep, remove common W phase omega. V determinant already 1.
    t = exact_standard_trace(w)
    assert mul(conj(OMEGA), t) == (F(5,4), F(0))
    assert exact_standard_trace(v) == (F(-1,4),F(0))
    results={}
    for name,G,c1,A in (("W",w,F(-7,32),F(12,13)),("V",v,F(-31,32),F(1))):
        c,prev=F(1),c1
        rho=rho0
        samples=[]
        for n in range(81):
            expected=A*(1-c)/2
            actual=tr(ga_mul(e,rho))
            assert actual==(expected,F(0)),(name,n,actual,expected)
            if n < 10:
                samples.append(str(expected))
            rho=ga_mul(ga_mul(G,rho),ga_dag(G))
            prev,c=c,2*c1*c-prev
        results[name]=samples
    return results


def exact_cos_sequence(max_n,c1,A):
    m,d=c1.numerator,c1.denominator
    # a_n = d^n cos(n theta); integer recurrence is exact.
    a,b,powd=1,m,1
    result=[]
    for n in range(max_n+1):
        result.append(A*(1-F(a,powd))/2)
        a,b,powd=b,2*m*b-d*d*a,powd*d
    return result


def matrix_of_permutation(p):
    basis = list(itertools.product(range(3), repeat=3))
    idx = {b: i for i, b in enumerate(basis)}
    q = inv(p)
    mat = np.zeros((27, 27), complex)
    for i, b in enumerate(basis):
        mat[idx[tuple(b[q[t]] for t in range(3))], i] = 1
    return mat


def matrices():
    mats = {p: matrix_of_permutation(p) for p in PERMS}
    eye = mats[ID]
    s1, s2 = mats[SW12], mats[SW23]
    omega = np.exp(2j*np.pi/3)
    pp = (eye + s2)/2
    det = sum(parity(p)*mats[p] for p in PERMS)/6
    sub = (eye-s2)/2-det
    rho = sub/8
    u1 = (eye+s1)/2 + omega*(eye-s1)/2
    u2 = pp + omega*(eye-s2)/2
    s3 = mats[SW13]
    u3 = (eye+s3)/2 + omega*(eye-s3)/2
    w = u1@u2
    # All eight simultaneous su(3) generators.
    gs = []
    for i,j in itertools.combinations(range(3),2):
        e = np.zeros((3,3), complex)
        e[i,j] = 1
        gs.extend([e+e.conj().T, -1j*(e-e.conj().T)])
    gs.extend([np.diag([1,-1,0]), np.diag([1,1,-2])])
    id3 = np.eye(3)
    k = lambda a,b,c: np.kron(np.kron(a,b),c)
    residual = 0.0
    for g in gs:
        G = k(g,id3,id3)+k(id3,g,id3)+k(id3,id3,g)
        for H in (u1,u2,u3,rho,pp):
            residual = max(residual, np.max(np.abs(G@H-H@G)))
    assert residual < 1e-13
    assert np.linalg.matrix_rank(sub,tol=1e-10) == 8
    assert np.linalg.matrix_rank(det,tol=1e-10) == 1
    return u1,u2,u3,w,rho,pp,float(residual)


def selected_labels(n,theta,A,cost):
    # Numeric search for useful concrete settings. The minimum separation
    # is certified afterwards using exact rational arithmetic.
    winner=None
    target=np.arange(n)*2*math.pi/n
    for R in range(n-1,8*n+1):
        phase=(np.arange(R+1)*theta)%(2*math.pi)
        dis=np.abs((phase[:,None]-target[None,:]+math.pi)%(2*math.pi)-math.pi)
        labs=np.argmin(dis,axis=0)
        if len(set(labs))<n:
            continue
        pp=np.sort(phase[labs])
        d=A*math.sin(min(np.diff(np.r_[pp,pp[0]+2*math.pi]))/2)**2
        eps=(d/(1+math.sqrt(1-2*d*(1-d))))**2
        bound=-math.expm1(math.log1p(-2*eps)/(cost*max(labs)))
        if winner is None or bound>winner[0]*(1+1e-11):
            winner=(bound,[int(x) for x in labs])
    assert winner is not None and winner[1][0]==0
    return winner[1]


def max_classical_excluded(n):
    c = 1
    while math.comb(c, c//2) < n:
        c += 1
    return c-1


def probability_tables():
    u1,u2,u3,w,rho,e,commres=matrices()
    v = u1@u1@u3
    wdag=u2@u2@u1@u1
    vdag=u3@u3@u1
    assert np.allclose(wdag,w.conj().T,atol=1e-13)
    assert np.allclose(vdag,v.conj().T,atol=1e-13)
    # W^3 and its inverse each have contact count divisible by three,
    # so exact idle padding U12^3 removes timing side channels.
    # V and V^-1 are directly three-contact words.
    branches=[
        ("W3",np.linalg.matrix_power(w,3),np.linalg.matrix_power(wdag,3),6,12,
         F(5033,8192),F(12,13),6*math.acos(5/8)),
        ("V",v,vdag,3,3,F(-31,32),F(1),2*math.acos(-1/8)),
    ]
    assert 4*F(-7,32)**3-3*F(-7,32)==F(5033,8192)
    cases=[4,7,11,21,36,71,127]
    fid_identity=np.linalg.matrix_power(u1,3)
    residual=0.0
    pad_err=0.0
    out=[]
    for name,G,Gdag,forward,back,c1,A,angle in branches:
        # Actual table choices are explicit fixed settings. Numeric search
        # uses a strict tie tolerance; algebraic separations do not rely on
        # optimality of that search.
        labs={n:selected_labels(n,angle,float(A),forward+back) for n in cases}
        maxlabel=max(max(x) for x in labs.values())
        exact=exact_cos_sequence(maxlabel,c1,A)
        need=set(itertools.chain.from_iterable(labs.values()))
        pows={}
        M=np.eye(27,dtype=complex)
        for k in range(maxlabel+1):
            if k in need:
                pows[k]=M.copy()
            M=G@M
        for n in cases:
            ix=labs[n]
            R=max(ix)
            delta=min(exact[abs(i-j)] for i,j in itertools.combinations(ix,2))
            assert delta>0
            # Any three distinct phase labels have nonzero principal 3x3
            # minor = 2 P_12 P_23 P_13; planar phase factorization gives rank<=3.
            x,y,z=ix[:3]
            assert 2*exact[abs(x-y)]*exact[abs(y-z)]*exact[abs(x-z)]>0
            d=float(delta)
            contacts=(forward+back)*R
            states=np.stack([pows[i]@rho@pows[i].conj().T for i in ix])
            effects=np.stack([pows[j]@e@pows[j].conj().T for j in ix])
            P=np.einsum("aij,bji->ab",states,effects).real
            PE=np.array([[float(exact[abs(i-j)]) for j in ix] for i in ix])
            err=float(np.max(np.abs(P-PE)))
            residual=max(residual,err)
            for i in [ix[0],ix[len(ix)//2],ix[-1]]:
                prefix=(np.linalg.matrix_power(fid_identity,(forward//3)*(R-i))@
                        np.linalg.matrix_power(G,i))
                suffix=(np.linalg.matrix_power(fid_identity,(back//3)*(R-i))@
                        np.linalg.matrix_power(Gdag,i))
                pad_err=max(pad_err,float(np.max(np.abs(prefix-pows[i]))),
                        float(np.max(np.abs(suffix-pows[i].conj().T))))
            eps_ideal=d*d/4
            eps_noise=(d/(1+math.sqrt(1-2*d*(1-d))))**2
            pmax=-math.expm1(math.log1p(-2*eps_noise)/contacts)
            c=max_classical_excluded(n)
            # More efficient exact-zero design: no-click on all diagonal
            # tests establishes each diagonal <= d²/16 by exact binomial
            # one-sided bound. Use offdiagonal simultaneous Hoeffding for
            # a d/4 sampling margin. Two halves total 99% confidence.
            eps_diag=d*d/16
            diag_shots=math.ceil(math.log(.005/n)/math.log1p(-eps_diag))
            off_shots=math.ceil(8*math.log(2*n*(n-1)/.005)/(d*d))
            out.append(dict(branch=name,n=n,labels=ix,max_index=R,
                            actual_matrix_max_error=err,
                            excluded_classical_states_le=c,antichain_capacity_at_c=math.comb(c,c//2),
                            min_classical_cut_dimension=c+1,
                            minimum_off_diagonal=d,exact_minimum_positive=True,
                            fixed_forward_contacts=forward*R,fixed_read_contacts=back*R,
                            total_primitive_contacts=contacts,
                            strict_uniform_entry_error_bound=eps_ideal,
                            logical_depolarizing_per_contact_bound=pmax,
                            diagonal_zero_design_shots_per_setting=diag_shots,
                            offdiagonal_design_shots_per_setting=off_shots,
                            total_ideal_test_shots=n*diag_shots+n*(n-1)*off_shots,
                            trivial_exact_classical_upper=n))
    assert residual<2e-10,residual
    assert pad_err<2e-10,pad_err
    return out,commres,residual,pad_err


def verify_noisy_contacts(rows):
    u1,u2,u3,w,rho,e,_=matrices()
    perms={p:matrix_of_permutation(p) for p in PERMS}
    sym=sum(perms.values())/6
    anti=sum(parity(p)*perms[p] for p in PERMS)/6
    logical_mixed=(np.eye(27)-sym-anti)/16
    # G matrices are products in mathematical right-to-left notation.
    # Executed lists are chronological.
    gatewords={"W3":([u2,u1]*3,[u1,u1,u2,u2]*3),
               "V":([u3,u1,u1],[u1,u3,u3])}
    out=[]
    for name,n in [("V",4),("W3",7)]:
        row=next(r for r in rows if r["branch"]==name and r["n"]==n)
        R=row["max_index"]; labs=row["labels"]; d=row["minimum_off_diagonal"]
        A=1.0 if name=="V" else 12/13
        theta=2*math.acos(-1/8) if name=="V" else 6*math.acos(5/8)
        forward,reverse=gatewords[name]
        residual=0.0
        for ratio in [0.5,1.1]:
            p=row["logical_depolarizing_per_contact_bound"]*ratio
            P=[]
            eta=(1-p)**row["total_primitive_contacts"]
            for i in labs:
                fw=forward*i+[u1]*(len(forward)*(R-i))
                # Each padding length multiple of 3, so U12^3 is identity.
                for j in labs:
                    rv=reverse*j+[u1]*(len(reverse)*(R-j))
                    state=rho.copy()
                    for gate in fw+rv:
                        state=(1-p)*(gate@state@gate.conj().T)+p*logical_mixed
                    prob=float(np.trace(e@state).real)
                    target=eta*A*(1-math.cos((i-j)*theta))/2+(1-eta)/2
                    residual=max(residual,abs(prob-target))
                    P.append(prob)
            eps=(1-eta)/2
            minoff=min(P[i*n+j] for i,j in itertools.product(range(n),repeat=2) if i!=j)
            maxdiag=max(P[i*n+i] for i in range(n))
            success=minoff>2*math.sqrt(maxdiag)-maxdiag
            assert success==(ratio<1)
            out.append(dict(branch=name,n=n,noise_ratio_to_certificate=ratio,
                            contact_depolarizing=p,max_diagonal=maxdiag,
                            min_offdiagonal=minoff,certificate_holds=success,
                            actual_density_matrix_residual=residual))
        assert residual<2e-11
    return out


def verify_antichain():
    # Exhaust all antichains for C <= 4 (at most 65536 subfamilies).
    counts=[]
    for C in range(1,5):
        ss=range(2**C)
        pairs=[(i,j) for i,j in itertools.combinations(ss,2)
               if i&j==i or i&j==j]
        largest=0
        count=0
        for f in range(2**(2**C)):
            if any((f>>i&1) and (f>>j&1) for i,j in pairs):
                continue
            largest=max(largest, f.bit_count())
            count+=1
        assert largest==math.comb(C,C//2)
        counts.append(dict(c=C,maximum=largest,valid_antichains=count))
    return counts


def verify_approximate_model():
    # Explicit finite classical simulator for all continuous phases:
    # phase encoder selects nearest polygon edge endpoints with barycentric
    # probabilities at radial intersection, decoder uses actual effect values.
    # No persistent external shared phase required; finite hidden alphabet C.
    a=1.0
    out=[]
    x=np.linspace(0,2*np.pi,2048,endpoint=False)
    y=np.linspace(0,2*np.pi,128,endpoint=False)
    target=a*(1-np.cos(x[:,None]-y[None,:]))/2
    for C in [3,4,8,16,32,64]:
        h=2*np.pi/C
        k=np.floor(x/h).astype(int)
        lo=k*h; hi=lo+h
        # Blend endpoints to lie on incidence ray at phase x.
        # Cross product of mixture and ray vanishes exactly.
        left=np.sin(hi-x); right=np.sin(x-lo)
        t=right/(left+right)
        approx=((1-t)[:,None]*(1-np.cos(lo[:,None]-y[None,:]))+
                t[:,None]*(1-np.cos(hi[:,None]-y[None,:])))*a/2
        err=float(np.max(np.abs(target-approx)))
        bound=a*(1-math.cos(math.pi/C))/2
        assert err<=bound+1e-14
        out.append(dict(classical_dimension=C,exact_uniform_error_bound=bound,
                        sampled_max_error=err))
    return out


def verify_free_shared_reference(rows):
    # Toner--Bacon protocol, with *two* transmitted signs: shared
    # reference vectors persist outside the counted message alphabet.
    # Its exact expected correlation is a dot b (known theorem). The
    # finite Monte Carlo here is just a sanity check, not the proof.
    row=next(r for r in rows if r["branch"]=="V" and r["n"]==7)
    labs=np.array(row["labels"])
    theta=2*math.acos(-1/8)*labs
    dirs=np.stack([np.cos(theta),np.sin(theta),np.zeros_like(theta)],axis=1)
    rng=np.random.default_rng(20270101)
    samples=100000
    x=rng.normal(size=(samples,3)); x/=np.linalg.norm(x,axis=1)[:,None]
    y=rng.normal(size=(samples,3)); y/=np.linalg.norm(y,axis=1)[:,None]
    err=0.0
    diagonal=0
    for i,a in enumerate(dirs):
        alpha=np.where(x@a>=0,1,-1)
        c=alpha*np.where(y@a>=0,1,-1)
        received=x+c[:,None]*y
        for j,b in enumerate(dirs):
            beta=np.where(received@b>=0,1,-1)
            count=int(np.count_nonzero(alpha*beta<0))
            if i==j:
                diagonal+=count
            target=(1-float(a@b))/2
            err=max(err,abs(count/samples-target))
    assert diagonal==0
    assert err<.01,err
    return dict(n=7,communicated_bits=2,shared_continuous_random_vectors=2,
                samples_per_setting=samples,max_mc_error=err,diagonal_events=diagonal,
                scope="standard exact Toner-Bacon correlation; free shared continuous reference violates counted-cut premise")


def main():
    exact_first=exact_controls()
    rows,commres,err,paderr=probability_tables()
    result=dict(
        exact_s3_group_algebra_probability_checks=162,
        first_probabilities_exact=exact_first,
        recurrences={"W":"c_(n+1)=-(7/16)c_n-c_(n-1); p_n=6(1-c_n)/13",
                     "V":"c_(n+1)=-(31/16)c_n-c_(n-1); p_n=(1-c_n)/2"},
        native_standard_traces={"W":"5/4 (global-phase normalized W)","V":"-1/4 (no normalization needed)"},
        logical_dimension=2,physical_dimension=27,initial_state_rank=8,
        active_multiplicity="SU(3) octet multiplicity; adjoint gauge label maximally mixed and inactive",
        finite_homogeneous_classical_realization=False,
        ordinary_hankel_rank=3,
        two_input_exact_classical_antichain_bound="N<=binom(C,floor(C/2))",
        robust_cut_bound="same bound if diagonal<=epsilon and off-diagonal>2sqrt(epsilon)-epsilon",
        physical_SU3_commutation_residual=commres,
        max_table_probability_residual=err,
        padded_actual_word_residual=paderr,
        experiments=rows,
        noisy_primitive_contact_controls=verify_noisy_contacts(rows),
        exact_small_antichains=verify_antichain(),
        approximate_classical_polygon_controls=verify_approximate_model(),
        free_shared_reference_control=verify_free_shared_reference(rows),
        scope="fixed source/read scheduling; finite complete persistent classical memory, no shared side record; no ontological/QED claim")
    p=Path(__file__).with_suffix(".json")
    p.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf8")
    print("PASS",len(rows),"native two-input tables; errors",err,paderr,"; output",p.name)
    for r in rows:
        print(r["branch"],r["n"], "classical >=",r["min_classical_cut_dimension"], "delta",r["minimum_off_diagonal"],"contacts",r["total_primitive_contacts"],"noise",r["logical_depolarizing_per_contact_bound"])

if __name__=="__main__":
    main()
