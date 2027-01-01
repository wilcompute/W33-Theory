"""Irregular full-null star flat fans, strict Coxeter closure and curvature/isotropy competition."""
from pathlib import Path
import numpy as np
import sympy as s
from scipy.optimize import minimize_scalar
import json
from itertools import combinations

def exact(d,c):
    p=d-2;gam=s.Rational(2,p);rad=gam**2*p*(p-1)/2
    H=(s.eye(p)-s.ones(p))/2
    f=-gam*(p-1)/2
    G=H.row_join(s.ones(p,2)*f).col_join((s.ones(2,p)*f).row_join(s.Matrix([[0,rad*(c-1)],[rad*(c-1),0]])))
    # block inverse
    E=s.Matrix([[1,c],[c,1]])*rad
    B=s.ones(p,2)*gam
    M=(H.inv()+B*E.inv()*B.T).row_join(-B*E.inv())
    M=M.col_join((-E.inv()*B.T).row_join(E.inv()))
    M=M.applyfunc(s.simplify)
    assert (G*M-s.eye(d)).applyfunc(s.simplify)==s.zeros(d)
    rows=[s.simplify(sum(M[i,j] for j in range(d))) for i in range(d)]
    assert all(x.is_negative for x in rows)
    assert all(M[i,j].is_negative for i,j in combinations(range(d),2))
    N=G[-2:,-2:]-G[-2:,:-2]*H.inv()*G[:-2,-2:]
    assert (N-E).applyfunc(s.simplify)==s.zeros(2)
    # exact native reduced Laplacian reconstruction from edge weights.
    weights={ (i,j): -M[i-1,j-1] if i else rows[j-1] for i,j in combinations(range(d+1),2)}
    L=s.zeros(d+1)
    for (i,j),w in weights.items():
        L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
    assert (L[1:,1:]-M).applyfunc(s.simplify)==s.zeros(d)
    # exact group: rotate the last two rays by theta, preserving common hinge sum.
    T=s.eye(d)
    # columns p and p+1: v_j -> v_(j+1); v_(j+1)->v_(j+2)=2c*v_(j+1)-v_j+2(1-c)w.
    T[:,p]=s.eye(d)[:,p+1]
    T[:,p+1]=s.Matrix([2*(1-c)*gam]*p+[-1,2*c])
    assert (T.T*G*T-G).applyfunc(s.simplify)==s.zeros(d)
    return G,M,weights,T

def exacts():
    out=[]
    for d in range(4,17):
        for m,c in [(5,(s.sqrt(5)-1)/4),(6,s.Rational(1,2))] if d<=8 else [(6,s.Rational(1,2))]:
            G,M,w,T=exact(d,c)
            assert (T**m-s.eye(d)).applyfunc(s.simplify)==s.zeros(d)
            rays=[];U=s.eye(d)
            for k in range(m):
                rays.append(tuple(U[:,d-2].applyfunc(s.simplify)))
                U=(U*T).applyfunc(s.simplify)
            assert len(set(rays))==m
            vals=sorted(set(str(s.simplify(abs(x))) for x in w.values()))
            out.append(dict(d=d,m=m,common_hinge_rays=d-2,distinct_angular_rays=len(rays),rate_abs_values=vals,rotation_closes=True))
    return out

