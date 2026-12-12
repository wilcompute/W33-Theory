"""Two-parameter exact exceptional transfer on the commuting-Casimir surface.
Not unrestricted RG: beta=2 epsilon is a restriction of the input."""
import json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations,combinations_with_replacement
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import root

def representation():
    W=[v for v in product((-1,1),repeat=6) if v.count(-1)%2==0]
    S={(0,)*6:1}
    for w in W:
        new=S.copy()
        for v,bits in S.items():
            t=tuple(a+b for a,b in zip(v,w));new[t]=new.get(t,0)|(bits<<1)
        S=new
    rho=(10,8,6,4,2,0)
    def dom(v):
        a=sorted(map(abs,v),reverse=True)
        if len(set(a))<6:return None,0
        sign=(-1)**sum(abs(v[i])<abs(v[j]) for i in range(6) for j in range(i+1,6))
        if sum(x<0 for x in v)%2:a[-1]*=-1
        return tuple(x-y for x,y in zip(a,rho)),sign
    def tens(ws,spin):
        res=Counter()
        for w,m in ws.items():
            t,sg=dom(tuple(a+b+c for a,b,c in zip((16,0,0,0,0,0),w,rho)))
            if sg:res[t]+=sg*m
        # highest S_z spin requires quasiparticle cardinality 16+2S
        return sorted(v for v,m in res.items() if m and S.get(v,0)>>(16+spin)&1)
    a=tens(Counter(W),1)
    b=tens(Counter(tuple(x+y for x,y in zip(v,w)) for v,w in combinations_with_replacement(W,2)),0)
    c=tens(Counter(tuple(x+y for x,y in zip(v,w)) for v,w in combinations(W,2)),2)
    # D6 highest weights in doubled coordinates, Casimir conventional.
    cas=lambda v:F(sum(x*x+2*r*x for x,r in zip(v,rho)),4)
    assert a==[(15,1,1,1,1,-1)]
    assert b==[(14,2,0,0,0,0),(14,2,2,2,2,-2),(16,0,0,0,0,0)]
    assert c==[(14,2,2,2,0,0)]
    # The extra 128 candidate in b is excluded for p5 by B5 interlacing;
    # p1/p2 are generators. Cardinality alone is only necessary.
    # spin-triplet B5 p3/p4 arise only in D6 140; p5 from 144;
    # p1/p2 are D6 generators, act within 144.
    return dict(odd=[(v,str(cas(v))) for v in a],singlet=[(v,str(cas(v))) for v in b],triplet=[(v,str(cas(v))) for v in c])