def numerical():
    out=[]
    for d in range(4,17):
        p=d-2
        for m in range(5,13):
            c=np.cos(2*np.pi/m)
            lo=1/p;hi=2/(p*(1-c))
            def weight(gam):
                R=gam**2*p*(p-1)/2; a=-2/(p-1)+2*gam**2/(R*(1+c))
                base=[-a]*(p*(p-1)//2)+[gam/(R*(1+c))]*(2*p)+[c/(R*(1-c*c))]
                apex=[-(2+p*a-2*gam/(R*(1+c)))]*p+[(p*gam-1)/(R*(1+c))]*2
                if min(base+apex)<=0:return np.inf
                l=np.log(base+apex);return np.mean((l-l.mean())**2)
            fit=minimize_scalar(weight,bounds=(lo+1e-10,hi-1e-10),method='bounded')
            # Explicit geometrically embedded singular-free fan, no overlaps in its normal sector.
            gam=2/p;R=gam**2*p*(p-1)/2
            H=(np.eye(p)-np.ones((p,p)))/2
            G=np.block([[H,np.full((p,2),-gam*(p-1)/2)],[np.full((2,p),-gam*(p-1)/2),np.array([[0,R*(c-1)],[R*(c-1),0]])]])
            ev=np.linalg.eigvalsh(G);assert ev[0]<0<ev[1]
            M=np.linalg.inv(G)
            assert np.max(M[np.triu_indices(d,1)])<0 and np.max(M.sum(1))<0
            # Compute all actual dihedral angles from normals and verify acute.
            N=M/np.sqrt(np.outer(np.diag(M),np.diag(M)));ang=np.arccos(-N[np.triu_indices(d,1)])
            assert np.max(ang)<np.pi/2 and abs(np.arccos(-N[-1,-2])-2*np.pi/m)<1e-12
            out.append(dict(d=d,m=m,gamma_opt=float(fit.x),minimum_log_rate_variance=float(fit.fun),
              min_angle=float(ang.min()),max_angle=float(ang.max()),max_flat_residual=float(abs(m*np.arccos(-N[-1,-2])-2*np.pi))))
    return out

def coxeter():
    rows=[]
    # Any ideal vertex has d-1 surrounding normals on null-orthogonal PSD subspace;
    # strict acute Coxeter gives cos >=1/2. Check exact boundary comparison.
    for d in range(4,17):
        n=d-1;B=(3*s.eye(n)-s.ones(n))/2
        q=(s.ones(1,n)*B*s.ones(n,1))[0]
        assert q==s.Rational((d-1)*(4-d),2)
        rows.append(dict(d=d,upper_bound_ones=str(q),possible=bool(q>=0)))
    return rows

def energy():
    rows=[]
    for d in range(4,17):
        theta=np.arccos(1/(d-2))
        for lam in (.1,1.,10.,1e6):
            v=[]
            for m in range(5,100):
                th=(theta+lam*2*np.pi)/(1+lam*m)
                assert 0<th<np.pi/2
                en=m*(th-theta)**2+lam*(2*np.pi-m*th)**2
                ex=lam/(1+lam*m)*(2*np.pi-m*theta)**2
                assert abs(en-ex)<1e-8
                v.append((en,m,th))
            en,m,th=min(v)
            # function continuous m has derivative theta² - 2π etc over denominator; monotone beyond m=2π/theta.
            assert m in (5,6)
            rows.append(dict(d=d,lambda_=lam,valence=m,angle=float(th),energy=float(en)))
    return rows
def mixer():
    states=[(d,m) for d in range(4,17) for m in range(5,13)]
    E=np.array([(2*np.pi-m*np.arccos(1/(d-2)))**2/(1+m) for d,m in states])
    A=np.array([[sum(abs(a-b) for a,b in zip(x,y))==1 for y in states] for x in states],dtype=float)
    assert np.argmin(E)==states.index((4,6))
    rows=[]
    for g in (1e-4,.001,.005,.01,.02,.05,.1):
        ev,U=np.linalg.eigh(np.diag(E)-g*A);p=U[:,0]**2
        rows.append(dict(g=g,gap=float(ev[1]-ev[0]),four_probability=float(sum(p[i] for i,(d,m) in enumerate(states) if d==4)),
          target_probability=float(p[states.index((4,6))]),mean_dimension=float(sum(d*p[i] for i,(d,m) in enumerate(states)))))
    return dict(states=len(states),classical_gap=float(np.sort(E)[1]-np.min(E)),rows=rows)
def main():return dict(exact_fans=exacts(),sampled_fans=numerical(),coxeter=coxeter(),energy=energy(),mixer=mixer())
if __name__=='__main__':
    r=main();print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