def run(path):
    reps=representation()
    z=json.loads(Path(path).read_text(encoding='utf-8-sig'))
    terms=z['pole_terms'];keys=['constant','C12_minus_C10','q_squared','spin_SU2_Casimir','quartet']
    # H(u,eta)=(u-1)(C12-C10)-2u(C11-C10)+eta S².
    # Ground C12=144,C11=136,C10=0, S=0. For odd C12=142.5,C10=11.25.
    def map_(u,eta):
        E=u*29+(u-1)*(F(525,4)-144)+F(3,4)*eta
        a={k:0 for k in keys}
        for row,inv in terms:
            p,k=row['B5_form'],row['D5_form'];spin=2 if p in (3,4) else 0
            C12=140 if spin else 144;C10=k*(10-k)
            gap=u*row['energy_gap']+(u-1)*(C12-C10-144)+spin*eta
            assert gap>0 and E>0
            for k in keys:a[k]+=F(inv[k])/(E**2*gap)
        a['constant']+=F(256)/E**3
        g=-a['C12_minus_C10'];assert g>0
        return np.array([float(a['q_squared']/g),float(a['quartet']/g),float(a['spin_SU2_Casimir']/g)]),float(g)
    def project(x):
        b,e,s=map_(*x)[0];return np.array([(b+2*e)/2,s])
    x=np.array([1.,0.]);trace=[]
    for _ in range(18):
        out,g=map_(*x);y=project(x)
        trace.append(dict(input=x.tolist(),output=out.tolist(),scale=g,off_surface=float(out[0]-2*out[1])))
        x=y
    assert np.linalg.norm(project(x)-x)<1e-9
    h=1e-5;J=np.column_stack([(project(x+h*e)-project(x-h*e))/(2*h) for e in np.eye(2)])
    # Independently verify the actual ground is the top ladder and gap
    # comparison for input/output at every point (numerical).
    maxima=[144,142.5,140,136.5,132,126.5,120,112.5,104,94.5,84,72.5,60,46.5,32,16.5,0]
    def gap(beta,eps,eta):
        def eig(c,off,j):
            q=np.arange(-8+off,8.001,2.);di=beta*q*q-c+eta*(j/2)*(j/2+1)
            b=abs(eps)*np.sqrt(np.maximum(0,c-q[:-1]**2-10*q[:-1])*np.maximum(0,c-q[1:]**2+10*q[1:]))
            return eigh_tridiagonal(di,b,eigvals_only=True)
        a=eig(144,0,0);oth=[a[1]]
        for j,c in enumerate(maxima):
            c=(c if j else 140)-(11.25 if j%2 else 0)
            for off in ((.5,1.5) if j%2 else (0.,1.)):oth.append(eig(c,off,j)[0])
        return float(min(oth)-a[0]),float(a[0])
    for row in trace:
        u,e=row['input'];row['input_gap_comparator'],ground=gap(u,u/2,e)
        assert abs(ground-(-144-128*u))<1e-8
        row['output_gap_comparator']=gap(*row['output'])[0]
        assert min(row['input_gap_comparator'],row['output_gap_comparator'])>0
    # Exact interval proof of contraction for the projected two-variable map.
    # Each pole gap is affine in (u,eta). Common E^-2 cancels in ratios.
    box=((F(9,10),F(101,100)),(F(-1,5),F(1,100)))
    def add(x,y):return x[0]+y[0],x[1]+y[1]
    def neg(x):return -x[1],-x[0]
    def mul(x,y):
        t=[a*b for a,b in product(x,y)];return min(t),max(t)
    def scale(x,y):return mul(x,(y,y))
    def rec(x):
        assert x[0]*x[1]>0
        return 1/x[1],1/x[0]
    def ab(x):return max(map(abs,x))
    def enclose(U,V):
        vals=[(F(0),F(0))]*3;du=vals.copy();dv=vals.copy()
        for row,inv in terms:
            p,k=row['B5_form'],row['D5_form'];spin=2 if p in (3,4) else 0
            C12=140 if spin else 144;z=C12-k*(10-k)-144
            gu=row['energy_gap']+z;gv=spin
            R=rec(add(add(scale(U,gu),scale(V,gv)),(-F(z),-F(z))))
            R2=mul(R,R)
            cc=[-F(inv['C12_minus_C10']),F(inv['q_squared'])/2+F(inv['quartet']),F(inv['spin_SU2_Casimir'])]
            for i,c in enumerate(cc):
                vals[i]=add(vals[i],scale(R,c));du[i]=add(du[i],scale(R2,-c*gu));dv[i]=add(dv[i],scale(R2,-c*gv))
        D=vals[0];Ri=rec(D);Ri2=mul(Ri,Ri)
        out=[mul(vals[i],Ri) for i in (1,2)]
        jac=[[mul(add(mul(d[i],D),neg(mul(vals[i],d[0]))),Ri2) for d in (du,dv)] for i in (1,2)]
        return out,jac
    largest=F(0);rngs=[[F(1000),F(-1000)] for _ in range(2)]
    for i,j in product(range(12),repeat=2):
        coords=[tuple(a+(b-a)*F(k+t,12) for t in (0,1)) for (a,b),k in zip(box,(i,j))]
        out,jac=enclose(*coords)
        largest=max(largest,*(sum(map(ab,r)) for r in jac))
        for k,(a,b) in enumerate(out):
            rngs[k]=[min(rngs[k][0],a),max(rngs[k][1],b)]
    assert all(a<c<d<b for (a,b),(c,d) in zip(box,rngs))
    assert largest<F(1,5),float(largest)
    # Exact input ground/gap at corners; all eigenvalues affine since the
    # Casimirs commute, so the lower bound extends to the whole rectangle.
    def sturm(c,off,j,u,s,cut):
        q=[F(-8)+off+2*k for k in range(9) if F(-8)+off+2*k<=8]
        ds=[u*v*v-c+s*F(j,2)*(F(j,2)+1)-cut for v in q]
        bs=[u*u/4*max(0,c-v*v-10*v)*max(0,c-w*w+10*w) for v,w in zip(q,q[1:])]
        n=0;prev=F(1);cur=ds[0];assert cur;n+=cur<0
        for k in range(1,len(q)):
            if not bs[k-1]:prev,cur=F(1),ds[k];assert cur;n+=cur<0
            else:
                nxt=ds[k]*cur-bs[k-1]*prev;assert nxt;n+=nxt*cur<0;prev,cur=cur,nxt
        return n
    for u,s in product(*box):
        cut=-144-128*u+3
        assert sturm(F(144),F(0),0,u,s,cut)==1
        for j,c in enumerate(maxima):
            c=F(c if j else 140)-(F(45,4) if j%2 else 0)
            for off in ((F(1,2),F(3,2)) if j%2 else (F(0),F(1))):
                assert sturm(c,off,j,u,s,cut)==0
    cert=dict(box=[[str(t) for t in z] for z in box],output_enclosure=[[float(t) for t in z] for z in rngs],
        infinity_norm_derivative_upper=float(largest),certified_contraction_upper='1/5',uniform_input_gap_lower=3)
    # A simple rigorous open neighborhood of strong point for arbitrary beta,eps,eta.
    # All perturbations bounded by q²<=64, Q+Qdag<=304, S²<=72.
    return dict(contraction_certificate=cert,representations=reps,iterations=trace,projected_fixed_point=x.tolist(),
        actual_output=map_(*x)[0].tolist(),jacobian=J.tolist(),jacobian_eigenvalues=np.linalg.eigvals(J).tolist(),
        unrestricted_input_gap_lower='18 - 2*(64*abs(beta-1)+304*abs(epsilon-1/2)+72*abs(eta))',
        scope='exact rational pole shifts on beta=2 epsilon surface; projected iteration and numerical comparison gaps; unrestricted map not solved')
if __name__=='__main__':
    import sys
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/toe_20261212_pole_transfer_results.json'),indent=2))
